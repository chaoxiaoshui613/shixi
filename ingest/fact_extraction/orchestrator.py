"""Fact extraction orchestrator — Phase 2b pipeline.

Architecture (Python + LLM API, no subprocess):
  build_prompts() → execute() → parse → dedup → merge → save

Usage:
  # Test: run 1 doc to verify the approach
  python -m ingest.fact_extraction.orchestrator \
    --client-dir clients/baishan --execute --max-docs 1

  # Full run with resume
  python -m ingest.fact_extraction.orchestrator \
    --client-dir clients/baishan --execute --resume

  # Regenerate derived views only
  python -m ingest.fact_extraction.orchestrator \
    --client-dir clients/baishan --derive
"""

from __future__ import annotations

import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path

from ingest.llm import LLMClient
from ingest.llm.client import get_reasoning_effort
from ingest.section_text import (
    section_body_blocks,
    section_heading_line,
)
from ingest.fact_extraction.service import (
    dedup_edges,
    derive_term_glossary,
    import_from_glossary,
    load_graph,
    parse_llm_facts,
    save_graph,
)
from ingest.fact_extraction.models import (
    GraphEdge, GraphEntity, KnowledgeGraph,
    FACT_PREDICATES,
)


def _build_system_prompt() -> str:
    pred_lines = "\n".join(
        f"- {k:15s} — {v}"
        for k, v in FACT_PREDICATES.items()
    )
    return (
        "You are a security domain fact extraction expert. Extract factual assertions "
        "from the document as structured fact cards (subject-predicate-object triples).\n\n"
        "Use these predicate types:\n"
        f"{pred_lines}\n\n"
        "Rules:\n"
        "1. subject MUST exactly match a term from the provided list — do not modify, combine, or invent terms\n"
        "2. object can be a glossary term OR a short free-text description (max 30 chars)\n"
        "3. confidence: high = explicitly stated, medium = clearly implied, low = inferred\n"
        "4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)\n"
        "5. Only extract facts with clear supporting text — don't invent\n"
        "6. Prioritize non-obvious facts that add knowledge beyond term definitions\n\n"
        "Return ONLY valid JSON. No explanations, no markdown fences, no preamble — "
        'start directly with {"facts":\n'
        '{"facts": [\n'
        '  {"subject": "...", "predicate": "provides", "object": "...",\n'
        '   "confidence": "high", "context": "原文证据...",\n'
        '   "category": "capability|requirement|architecture|compliance|use_case|competitive"}\n]}'
    )


SYSTEM_PROMPT = _build_system_prompt()


def build_fact_prompts(
    text_sections_path: str,
    entities: list[GraphEntity],
    max_chars: int = 1000,
    overlap_chars: int = 80,
    exclude: set[str] | None = None,
) -> list[dict]:
    """Build fact extraction prompts from parsed sections + glossary entities."""
    with open(text_sections_path, encoding="utf-8") as f:
        sections = json.load(f)

    doc_map: dict[str, list[dict]] = {}
    for sec in sections:
        sf = sec.get("source_file", "unknown")
        doc_map.setdefault(sf, []).append(sec)
    if exclude:
        doc_map = {k: v for k, v in doc_map.items() if k not in exclude}

    jobs = []
    for source_file, secs in doc_map.items():
        doc_chunks = _build_doc_chunks(secs, max_chars, overlap_chars)
        total_parts = len(doc_chunks)
        for i, chunk in enumerate(doc_chunks, start=1):
            sf = f"{source_file} [part {i}]" if total_parts > 1 else source_file
            jobs.append(_build_job_for_chunk(sf, source_file, chunk, entities))
    return [j for j in jobs if j["char_count"] > 0 and j.get("entity_count", 0) > 0]


def _matching_entities_for_chunk(entities: list[GraphEntity], doc_text: str) -> list[GraphEntity]:
    text_lower = doc_text.lower()
    matches = []
    seen = set()
    for entity in entities:
        name = entity.name.strip()
        if not name or name.lower() not in text_lower:
            continue
        if entity.id in seen:
            continue
        seen.add(entity.id)
        matches.append(entity)
    return matches


def _entities_text(entities: list[GraphEntity]) -> str:
    lines = []
    for entity in entities:
        obs = (entity.observations[0][:100] if entity.observations else "")
        lines.append(f"  - {entity.name} — [{entity.type}] {obs}")
    return "\n".join(lines) if lines else "(no glossary terms appear in this chunk)"


def _entities_text_for_chunk(entities: list[GraphEntity], doc_text: str) -> str:
    return _entities_text(_matching_entities_for_chunk(entities, doc_text))


def _build_job_for_chunk(
    source_file: str,
    base_source: str,
    doc_text: str,
    entities: list[GraphEntity],
) -> dict:
    entities_text = _entities_text_for_chunk(entities, doc_text)
    return {
        "source_file": source_file,
        "base_source": base_source,
        "doc_text": doc_text,
        "prompt_text": _make_user_prompt(source_file, entities_text, doc_text),
        "char_count": len(doc_text),
        "entity_count": _count_entity_lines(entities_text),
    }


def _count_entity_lines(entities_text: str) -> int:
    if entities_text.startswith("(no glossary terms"):
        return 0
    return sum(1 for line in entities_text.splitlines() if line.strip().startswith("-"))


def _make_user_prompt(source_file: str, entities_text: str, doc_text: str) -> str:
    return (
        f"Document: {source_file}\n\n"
        f"Known glossary terms (reference these as subjects):\n{entities_text}\n\n"
        f"---BEGIN DOCUMENT---\n{doc_text}\n---END DOCUMENT---\n\n"
        f"Extract fact cards. Return ONLY valid JSON per the schema."
    )


def _build_doc_chunks(secs: list[dict], max_chars: int, overlap_chars: int = 80) -> list[str]:
    chunks: list[str] = []
    current = ""
    for sec in secs:
        rendered = _render_section(sec).strip()
        if not rendered:
            continue

        pieces = _section_chunks(sec, max_chars, overlap_chars) if len(rendered) > max_chars else [rendered]
        for piece in pieces:
            piece = piece.strip()
            if not piece:
                continue
            candidate = f"{current}\n{piece}".strip() if current else piece
            if current and len(candidate) > max_chars:
                chunks.append(current.strip())
                current = piece
            else:
                current = candidate

    if current.strip():
        chunks.append(current.strip())
    return chunks


def _render_section(sec: dict) -> str:
    heading = sec.get("heading", "") or ""
    level = min(sec.get("level", 1), 6)
    text_parts = section_body_blocks(sec)
    body = "\n".join(text_parts)
    return f"{'#' * level} {heading}\n{body}\n" if body else ""


def _section_paragraphs(sec: dict) -> list[str]:
    return section_body_blocks(sec)


def _section_heading_line(sec: dict) -> str:
    return section_heading_line(sec)


def _with_heading(sec: dict, body: str) -> str:
    body = body.strip()
    if not body:
        return ""
    return f"{_section_heading_line(sec)}\n{body}"


def _section_chunks(sec: dict, max_chars: int, overlap_chars: int = 80) -> list[str]:
    """Use section as the semantic unit; split only when the section is too large."""
    section_text = _render_section(sec).strip()
    if not section_text:
        return []
    if len(section_text) <= max_chars:
        return [section_text]

    paragraphs = _section_paragraphs(sec)
    body_chunks = []
    current = ""
    for paragraph in paragraphs:
        candidate = f"{current}\n{paragraph}".strip() if current else paragraph
        if current and len(_with_heading(sec, candidate)) > max_chars:
            body_chunks.append(current)
            current = ""

        if len(_with_heading(sec, paragraph)) <= max_chars:
            current = f"{current}\n{paragraph}".strip() if current else paragraph
            continue

        for sentence_chunk in _split_text(paragraph, max_chars=max_chars - len(_section_heading_line(sec)) - 1):
            if sentence_chunk.strip():
                body_chunks.append(sentence_chunk.strip())

    if current:
        body_chunks.append(current)

    chunks = []
    previous_body = ""
    for body in body_chunks:
        merged_body = _merge_overlap(previous_body, body, overlap_chars)
        chunk = _with_heading(sec, merged_body)
        if chunk:
            chunks.append(chunk)
        previous_body = body
    return chunks


def _merge_overlap(previous_body: str, body: str, overlap_chars: int) -> str:
    body = body.strip()
    if not previous_body or overlap_chars <= 0:
        return body
    overlap = previous_body.strip()[-overlap_chars:].strip()
    if not overlap or body.startswith(overlap):
        return body
    return f"上文：{overlap}\n{body}"


def _split_text(text: str, max_chars: int) -> list[str]:
    max_chars = max(50, max_chars)
    units = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if len(line) <= max_chars:
            units.append(line)
            continue

        sentences = re.split(r'(?<=[。！？；.!?;•])\s*', line)
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
            if len(sentence) <= max_chars:
                units.append(sentence)
            else:
                step = max(1, max_chars)
                for i in range(0, len(sentence), step):
                    units.append(sentence[i:i + step])

    chunks, current, current_len = [], [], 0
    for unit in units:
        unit_len = len(unit) + 1
        if current and current_len + unit_len > max_chars:
            chunks.append("\n".join(current))
            current, current_len = [], 0
        current.append(unit)
        current_len += unit_len
    if current:
        chunks.append("\n".join(current))
    return chunks


def _safe_name(source_file: str) -> str:
    return (source_file.replace(" ", "_").replace("/", "_")
            .replace(".", "_").replace("[", "").replace("]", ""))


def _base_source_name(source_file: str) -> str:
    return re.sub(r"\s+\[(?:part|subpart)\s+\d+\]", "", source_file).strip()


def _fact_retry_prompt(prompt: str, reason: str) -> str:
    return (
        f"{prompt}\n\n"
        "The previous response was unusable because: "
        f"{reason}.\n"
        "Retry the same fact extraction task with stricter formatting:\n"
        "- Return ONLY valid JSON.\n"
        "- Keep each context between 10 and 60 Chinese characters.\n"
        "- Keep object under 30 characters.\n"
        "- Do not include markdown, explanations, comments, or trailing commas.\n"
        "- If no supported facts exist, return {\"facts\": []}.\n"
        'Schema: {"facts":[{"subject":"...","predicate":"provides","object":"...",'
        '"confidence":"high","context":"...","category":"capability"}]}\n'
    )


def _call_fact_llm(llm: LLMClient, prompt: str, source_file: str) -> tuple[list[GraphEdge], dict]:
    attempts = [
        ("initial", prompt, 0),
        ("transient empty retry", prompt, 5),
        ("strict JSON retry", _fact_retry_prompt(prompt, "previous response was empty or invalid JSON"), 15),
    ]
    last_error: Exception | None = None
    last_resp = None

    for label, user_prompt, delay_s in attempts:
        if delay_s:
            print(f"({label}, wait {delay_s}s) ", end="", flush=True)
            time.sleep(delay_s)
        retry_max = 16384 if label == "strict JSON retry" else 8192
        resp = llm.chat(
            system=SYSTEM_PROMPT,
            user=user_prompt,
            max_tokens=retry_max,
            reasoning_effort=get_reasoning_effort("FACT", "none"),
        )
        last_resp = resp
        if not resp.content.strip():
            details = [f"{label} returned empty content"]
            if resp.finish_reason:
                details.append(f"finish_reason={resp.finish_reason}")
            if resp.reasoning_content:
                details.append(f"reasoning_chars={len(resp.reasoning_content)}")
            last_error = ValueError("; ".join(details))
            continue
        try:
            edges = parse_llm_facts(resp.content, source_file=source_file)
            usage = {
                "input_tokens": resp.input_tokens,
                "output_tokens": resp.output_tokens,
                "total_tokens": resp.total_tokens,
                "model": resp.model,
                "latency_ms": resp.latency_ms,
                "finish_reason": resp.finish_reason,
            }
            # If response was truncated but yielded partial results, warn.
            if resp.finish_reason == "length":
                print(f"(truncated, {len(edges)} facts recovered) ", end="", flush=True)
            return edges, usage
        except Exception as error:
            # If JSON parsing failed due to truncation, retry with larger budget.
            if resp.finish_reason == "length" and label == "initial":
                print("(truncated JSON, retry 16K) ", end="", flush=True)
                continue
            last_error = error

    if last_resp is not None:
        raise RuntimeError(
            f"LLM returned unusable fact JSON after {len(attempts)} attempts: {last_error}; "
            f"last_content_len={len(last_resp.content or '')}; "
            f"last_total_tokens={last_resp.total_tokens}; "
            f"last_latency_ms={last_resp.latency_ms}; "
            f"last_finish_reason={last_resp.finish_reason or 'unknown'}; "
            f"last_reasoning_chars={len(last_resp.reasoning_content or '')}"
        )
    raise RuntimeError(f"LLM fact extraction failed before response: {last_error}")


def _execute_fact_job(
    llm: LLMClient,
    job: dict,
    entities: list[GraphEntity],
    prompts_dir: Path,
    resume: bool,
    force: bool,
    depth: int = 0,
) -> tuple[list[GraphEdge], dict]:
    sf = _safe_name(job["source_file"])
    cached = prompts_dir / f"{sf}.fact.response.json"
    prompt_path = prompts_dir / f"{sf}.fact.prompt.md"
    prompt_path.write_text(f"{SYSTEM_PROMPT}\n\n---\n\n{job['prompt_text']}", encoding="utf-8")

    if resume and not force and cached.exists():
        wrapper = json.loads(cached.read_text(encoding="utf-8"))
        edges = [GraphEdge(**e) for e in wrapper.get("edges", [])]
        return edges, wrapper.get("_usage", {})

    try:
        edges, usage = _call_fact_llm(
            llm,
            job["prompt_text"],
            job.get("base_source") or _base_source_name(job["source_file"]),
        )
        cached.write_text(json.dumps({
            "edges": [e.to_dict() for e in edges],
            "_usage": usage,
        }, ensure_ascii=False, indent=2), encoding="utf-8")
        return edges, usage
    except Exception as error:
        doc_text = job.get("doc_text", "")
        if depth < 3 and len(doc_text) > 800:
            sub_max = max(500, len(doc_text) // 2)
            subchunks = _split_text(doc_text, sub_max)
            if len(subchunks) > 1:
                print(f"(split retry {len(subchunks)}) ", end="", flush=True)
                all_edges: list[GraphEdge] = []
                usage_total = {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0, "latency_ms": 0}
                for idx, chunk in enumerate(subchunks, start=1):
                    sub_source = f"{job['source_file']} [subpart {idx}]"
                    subjob = _build_job_for_chunk(
                        sub_source,
                        job.get("base_source") or _base_source_name(job["source_file"]),
                        chunk,
                        entities,
                    )
                    sub_edges, sub_usage = _execute_fact_job(
                        llm, subjob, entities, prompts_dir, resume, force, depth + 1
                    )
                    all_edges.extend(sub_edges)
                    for key in ("input_tokens", "output_tokens", "total_tokens", "latency_ms"):
                        usage_total[key] += int(sub_usage.get(key, 0) or 0)
                return all_edges, usage_total

        raw = ""
        (prompts_dir / f"{sf}.fact.raw_error.txt").write_text(
            f"Error: {error}\n\n_raw_content:\n{raw}", encoding="utf-8"
        )
        raise


def process_facts(
    client_dir: str,
    execute: bool = False,
    max_chars: int | None = None,
    model: str | None = None,
    resume: bool = False,
    force: bool = False,
    derive_only: bool = False,
    max_docs: int | None = None,
) -> dict:
    """Phase 2b pipeline: Fact Card Extraction."""
    t0 = time.time()
    client_path = Path(client_dir)
    chunks_dir = client_path / "knowledge" / "chunks"
    prompts_dir = chunks_dir / "facts"
    text_sections_path = chunks_dir / "text_sections.json"

    if not text_sections_path.exists():
        raise FileNotFoundError(f"text_sections.json not found: {text_sections_path}")

    print("=" * 60)
    print(f"Fact Extraction — {client_path.name}")
    print("=" * 60)

    # Step 0: Load or init graph
    graph = load_graph(client_dir)
    if graph:
        print(f"\n[0] Loaded graph: {len(graph.entities)} entities, {len(graph.edges)} edges")
    else:
        print(f"\n[0] Importing from term_glossary.json...")
        graph = import_from_glossary(client_dir)
        if graph:
            print(f"  → {len(graph.entities)} entities, {len(graph.edges)} edges")
        else:
            graph = KnowledgeGraph()
            print("  (no existing knowledge artifacts — starting fresh)")

    # Build entities reference text
    entity_lines = []
    for e in graph.entities:
        obs = (e.observations[0][:100] if e.observations else "")
        entity_lines.append(f"  - {e.name} — [{e.type}] {obs}")
    entities_text = "\n".join(entity_lines) if entity_lines else "(no terms yet)"

    if derive_only:
        derive_term_glossary(graph, client_dir)
        save_graph(graph, client_dir)
        print(f"\nDerived views regenerated.")
        return {"derived": True}

    # Step 1: Build prompts
    print(f"\n[1/4] Building prompts...")
    if max_chars is None:
        max_chars = int(os.environ.get("DOC2GEO_FACT_MAX_CHARS", "5000"))
    overlap_chars = int(os.environ.get("DOC2GEO_FACT_OVERLAP_CHARS", "80"))
    jobs = build_fact_prompts(
        str(text_sections_path),
        graph.entities,
        max_chars=max_chars,
        overlap_chars=overlap_chars,
    )
    if max_docs:
        jobs = jobs[:max_docs]

    prompts_dir.mkdir(parents=True, exist_ok=True)
    for job in jobs:
        path = prompts_dir / f"{_safe_name(job['source_file'])}.fact.prompt.md"
        path.write_text(f"{SYSTEM_PROMPT}\n\n---\n\n{job['prompt_text']}", encoding="utf-8")

    print(f"  {len(jobs)} prompt(s)")
    for j in jobs:
        print(f"    {j['char_count']:>6,} chars | {j.get('entity_count', 0):>3} terms | {j['source_file']}")

    if not execute:
        print(f"\n[2/4] Skipped (use --execute)")
        return {"client": client_path.name, "prompts": len(jobs), "executed": False}

    # Step 2: Execute via LLM API
    print(f"\n[2/4] Executing via API (model: {model or 'default'})...")
    llm = LLMClient(model=model)
    all_edges: list[GraphEdge] = []
    failed_jobs: list[str] = []
    tok_in, tok_out = 0, 0

    for i, job in enumerate(jobs):
        print(f"  [{i+1}/{len(jobs)}] {job['source_file']} ...", end=" ", flush=True)
        try:
            edges, usage = _execute_fact_job(
                llm, job, graph.entities, prompts_dir, resume, force
            )
            all_edges.extend(edges)
            tok_in += int(usage.get("input_tokens", 0) or 0)
            tok_out += int(usage.get("output_tokens", 0) or 0)
            total_tokens = int(usage.get("total_tokens", 0) or 0)
            latency_ms = int(usage.get("latency_ms", 0) or 0)
            cached_label = " cached" if total_tokens == 0 else ""
            print(f"{len(edges)} facts{cached_label} ({total_tokens} tok, {latency_ms}ms)")
        except Exception as e:
            print(f"FAILED: {e}")
            failed_jobs.append(f"{job['source_file']}: {e}")

    print(f"\n  Raw edges: {len(all_edges)}")
    if failed_jobs:
        raise RuntimeError(
            f"{len(failed_jobs)} fact-extraction LLM task(s) failed; "
            "fact extraction is incomplete.\n"
            + "\n".join(failed_jobs)
        )

    # Step 3: Dedup
    print(f"\n[3/4] Deduplicating...")
    deduped = dedup_edges(all_edges)
    print(f"  {len(all_edges)} → {len(deduped)}")

    # Step 4: Merge and save
    print(f"\n[4/4] Merging into graph...")
    existing_ids = {e.id for e in graph.entities}
    for e in deduped:
        # A graph edge is only valid when both endpoints are nodes. Fact
        # extraction may introduce a previously unseen object, so materialize
        # both source and target instead of leaving an unresolvable edge for
        # Neo4j import. __text__ remains a deliberate virtual definition node.
        endpoints = (
            (e.source, f"自动从事实抽取创建（作为源）: {e.relation} → {e.target}"),
            (e.target, f"自动从事实抽取创建（作为目标）: {e.source} → {e.relation}"),
        )
        for entity_id, observation in endpoints:
            if entity_id == "__text__" or entity_id in existing_ids:
                continue
            print(f"  + auto-create entity: {entity_id}")
            graph.add_entity(GraphEntity(
                id=entity_id,
                name=entity_id,
                type="term",
                observations=[observation],
            ))
            existing_ids.add(entity_id)
        graph.add_edge(e)
    sources = set(graph.source_docs)
    sources.update(_base_source_name(j["source_file"]) for j in jobs)
    graph.source_docs = sorted(sources)
    try:
        save_graph(graph, client_dir)
        derive_term_glossary(graph, client_dir)
    except Exception as e:
        fallback = tempfile.mktemp(suffix="_knowledge_graph_fallback.json")
        with open(fallback, "w", encoding="utf-8") as f:
            json.dump(graph.to_dict(), f, ensure_ascii=False, indent=2)
        print(f"\n[CRITICAL] Failed to save graph: {e}")
        print(f"[CRITICAL] Emergency backup written to: {fallback}")
        raise

    elapsed = time.time() - t0
    cost_cny = (tok_in / 1_000_000 * 1.0) + (tok_out / 1_000_000 * 4.0)

    print(f"\n  Graph: {len(graph.entities)} entities, {len(graph.edges)} edges (+{len(deduped)} new)")
    print(f"\n── Token / Cost ──")
    print(f"  Input:  {tok_in:>8,}")
    print(f"  Output: {tok_out:>8,}")
    print(f"  Total:  {tok_in + tok_out:>8,}")
    print(f"  Cost:   ¥{cost_cny:.2f}  (DeepSeek Flash ¥1/¥4 per M)")
    print(f"  Time:   {elapsed:.0f}s")
    print(f"\nDone. → knowledge_graph.json")

    return {
        "client": client_path.name,
        "prompts": len(jobs),
        "new_edges": len(deduped),
        "total_edges": len(graph.edges),
        "total_entities": len(graph.entities),
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "cost_cny": cost_cny,
    }


def main():
    import argparse
    p = argparse.ArgumentParser(description="Fact extraction orchestrator")
    p.add_argument("--client-dir", required=True)
    p.add_argument("--execute", action="store_true")
    p.add_argument("--resume", action="store_true")
    p.add_argument("--force", action="store_true", help="Ignore cached LLM responses")
    p.add_argument("--derive", action="store_true", help="Regenerate derived views only")
    p.add_argument(
        "--max-chars",
        type=int,
        default=int(os.environ.get("DOC2GEO_FACT_MAX_CHARS", "5000")),
        help="Max document characters per fact-extraction prompt",
    )
    p.add_argument("--model", default=None)
    p.add_argument("--max-docs", type=int, default=None, help="Limit for testing")
    args = p.parse_args()

    result = process_facts(
        client_dir=args.client_dir,
        execute=args.execute,
        max_chars=args.max_chars,
        model=args.model,
        resume=args.resume,
        force=args.force,
        derive_only=args.derive,
        max_docs=args.max_docs,
    )
    if isinstance(result, dict) and "error" in result:
        print(f"Error: {result['error']}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

"""Concept relation extraction orchestrator — Phase 2c pipeline.

Architecture (mode b: direct LLM API, no subprocess):
  build_prompts() -> execute -> parse -> dedup -> merge -> save

Usage:
  # Test: run 1 doc
  python -m ingest.relation_extraction.orchestrator \
    --client-dir clients/baishan --execute --max-docs 1

  # Full run with resume
  python -m ingest.relation_extraction.orchestrator \
    --client-dir clients/baishan --execute --resume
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
from ingest.extraction_input import extraction_sections_path
from ingest.section_text import (
    section_body_blocks,
    section_heading_line,
)
from ingest.fact_extraction.models import (
    GraphEdge,
    GraphEntity,
    KnowledgeGraph,
    CONCEPT_RELATIONS,
)
from ingest.fact_extraction.service import (
    dedup_edges,
    load_graph,
    save_graph,
)
from ingest.relation_extraction.service import parse_concept_relations
from ingest.entity_resolution import aliases_from_observations, normalize_entity_key


def _build_system_prompt() -> str:
    rel_lines = "\n".join(
        f"- {k:15s} — {v}"
        for k, v in CONCEPT_RELATIONS.items()
    )
    return (
        "You are a knowledge graph relation extraction expert. Extract semantic "
        "relationships between known glossary terms from the document.\n\n"
        "Use these relation types:\n"
        f"{rel_lines}\n\n"
        "Rules:\n"
        "1. BOTH subject AND object MUST exactly match a term from the provided list\n"
        "2. If a term name appears in the text but is NOT in the glossary list, skip it\n"
        "3. confidence: high = explicitly stated, medium = clearly implied, low = inferred\n"
        "4. context: quote the exact sentence(s) supporting this relation (Chinese, 10-100 chars)\n"
        "5. Only extract relations with clear supporting text — don't invent\n"
        "6. A dated statement, timeline item, sequential log, or table row may mention multiple terms "
        "without asserting a relationship between them. Never infer depends_on, part_of, is_a, or any "
        "other relation from co-occurrence in such a record. Extract only when the same evidence explicitly "
        "states the relation.\n"
        "7. Prioritize non-obvious relations that add knowledge beyond term definitions\n\n"
        "Return ONLY valid JSON. No explanations, no markdown fences, no preamble — "
        'start directly with {"relations":\n'
        '{"relations": [\n'
        '  {"subject": "term_A", "relation": "depends_on", "object": "term_B",\n'
        '   "confidence": "high", "context": "原文证据..."}\n]}'
    )


SYSTEM_PROMPT = _build_system_prompt()

_TEMPORAL_MARKER_RE = re.compile(
    r"(?<!\d)(?:19|20)\d{2}"
    r"(?:\s*(?:年|[./-])\s*\d{1,2}"
    r"(?:\s*(?:月|[./-])\s*\d{1,2}(?:日)?)?)?"
    r"(?!\d)|\bQ[1-4]\b",
    re.IGNORECASE,
)
_RELATION_EVIDENCE_CUES: dict[str, re.Pattern] = {
    "is_a": re.compile(r"(?:是|属于|一种|类别|类型|为)"),
    "part_of": re.compile(r"(?:组成|构成|部件|部分|包含|由.+组成)"),
    "depends_on": re.compile(r"(?:依赖|依靠|前提|需要|基于)"),
    "enhances": re.compile(r"(?:提升|增强|改善|优化)"),
    "competes_with": re.compile(r"(?:竞品|竞争|对标)"),
    "synonym_of": re.compile(r"(?:又称|也称|简称|别名|即)"),
}


def _is_temporal_cooccurrence_relation(edge: GraphEdge) -> bool:
    context = str(edge.context or "")
    if not _TEMPORAL_MARKER_RE.search(context):
        return False
    cue = _RELATION_EVIDENCE_CUES.get(edge.relation)
    return bool(cue and not cue.search(context))


def build_relation_prompts(
    text_sections_path: str,
    entities: list[GraphEntity],
    max_chars: int = 1000,
    overlap_chars: int = 80,
    exclude: set[str] | None = None,
) -> list[dict]:
    """Build relation extraction prompts from parsed sections + entities."""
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
            matched = _matching_entities_for_chunk(entities, chunk)
            if len(matched) < 2:
                continue

            sf = f"{source_file} [part {i}]" if total_parts > 1 else source_file
            entities_text = _entities_text(matched)
            jobs.append({
                "source_file": sf,
                "prompt_text": _make_user_prompt(sf, entities_text, chunk),
                "doc_text": chunk,
                "char_count": len(chunk),
                "entity_count": len(matched),
            })

    return [j for j in jobs if j["char_count"] > 0]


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


def _section_paragraphs(sec: dict) -> list[str]:
    return section_body_blocks(sec)


def _render_section(sec: dict) -> str:
    body = "\n".join(section_body_blocks(sec))
    if not body:
        return ""
    return f"{_section_heading_line(sec)}\n{body}"


def _section_heading_line(sec: dict) -> str:
    return section_heading_line(sec)


def _with_heading(sec: dict, body: str) -> str:
    body = body.strip()
    if not body:
        return ""
    return f"{_section_heading_line(sec)}\n{body}"


def _section_chunks(sec: dict, max_chars: int, overlap_chars: int = 80) -> list[str]:
    section_text = _render_section(sec).strip()
    if not section_text:
        return []
    if len(section_text) <= max_chars:
        return [section_text]

    body_chunks = []
    current = ""
    for paragraph in _section_paragraphs(sec):
        candidate = f"{current}\n{paragraph}".strip() if current else paragraph
        if current and len(_with_heading(sec, candidate)) > max_chars:
            body_chunks.append(current)
            current = ""

        if len(_with_heading(sec, paragraph)) <= max_chars:
            current = f"{current}\n{paragraph}".strip() if current else paragraph
            continue

        budget = max_chars - len(_section_heading_line(sec)) - 1
        for sentence_chunk in _split_text(paragraph, budget):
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
        for sentence in re.split(r'(?<=[。！？；.!?;•])\s*', line):
            sentence = sentence.strip()
            if not sentence:
                continue
            if len(sentence) <= max_chars:
                units.append(sentence)
            else:
                for i in range(0, len(sentence), max_chars):
                    units.append(sentence[i:i + max_chars])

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


def _matching_entities_for_chunk(entities: list[GraphEntity], doc_text: str) -> list[GraphEntity]:
    text_key = normalize_entity_key(doc_text)
    matches = []
    seen = set()
    for entity in entities:
        if entity.type == "event":
            continue
        names = [entity.name.strip(), *aliases_from_observations(entity.observations)]
        if not any(
            (name_key := normalize_entity_key(name)) and name_key in text_key
            for name in names
        ):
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
        aliases = aliases_from_observations(entity.observations)
        alias_text = f" aliases={','.join(sorted(aliases))}" if aliases else ""
        lines.append(f"  - {entity.name} — [{entity.type}]{alias_text} {obs}")
    return "\n".join(lines)


def _make_user_prompt(source_file: str, entities_text: str, doc_text: str) -> str:
    return (
        f"Document: {source_file}\n\n"
        "Known glossary terms (extract relations ONLY between these):\n"
        f"{entities_text}\n\n"
        f"---BEGIN DOCUMENT---\n{doc_text}\n---END DOCUMENT---\n\n"
        "Extract concept relations. Return ONLY valid JSON per the schema."
    )


def _relation_retry_prompt(prompt: str, reason: str) -> str:
    return (
        f"{prompt}\n\n"
        "The previous response was unusable because: "
        f"{reason}.\n"
        "Retry with stricter formatting:\n"
        "- Return ONLY valid JSON.\n"
        "- Use only the listed glossary terms as subject and object.\n"
        "- Include only relations directly supported by the document text.\n"
        "- Never infer a relation from terms that only co-occur in a dated record or chronological list.\n"
        "- If no relation is supported, return {\"relations\": []}.\n"
        "- Do not include markdown, comments, or trailing commas.\n"
        'Schema: {"relations":[{"subject":"...","relation":"uses","object":"...",'
        '"confidence":"high","context":"..."}]}\n'
    )


def _safe_name(source_file: str) -> str:
    return (source_file.replace(" ", "_").replace("/", "_")
            .replace(".", "_").replace("[", "").replace("]", ""))


def _call_relation_llm(llm: LLMClient, job: dict, entities: list[GraphEntity]) -> tuple[list[GraphEdge], dict]:
    attempts = [
        ("initial", job["prompt_text"]),
        ("format retry", _relation_retry_prompt(job["prompt_text"], "empty or invalid JSON response")),
    ]
    last_error: Exception | None = None
    last_resp = None

    for label, prompt in attempts:
        resp = llm.chat(
            system=SYSTEM_PROMPT,
            user=prompt,
            max_tokens=8192,
            reasoning_effort=get_reasoning_effort("RELATION", "none"),
        )
        last_resp = resp
        if not resp.content.strip():
            last_error = ValueError(f"{label} returned empty content")
            time.sleep(2)
            continue
        try:
            edges = parse_concept_relations(
                resp.content,
                source_file=job["source_file"],
                entities=entities,
            )
            usage = {
                "input_tokens": resp.input_tokens,
                "output_tokens": resp.output_tokens,
                "total_tokens": resp.total_tokens,
                "model": resp.model,
                "latency_ms": resp.latency_ms,
                "finish_reason": resp.finish_reason,
            }
            return edges, usage
        except Exception as error:
            last_error = error
            time.sleep(2)

    if last_resp is not None:
        raise RuntimeError(
            f"LLM returned unusable relation JSON after {len(attempts)} attempts: {last_error}; "
            f"last_content_len={len(last_resp.content or '')}; "
            f"last_total_tokens={last_resp.total_tokens}; "
            f"last_latency_ms={last_resp.latency_ms}"
        )
    raise RuntimeError(f"LLM relation extraction failed before response: {last_error}")


def _execute_relation_job(
    llm: LLMClient,
    job: dict,
    entities: list[GraphEntity],
    prompts_dir: Path,
    resume: bool,
    force: bool,
    depth: int = 0,
) -> tuple[list[GraphEdge], dict]:
    sf = _safe_name(job["source_file"])
    cached = prompts_dir / f"{sf}.relation.response.json"
    prompt_path = prompts_dir / f"{sf}.relation.prompt.md"
    prompt_path.write_text(f"{SYSTEM_PROMPT}\n\n---\n\n{job['prompt_text']}", encoding="utf-8")

    if resume and not force and cached.exists():
        wrapper = json.loads(cached.read_text(encoding="utf-8"))
        edges = [GraphEdge(**e) for e in wrapper.get("edges", [])]
        return edges, wrapper.get("_usage", {})

    try:
        edges, usage = _call_relation_llm(llm, job, entities)
        cached.write_text(json.dumps({
            "edges": [e.to_dict() for e in edges],
            "_usage": usage,
        }, ensure_ascii=False, indent=2), encoding="utf-8")
        return edges, usage
    except Exception as error:
        doc_text = job.get("doc_text", "")
        if depth < 3 and len(doc_text) > 80:
            sub_max = max(80, len(doc_text) // 2)
            subchunks = _split_text(doc_text, sub_max)
            subjobs = []
            for idx, chunk in enumerate(subchunks, start=1):
                matched = _matching_entities_for_chunk(entities, chunk)
                if len(matched) < 2:
                    continue
                sub_source = f"{job['source_file']} [subpart {idx}]"
                subjobs.append({
                    "source_file": sub_source,
                    "prompt_text": _make_user_prompt(sub_source, _entities_text(matched), chunk),
                    "doc_text": chunk,
                    "char_count": len(chunk),
                    "entity_count": len(matched),
                })
            if subjobs:
                print(f"(split retry {len(subjobs)}) ", end="", flush=True)
                all_edges: list[GraphEdge] = []
                usage_total = {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0, "latency_ms": 0}
                for subjob in subjobs:
                    sub_edges, sub_usage = _execute_relation_job(
                        llm, subjob, entities, prompts_dir, resume, force, depth + 1
                    )
                    all_edges.extend(sub_edges)
                    for key in ("input_tokens", "output_tokens", "total_tokens", "latency_ms"):
                        usage_total[key] += int(sub_usage.get(key, 0) or 0)
                return all_edges, usage_total

        (prompts_dir / f"{sf}.relation.raw_error.txt").write_text(
            f"Error: {error}", encoding="utf-8"
        )
        raise


def process_relations(
    client_dir: str,
    execute: bool = False,
    max_chars: int | None = None,
    model: str | None = None,
    resume: bool = False,
    force: bool = False,
    derive_only: bool = False,
    max_docs: int | None = None,
) -> dict:
    """Phase 2c pipeline: Concept Relation Extraction."""
    t0 = time.time()
    client_path = Path(client_dir)
    chunks_dir = client_path / "knowledge" / "chunks"
    prompts_dir = chunks_dir / "relations"
    text_sections_path = extraction_sections_path(client_path)

    if not text_sections_path.exists():
        raise FileNotFoundError(f"extraction sections not found: {text_sections_path}")

    print("=" * 60)
    print(f"Relation Extraction — {client_path.name}")
    print("=" * 60)
    print(f"  Extraction input: {text_sections_path.name}")

    graph = load_graph(client_dir)
    if not graph or not graph.entities:
        print("\n[0] ERROR: No entities found in knowledge graph. Run Phase 2b first.")
        return {"error": "No entities in knowledge graph"}

    print(f"\n[0] Loaded graph: {len(graph.entities)} entities, {len(graph.edges)} edges")

    if derive_only:
        save_graph(graph, client_dir)
        print("Graph saved. term_glossary.json was preserved as the terms-stage entity pool.")
        return {"derived": True}

    print("\n[1/4] Building prompts...")
    if max_chars is None:
        max_chars = int(os.environ.get("DOC2GEO_RELATION_MAX_CHARS", "4000"))
    overlap_chars = int(os.environ.get("DOC2GEO_RELATION_OVERLAP_CHARS", "80"))
    jobs = build_relation_prompts(
        str(text_sections_path), graph.entities, max_chars=max_chars, overlap_chars=overlap_chars
    )
    if max_docs:
        jobs = jobs[:max_docs]

    prompts_dir.mkdir(parents=True, exist_ok=True)
    for job in jobs:
        path = prompts_dir / f"{_safe_name(job['source_file'])}.relation.prompt.md"
        path.write_text(f"{SYSTEM_PROMPT}\n\n---\n\n{job['prompt_text']}", encoding="utf-8")

    print(f"  {len(jobs)} prompt(s)")
    for j in jobs:
        print(f"    {j['char_count']:>6,} chars | {j.get('entity_count', 0):>3} entities | {j['source_file']}")

    if not execute:
        print("\n[2/4] Skipped (use --execute)")
        return {"client": client_path.name, "prompts": len(jobs), "executed": False}

    print(f"\n[2/4] Executing via API (model: {model or 'default'})...")
    llm = LLMClient(model=model)
    all_edges: list[GraphEdge] = []
    failed_jobs: list[str] = []
    tok_in, tok_out = 0, 0

    for i, job in enumerate(jobs):
        print(f"  [{i+1}/{len(jobs)}] {job['source_file']} ...", end=" ", flush=True)
        try:
            edges, usage = _execute_relation_job(llm, job, graph.entities, prompts_dir, resume, force)
            all_edges.extend(edges)
            tok_in += int(usage.get("input_tokens", 0) or 0)
            tok_out += int(usage.get("output_tokens", 0) or 0)
            total_tokens = int(usage.get("total_tokens", 0) or 0)
            latency_ms = int(usage.get("latency_ms", 0) or 0)
            cached_label = " cached" if total_tokens == 0 else ""
            print(f"{len(edges)} relations{cached_label} ({total_tokens} tok, {latency_ms}ms)")
        except Exception as e:
            print(f"FAILED: {e}")
            failed_jobs.append(f"{job['source_file']}: {e}")

    if failed_jobs:
        raise RuntimeError(
            f"{len(failed_jobs)} relation-extraction LLM task(s) failed; "
            "relation extraction is incomplete.\n"
            + "\n".join(failed_jobs)
        )

    print(f"\n  Raw relations: {len(all_edges)}")
    print("\n[3/4] Deduplicating...")
    deduped = dedup_edges(all_edges)
    print(f"  {len(all_edges)} -> {len(deduped)}")
    temporal_filtered = [
        edge for edge in deduped
        if not _is_temporal_cooccurrence_relation(edge)
    ]
    if len(temporal_filtered) != len(deduped):
        print(f"  [INFO] dropped {len(deduped) - len(temporal_filtered)} dated co-occurrence relation(s)")
    deduped = temporal_filtered
    print("\n[4/4] Merging into graph...")
    for e in deduped:
        graph.add_edge(e)
    sources = set(graph.source_docs)
    sources.update(j["source_file"].split(" [")[0] for j in jobs)
    graph.source_docs = sorted(sources)

    try:
        save_graph(graph, client_dir)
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
    print(f"\n--- Token / Cost ---")
    print(f"  Input:  {tok_in:>8,}")
    print(f"  Output: {tok_out:>8,}")
    print(f"  Total:  {tok_in + tok_out:>8,}")
    print(f"  Cost:   {cost_cny:.2f} (DeepSeek Flash 1/4 per M)")
    print(f"  Time:   {elapsed:.0f}s")
    print("Done. -> knowledge_graph.json")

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
    p = argparse.ArgumentParser(description="Concept relation extraction orchestrator")
    p.add_argument("--client-dir", required=True)
    p.add_argument("--execute", action="store_true")
    p.add_argument("--resume", action="store_true")
    p.add_argument("--force", action="store_true", help="Ignore cached LLM responses")
    p.add_argument("--derive", action="store_true", help="Regenerate derived views only")
    p.add_argument(
        "--max-chars",
        type=int,
        default=int(os.environ.get("DOC2GEO_RELATION_MAX_CHARS", "1000")),
        help="Max document characters per relation-extraction prompt",
    )
    p.add_argument("--model", default=None)
    p.add_argument("--max-docs", type=int, default=None, help="Limit for testing")
    args = p.parse_args()

    result = process_relations(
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

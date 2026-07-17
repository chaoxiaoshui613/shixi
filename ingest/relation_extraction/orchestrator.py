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
import sys
import tempfile
import time
from pathlib import Path

from ingest.llm import LLMClient
from ingest.fact_extraction.models import (
    GraphEdge,
    GraphEntity,
    KnowledgeGraph,
    CONCEPT_RELATIONS,
)
from ingest.fact_extraction.service import (
    dedup_edges,
    derive_term_glossary,
    load_graph,
    save_graph,
)
from ingest.relation_extraction.service import parse_concept_relations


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
        "6. Prioritize non-obvious relations that add knowledge beyond term definitions\n\n"
        "Return ONLY valid JSON. No explanations, no markdown fences, no preamble — "
        'start directly with {"relations":\n'
        '{"relations": [\n'
        '  {"subject": "term_A", "relation": "depends_on", "object": "term_B",\n'
        '   "confidence": "high", "context": "原文证据..."}\n]}'
    )


SYSTEM_PROMPT = _build_system_prompt()


def build_relation_prompts(
    text_sections_path: str,
    entities_text: str,
    max_chars: int = 10000,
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

    def render_section(sec: dict) -> str:
        heading = sec.get("heading", "") or ""
        level = min(sec.get("level", 1), 6)
        paras = sec.get("paragraphs", [])
        text_parts = []
        for p in paras:
            t = p.get("text", "") if isinstance(p, dict) else str(p)
            if t.strip():
                text_parts.append(t.strip())
        body = " ".join(text_parts)
        return f"{'#' * level} {heading}\n{body}\n" if body else ""

    def split_text(text: str, max_chars: int) -> list[str]:
        chunks, current, current_len = [], [], 0
        for line in text.split("\n"):
            ll = len(line) + 1
            if current_len + ll > max_chars and current:
                chunks.append("\n".join(current))
                current, current_len = [], 0
            current.append(line)
            current_len += ll
        if current:
            chunks.append("\n".join(current))
        return chunks

    jobs = []
    for source_file, secs in doc_map.items():
        all_text = "\n".join(
            p for p in (render_section(s) for s in secs) if p
        )
        if not all_text.strip():
            continue

        user_prompt = (
            f"Document: {source_file}\n\n"
            f"Known glossary terms (extract relations ONLY between these):\n"
            f"{entities_text}\n\n"
            f"---BEGIN DOCUMENT---\n{all_text}\n---END DOCUMENT---\n\n"
            f"Extract concept relations. Return ONLY valid JSON per the schema."
        )

        if len(all_text) <= max_chars:
            jobs.append({
                "source_file": source_file,
                "prompt_text": user_prompt,
                "char_count": len(all_text),
            })
        else:
            chunks = split_text(all_text, max_chars)
            for i, chunk in enumerate(chunks):
                sf = f"{source_file} [part {i + 1}]" if len(chunks) > 1 else source_file
                chunk_prompt = (
                    f"Document: {source_file}\n\n"
                    f"Known glossary terms (extract relations ONLY between these):\n"
                    f"{entities_text}\n\n"
                    f"---BEGIN DOCUMENT (part {i + 1})---\n{chunk}\n---END DOCUMENT---\n\n"
                    f"Extract concept relations. Return ONLY valid JSON per the schema."
                )
                jobs.append({
                    "source_file": sf,
                    "prompt_text": chunk_prompt,
                    "char_count": len(chunk),
                })

    return [j for j in jobs if j["char_count"] > 0]


def _safe_name(source_file: str) -> str:
    return (source_file.replace(" ", "_").replace("/", "_")
            .replace(".", "_").replace("[", "").replace("]", ""))


def process_relations(
    client_dir: str,
    execute: bool = False,
    max_chars: int = 10000,
    model: str | None = None,
    resume: bool = False,
    derive_only: bool = False,
    max_docs: int | None = None,
) -> dict:
    """Phase 2c pipeline: Concept Relation Extraction."""
    t0 = time.time()
    client_path = Path(client_dir)
    chunks_dir = client_path / "knowledge" / "chunks"
    prompts_dir = chunks_dir / "relations"
    text_sections_path = chunks_dir / "text_sections.json"

    if not text_sections_path.exists():
        raise FileNotFoundError(f"text_sections.json not found: {text_sections_path}")

    print("=" * 60)
    print(f"Relation Extraction — {client_path.name}")
    print("=" * 60)

    graph = load_graph(client_dir)
    if not graph or not graph.entities:
        print("\n[0] ERROR: No entities found in knowledge graph. Run Phase 2b first.")
        return {"error": "No entities in knowledge graph"}

    print(f"\n[0] Loaded graph: {len(graph.entities)} entities, {len(graph.edges)} edges")

    entity_lines = []
    for e in graph.entities:
        obs = (e.observations[0][:100] if e.observations else "")
        entity_lines.append(f"  - {e.name} — [{e.type}] {obs}")
    entities_text = "\n".join(entity_lines)

    if derive_only:
        derive_term_glossary(graph, client_dir)
        save_graph(graph, client_dir)
        print("Derived views regenerated.")
        return {"derived": True}

    print("\n[1/4] Building prompts...")
    jobs = build_relation_prompts(
        str(text_sections_path), entities_text, max_chars=max_chars
    )
    if max_docs:
        jobs = jobs[:max_docs]

    prompts_dir.mkdir(parents=True, exist_ok=True)
    for job in jobs:
        path = prompts_dir / f"{_safe_name(job['source_file'])}.relation.prompt.md"
        path.write_text(f"{SYSTEM_PROMPT}\n\n---\n\n{job['prompt_text']}", encoding="utf-8")

    print(f"  {len(jobs)} prompt(s)")
    for j in jobs:
        print(f"    {j['char_count']:>6,} chars | {j['source_file']}")

    if not execute:
        print("\n[2/4] Skipped (use --execute)")
        return {"client": client_path.name, "prompts": len(jobs), "executed": False}

    print(f"\n[2/4] Executing via API (model: {model or 'default'})...")
    llm = LLMClient(model=model)
    all_edges: list[GraphEdge] = []
    tok_in, tok_out = 0, 0

    for i, job in enumerate(jobs):
        sf = _safe_name(job["source_file"])
        cached = prompts_dir / f"{sf}.relation.response.json"

        if resume and cached.exists():
            try:
                wrapper = json.loads(cached.read_text(encoding="utf-8"))
                edges = [GraphEdge(**e) for e in wrapper.get("edges", [])]
                all_edges.extend(edges)
                u = wrapper.get("_usage", {})
                tok_in += u.get("input_tokens", 0)
                tok_out += u.get("output_tokens", 0)
                print(f"  [{i+1}/{len(jobs)}] {job['source_file']} ... {len(edges)} relations (cached)")
                continue
            except Exception:
                pass

        print(f"  [{i+1}/{len(jobs)}] {job['source_file']} ...", end=" ", flush=True)
        try:
            resp = llm.chat(system=SYSTEM_PROMPT, user=job["prompt_text"], max_tokens=8192)
            if not resp.content.strip():
                print("(empty, retry 16K) ", end="", flush=True)
                resp = llm.chat(system=SYSTEM_PROMPT, user=job["prompt_text"], max_tokens=16384)

            edges = parse_concept_relations(
                resp.content, source_file=job["source_file"],
                entities=graph.entities,
            )
            all_edges.extend(edges)
            tok_in += resp.input_tokens
            tok_out += resp.output_tokens

            cached.write_text(json.dumps({
                "edges": [e.to_dict() for e in edges],
                "_usage": {
                    "input_tokens": resp.input_tokens,
                    "output_tokens": resp.output_tokens,
                    "total_tokens": resp.total_tokens,
                    "model": resp.model,
                    "latency_ms": resp.latency_ms,
                },
            }, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"{len(edges)} relations ({resp.total_tokens} tok, {resp.latency_ms}ms)")
        except Exception as e:
            print(f"FAILED: {e}")
            try:
                raw = resp.content[:2000] if "resp" in dir() else "(no response)"
                (prompts_dir / f"{sf}.relation.raw_error.txt").write_text(
                    f"Error: {e}\n\n_raw_content:\n{raw}", encoding="utf-8"
                )
            except Exception:
                pass

    print(f"\n  Raw relations: {len(all_edges)}")
    print("\n[3/4] Deduplicating...")
    deduped = dedup_edges(all_edges)
    print(f"  {len(all_edges)} -> {len(deduped)}")
    print("\n[4/4] Merging into graph...")
    for e in deduped:
        graph.add_edge(e)
    sources = set(graph.source_docs)
    sources.update(j["source_file"].split(" [")[0] for j in jobs)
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
    p.add_argument("--derive", action="store_true", help="Regenerate derived views only")
    p.add_argument("--max-chars", type=int, default=10000)
    p.add_argument("--model", default=None)
    p.add_argument("--max-docs", type=int, default=None, help="Limit for testing")
    args = p.parse_args()

    result = process_relations(
        client_dir=args.client_dir,
        execute=args.execute,
        max_chars=args.max_chars,
        model=args.model,
        resume=args.resume,
        derive_only=args.derive,
        max_docs=args.max_docs,
    )
    if isinstance(result, dict) and "error" in result:
        print(f"Error: {result['error']}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

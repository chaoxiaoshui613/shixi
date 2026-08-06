"""Knowledge gap detection orchestrator — Phase 3 pipeline.

Architecture (hybrid: structural analysis + mode b LLM API):
  detect_structural_gaps() -> [--execute] semantic LLM analysis -> merge -> report

Usage:
  # Structural gap analysis only (no LLM cost)
  python -m ingest.gap_detection.orchestrator --client-dir clients/baishan

  # Full run with semantic analysis
  python -m ingest.gap_detection.orchestrator --client-dir clients/baishan --execute

  # Test: semantic analysis for 1 entity cluster
  python -m ingest.gap_detection.orchestrator --client-dir clients/baishan --execute --max-clusters 1
"""

from __future__ import annotations

import json
import sys
import tempfile
import time
from collections import Counter
from pathlib import Path

from ingest.llm import LLMClient
from ingest.llm.client import get_reasoning_effort
from ingest.fact_extraction.service import load_graph
from ingest.gap_detection.models import GapReport, ClientQuestion
from ingest.gap_detection.service import (
    detect_structural_gaps,
    cluster_entities,
    build_semantic_system_prompt,
    build_cluster_prompt,
    generate_questions_from_gaps,
    parse_semantic_questions,
    save_gap_report,
)


def process_gaps(
    client_dir: str,
    execute: bool = False,
    model: str | None = None,
    resume: bool = False,
    max_clusters: int | None = None,
) -> dict:
    """Phase 3 pipeline: Knowledge Gap Detection."""
    t0 = time.time()
    client_path = Path(client_dir)
    knowledge_dir = client_path / "knowledge"

    print("=" * 60)
    print(f"Knowledge Gap Detection — {client_path.name}")
    print("=" * 60)

    # Step 0: Load graph
    graph = load_graph(client_dir)
    if not graph or not graph.entities:
        print("\n[0] ERROR: No entities found in knowledge graph. Run Phase 2b first.")
        return {"error": "No entities in knowledge graph"}

    print(f"\n[0] Loaded graph: {len(graph.entities)} entities, {len(graph.edges)} edges")

    # Step 1: Structural gap detection
    print("\n[1/4] Detecting structural gaps...")
    structural_gaps = detect_structural_gaps(graph)
    print(f"  {len(structural_gaps)} structural gap(s) found")

    by_type: dict[str, int] = Counter(g.type for g in structural_gaps)
    for t, c in sorted(by_type.items()):
        print(f"    {t:30s}: {c:>4d}")

    by_severity: dict[str, int] = Counter(g.severity for g in structural_gaps)
    for s, c in sorted(by_severity.items()):
        print(f"    severity={s:7s}: {c:>4d}")

    # Step 2: Generate questions from structural gaps
    print("\n[2/4] Generating client questions...")
    all_questions = generate_questions_from_gaps(structural_gaps)
    print(f"  {len(all_questions)} question(s) from structural gaps")

    # Step 3: Semantic LLM analysis (optional)
    semantic_questions: list = []
    if execute:
        print(f"\n[3/4] Semantic gap analysis via LLM...")
        clusters = cluster_entities(graph.entities, max_per_batch=25)
        print(f"  {len(clusters)} entity cluster(s)")

        if max_clusters:
            clusters = clusters[:max_clusters]

        prompts_dir = knowledge_dir / "chunks" / "gaps"
        prompts_dir.mkdir(parents=True, exist_ok=True)

        system_prompt = build_semantic_system_prompt()
        llm = LLMClient(model=model)
        reasoning_effort = get_reasoning_effort("GAP_DETECTION")
        tok_in, tok_out = 0, 0

        for i, cluster in enumerate(clusters):
            cluster_name = f"cluster_{i:03d}"
            cluster_label = (
                f"cluster {i+1}/{len(clusters)} "
                f"({cluster[0].type}, {len(cluster)} entities)"
            )

            cached = prompts_dir / f"{cluster_name}.semantic.response.json"
            if resume and cached.exists():
                try:
                    wrapper = json.loads(cached.read_text(encoding="utf-8"))
                    for qd in wrapper.get("questions", []):
                        if isinstance(qd, dict):
                            semantic_questions.append(ClientQuestion(
                                id=qd.get("id", ""),
                                gap_id=qd.get("gap_id", ""),
                                question=qd.get("question", ""),
                                category=qd.get("category", "general"),
                                priority=qd.get("priority", "medium"),
                                context=qd.get("context", ""),
                            ))

                    tok_in += wrapper.get("_usage", {}).get("input_tokens", 0)
                    tok_out += wrapper.get("_usage", {}).get("output_tokens", 0)
                    print(f"  [{i+1}/{len(clusters)}] {cluster_label} ... "
                          f"cached ({len(wrapper.get('questions', []))} questions)")
                    continue
                except Exception:
                    pass

            user_prompt = build_cluster_prompt(cluster, graph.edges)

            print(f"  [{i+1}/{len(clusters)}] {cluster_label} ...", end=" ", flush=True)
            try:
                resp = llm.chat(
                    system=system_prompt,
                    user=user_prompt,
                    max_tokens=8192,
                    reasoning_effort=reasoning_effort,
                )
                if not resp.content.strip():
                    print("(empty, retry 16K) ", end="", flush=True)
                    resp = llm.chat(
                        system=system_prompt,
                        user=user_prompt,
                        max_tokens=16384,
                        reasoning_effort=reasoning_effort,
                    )

                parsed = parse_semantic_questions(
                    resp.content,
                    gap_prefix=f"semantic_{cluster_name}",
                    source_cluster=cluster_name,
                )

                # If JSON parsing failed for any reason, retry with a larger token budget.
                if not parsed:
                    reason = resp.finish_reason or "parse_failure"
                    print(f"(retry 16K, {reason}) ", end="", flush=True)
                    resp = llm.chat(
                        system=system_prompt,
                        user=user_prompt,
                        max_tokens=16384,
                        reasoning_effort=reasoning_effort,
                    )
                    parsed = parse_semantic_questions(
                        resp.content,
                        gap_prefix=f"semantic_{cluster_name}",
                        source_cluster=cluster_name,
                    )
                semantic_questions.extend(parsed)
                tok_in += resp.input_tokens
                tok_out += resp.output_tokens

                cached.write_text(json.dumps({
                    "cluster": cluster_name,
                    "entity_count": len(cluster),
                    "questions": [q.to_dict() for q in parsed],
                    "_usage": {
                        "input_tokens": resp.input_tokens,
                        "output_tokens": resp.output_tokens,
                        "total_tokens": resp.total_tokens,
                        "model": resp.model,
                        "latency_ms": resp.latency_ms,
                    },
                }, ensure_ascii=False, indent=2), encoding="utf-8")

                print(f"{len(parsed)} questions ({resp.total_tokens} tok, {resp.latency_ms}ms)")
            except Exception as e:
                print(f"FAILED: {e}")

        print(f"\n  Total semantic questions: {len(semantic_questions)}")
        print(f"  Token cost — Input: {tok_in:,}, Output: {tok_out:,}")
    else:
        print(f"\n[3/4] Skipped (use --execute for LLM semantic analysis)")

    # Step 4: Build and save report
    print("\n[4/4] Building gap report...")
    all_questions.extend(semantic_questions)
    from datetime import date
    report = GapReport(
        generated_at=str(date.today()),
        client=client_path.name,
        structural_gaps=structural_gaps,
        questions=all_questions,
    )

    try:
        saved = save_gap_report(report, client_dir)
        print(f"  Saved: {saved}")
    except Exception as e:
        fallback = tempfile.mktemp(suffix="_knowledge_gaps_fallback.json")
        with open(fallback, "w", encoding="utf-8") as f:
            json.dump(report.to_dict(), f, ensure_ascii=False, indent=2)
        print(f"\n[CRITICAL] Failed to save report: {e}")
        print(f"[CRITICAL] Emergency backup written to: {fallback}")
        raise

    elapsed = time.time() - t0
    summary = report.summary
    print(f"\n--- Summary ---")
    print(f"  Structural gaps: {summary['total_structural_gaps']}")
    print(f"  Client questions: {summary['total_questions']}")
    print(f"  High priority: {summary['high_priority']}")
    print(f"  Time: {elapsed:.0f}s")
    print("Done. -> knowledge_gaps.json")

    return {
        "client": client_path.name,
        "structural_gaps": summary["total_structural_gaps"],
        "questions": summary["total_questions"],
        "high_priority": summary["high_priority"],
        "time_s": elapsed,
    }


def main():
    import argparse
    p = argparse.ArgumentParser(description="Knowledge gap detection orchestrator")
    p.add_argument("--client-dir", required=True)
    p.add_argument("--execute", action="store_true",
                   help="Run LLM semantic gap analysis")
    p.add_argument("--resume", action="store_true",
                   help="Skip cached LLM responses")
    p.add_argument("--model", default=None,
                   help="LLM model override")
    p.add_argument("--max-clusters", type=int, default=None,
                   help="Limit entity clusters for testing")
    args = p.parse_args()

    result = process_gaps(
        client_dir=args.client_dir,
        execute=args.execute,
        model=args.model,
        resume=args.resume,
        max_clusters=args.max_clusters,
    )
    if isinstance(result, dict) and "error" in result:
        print(f"Error: {result['error']}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

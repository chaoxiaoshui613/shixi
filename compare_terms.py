"""Compare two LLM term extraction runs on the same prompt.

Usage:
    python compare_terms.py --client-dir clients/songliangtest_8_10
    python compare_terms.py --client-dir clients/songliangtest_8_10 --max-chars 2000
"""
import argparse
import json
import sys
from pathlib import Path

from ingest.term_extraction.orchestrator import (
    SYSTEM_PROMPT,
    build_prompts,
    _safe_name,
    execute_api_prompt,
    _parse_terms_response,
)
from ingest.llm.client import LLMClient, get_reasoning_effort


def extract_terms_from_prompt(prompt: str, model: str | None = None) -> list[dict]:
    """Call LLM once and return parsed terms list."""
    response, finish_reason = execute_api_prompt(prompt, model=model)
    if not response.strip():
        print(f"  [WARN] empty response (finish_reason={finish_reason})")
        return []
    try:
        wrapper = _parse_terms_response(response)
        return wrapper.get("terms", [])
    except Exception as e:
        print(f"  [ERROR] parse failed: {e}")
        return []


def normalize_term_name(name: str) -> str:
    """Normalize term name for comparison."""
    return name.strip().lower().replace(" ", "")


def compare_two_runs(terms_a: list[dict], terms_b: list[dict]) -> dict:
    """Compare two term lists. Returns detailed comparison."""
    map_a = {normalize_term_name(t.get("term", "")): t for t in terms_a}
    map_b = {normalize_term_name(t.get("term", "")): t for t in terms_b}

    set_a = set(map_a.keys())
    set_b = set(map_b.keys())

    both = sorted(set_a & set_b)
    only_a = sorted(set_a - set_b)
    only_b = sorted(set_b - set_a)

    return {
        "both": [map_a[k] for k in both],
        "only_a": [map_a[k] for k in only_a],
        "only_b": [map_b[k] for k in only_b],
        "count_a": len(terms_a),
        "count_b": len(terms_b),
        "count_both": len(both),
        "count_only_a": len(only_a),
        "count_only_b": len(only_b),
        "count_union": len(set_a | set_b),
    }


def print_comparison(job_source: str, result: dict):
    """Print detailed comparison for one prompt."""
    print(f"\n{'='*70}")
    print(f"文档: {job_source}")
    print(f"{'='*70}")
    print(f"  第一次: {result['count_a']} 个术语")
    print(f"  第二次: {result['count_b']} 个术语")
    print(f"  两次都有(交集): {result['count_both']} 个")
    print(f"  仅第一次: {result['count_only_a']} 个")
    print(f"  仅第二次: {result['count_only_b']} 个")
    print(f"  合并后(并集): {result['count_union']} 个")
    print(f"  一致率: {result['count_both']/max(result['count_union'],1)*100:.1f}%")

    if result["both"]:
        print(f"\n  --- 两次都抽到的术语 ({len(result['both'])}) ---")
        for t in result["both"]:
            name = t.get("term", "")
            category = t.get("category", "")
            print(f"    ✓ {name}  [{category}]")

    if result["only_a"]:
        print(f"\n  --- 仅第一次抽到 ({len(result['only_a'])}) ---")
        for t in result["only_a"]:
            name = t.get("term", "")
            category = t.get("category", "")
            print(f"    → {name}  [{category}]")

    if result["only_b"]:
        print(f"\n  --- 仅第二次抽到 ({len(result['only_b'])}) ---")
        for t in result["only_b"]:
            name = t.get("term", "")
            category = t.get("category", "")
            print(f"    ← {name}  [{category}]")


def main():
    parser = argparse.ArgumentParser(description="对比两次术语提取结果")
    parser.add_argument("--client-dir", required=True, help="Client directory path")
    parser.add_argument("--max-chars", type=int, default=2000, help="Max chars per prompt chunk")
    parser.add_argument("--model", default=None, help="Model name")
    args = parser.parse_args()

    client_path = Path(args.client_dir)
    text_sections_path = client_path / "knowledge" / "chunks" / "text_sections.json"

    if not text_sections_path.exists():
        print(f"找不到: {text_sections_path}")
        return

    # Build prompts (same as orchestrator)
    jobs = build_prompts(str(text_sections_path), max_chars=args.max_chars)
    print(f"共 {len(jobs)} 个 prompt")

    total_a = 0
    total_b = 0
    total_both = 0
    total_union = 0

    for i, job in enumerate(jobs):
        print(f"\n[{i+1}/{len(jobs)}] {job.source_file} ({job.char_count} chars)")
        print(f"  调用第一次...", end=" ", flush=True)
        terms_a = extract_terms_from_prompt(job.prompt_text, model=args.model)
        print(f"{len(terms_a)} terms")

        print(f"  调用第二次...", end=" ", flush=True)
        terms_b = extract_terms_from_prompt(job.prompt_text, model=args.model)
        print(f"{len(terms_b)} terms")

        result = compare_two_runs(terms_a, terms_b)
        print_comparison(job.source_file, result)

        total_a += result["count_a"]
        total_b += result["count_b"]
        total_both += result["count_both"]
        total_union += result["count_union"]

    # Summary
    print(f"\n{'='*70}")
    print(f"汇总")
    print(f"{'='*70}")
    print(f"  第一次总计: {total_a}")
    print(f"  第二次总计: {total_b}")
    print(f"  交集总计: {total_both}")
    print(f"  并集总计: {total_union}")
    print(f"  总体一致率: {total_both/max(total_union,1)*100:.1f}%")


if __name__ == "__main__":
    main()

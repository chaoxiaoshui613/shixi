"""Extraction validation: quality metrics, coverage checks, structural reports."""
from __future__ import annotations

import json
from pathlib import Path


def _load_json(path: Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def validate_client(client_dir: str) -> dict:
    client_path = Path(client_dir)
    knowledge_dir = client_path / "knowledge"
    raw_dir = client_path / "raw_docs"

    summary = _load_json(knowledge_dir / "ingest_summary.json")
    sections = _load_json(knowledge_dir / "chunks" / "text_sections.json")
    tables = _load_json(knowledge_dir / "chunks" / "parameters.json")

    results = {}

    for source in set(s["source_file"] for s in sections):
        doc_sections = [s for s in sections if s["source_file"] == source]
        doc_tables = [t for t in tables if t["source_file"] == source]

        total = len(doc_sections)
        empty = [s for s in doc_sections if not s["paragraphs"] and not s.get("needs_llm_segmentation")]
        empty_count = len(empty)

        all_paras = [p for s in doc_sections for p in s["paragraphs"]]
        para_lengths = [len(p) for p in all_paras]
        total_chars = sum(para_lengths)

        level_counts = {}
        for s in doc_sections:
            level_counts[s["level"]] = level_counts.get(s["level"], 0) + 1

        issues = []

        # Empty section ratio
        if total > 0:
            empty_ratio = empty_count / total
            if empty_ratio > 0.4:
                issues.append(f"High empty-section ratio: {empty_count}/{total} ({empty_ratio:.0%})")
            elif empty_ratio > 0.2:
                issues.append(f"Moderate empty-section ratio: {empty_count}/{total} ({empty_ratio:.0%})")
        else:
            empty_ratio = 0

        # Paragraph health
        if para_lengths:
            median_len = sorted(para_lengths)[len(para_lengths) // 2]
            short_paras = sum(1 for l in para_lengths if l <= 20)
            if short_paras > len(all_paras) * 0.3:
                issues.append(f"High short-paragraph ratio: {short_paras}/{len(all_paras)} ≤20 chars")
        else:
            median_len = 0
            issues.append("No paragraphs extracted")

        # Table health
        tbl_issues = 0
        for t in doc_tables:
            h = t.get("headers", [])
            if len(h) == 0 or (len(h) == 1 and not h[0]):
                tbl_issues += 1
        if tbl_issues > len(doc_tables) * 0.5 and len(doc_tables) > 2:
            issues.append(f"Poor table quality: {tbl_issues}/{len(doc_tables)} have empty headers")

        empty_headings = []
        for s in empty:
            empty_headings.append({
                "level": s["level"],
                "heading": s["heading"],
                "page": s.get("page_number"),
            })

        results[source] = {
            "file": source,
            "format": source.split(".")[-1].lower(),
            "sections": {"total": total, "empty": empty_count, "ratio": round(empty_ratio, 2)},
            "paragraphs": {"total": len(all_paras), "total_chars": total_chars, "median_len": median_len},
            "tables": {"total": len(doc_tables), "poor_quality": tbl_issues},
            "heading_levels": level_counts,
            "empty_headings": empty_headings,
            "issues": issues,
        }

    return {
        "client": client_path.name,
        "files_processed": summary["files_processed"],
        "files_failed": summary["files_failed"],
        "documents": results,
        "verdict": _verdict(results),
    }


def _verdict(results: dict) -> str:
    critical = 0
    warnings = 0
    for _, doc in results.items():
        for issue in doc["issues"]:
            if issue.startswith("High"):
                critical += 1
            else:
                warnings += 1
    if critical:
        return f"ISSUES ({critical} critical, {warnings} warnings)"
    if warnings:
        return f"WARNINGS ({warnings})"
    return "PASS"


def print_report(report: dict):
    print(f"\n{'=' * 60}")
    print(f"Validation Report — {report['client']}")
    print(f"{'=' * 60}")
    print(f"Files processed: {report['files_processed']}, failed: {report['files_failed']}")

    for name, d in report["documents"].items():
        print(f"\n  [{d['format'].upper()}] {name}")
        print(f"    Sections: {d['sections']['total']} ({d['sections']['empty']} empty, "
              f"{d['sections']['ratio']:.0%})")
        print(f"    Paragraphs: {d['paragraphs']['total']} ({d['paragraphs']['total_chars']} chars, "
              f"median {d['paragraphs']['median_len']})")
        print(f"    Tables: {d['tables']['total']} ({d['tables']['poor_quality']} poor quality)")
        print(f"    Levels: {d['heading_levels']}")

        if d["issues"]:
            print(f"    Issues:")
            for issue in d["issues"]:
                print(f"      ⚠ {issue}")

        empty_h = d.get("empty_headings", [])
        if empty_h:
            show = empty_h[:5]
            print(f"    Empty headings (first {len(show)} of {len(empty_h)}):")
            for e in show:
                page = f" p{e['page']}" if e.get("page") else ""
                print(f"      L{e['level']}{page}: {e['heading'][:60]}")
            if len(empty_h) > 5:
                print(f"      ... and {len(empty_h) - 5} more")

    print(f"\n  Verdict: {report['verdict']}")
    print(f"{'=' * 60}\n")


if __name__ == "__main__":
    import sys
    client_dir = sys.argv[1] if len(sys.argv) > 1 else "clients/baishan"
    report = validate_client(client_dir)
    print_report(report)

#!/usr/bin/env python3
"""ingest CLI: parse client documents into structured knowledge.

Usage:
    .venv/bin/python -m ingest.cli --client-dir clients/baishan
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ingest.models import to_json, ParsedDoc
from ingest.parsers import parse_one, SUPPORTED
from ingest.outline import build_outline
from ingest.quality import evaluate


def process_client(client_dir: str) -> dict:
    client_path = Path(client_dir)
    raw_dir = client_path / "raw_docs"
    knowledge_dir = client_path / "knowledge"
    chunks_dir = knowledge_dir / "chunks"

    if not raw_dir.exists():
        raise FileNotFoundError(f"raw_docs directory not found: {raw_dir}")

    knowledge_dir.mkdir(parents=True, exist_ok=True)
    chunks_dir.mkdir(parents=True, exist_ok=True)

    input_files = sorted(
        p for p in raw_dir.iterdir()
        if p.suffix.lower() in SUPPORTED and not p.name.startswith(".")
    )
    if not input_files:
        raise FileNotFoundError(f"No supported files found in {raw_dir} (supported: {set(SUPPORTED.keys())})")

    parsed_docs: list[ParsedDoc] = []
    errors = []

    print(f"Found {len(input_files)} file(s) to process\n")

    for path in input_files:
        print(f"  [{path.suffix[1:].upper()}] {path.name} ...", end=" ", flush=True)
        try:
            parsed = parse_one(str(path))
            parsed_docs.append(parsed)
            q = evaluate(parsed)
            status = "⚠" if q["warnings"] else "✓"
            print(f"{status}  {q['sections']} sections, {q['paragraphs']} paragraphs, {q['tables']} tables")
        except Exception as e:
            errors.append({"file": path.name, "error": str(e)})
            print(f"✗ FAILED: {e}")

    outline = build_outline(parsed_docs)
    with open(knowledge_dir / "document_outline.json", "w", encoding="utf-8") as fp:
        fp.write(to_json(outline, indent=2))
    print(f"\n  ✓ document_outline.json")

    all_tables = []
    for doc in parsed_docs:
        for tbl in doc.tables:
            all_tables.append({
                "source_file": doc.source_file,
                "headers": tbl.headers,
                "rows": tbl.rows,
                "nearest_heading": tbl.nearest_heading,
            })
    with open(chunks_dir / "parameters.json", "w", encoding="utf-8") as fp:
        fp.write(to_json(all_tables, indent=2))
    print(f"  ✓ parameters.json ({len(all_tables)} tables)")

    all_sections = []
    for doc in parsed_docs:
        for sec in doc.sections:
            all_sections.append({
                "source_file": doc.source_file,
                "heading": sec.heading,
                "level": sec.level,
                "paragraphs": sec.paragraphs,
                "page_number": sec.page_number,
                "needs_llm_segmentation": sec.needs_llm_segmentation,
                "tables": [{"headers": t.headers, "rows": t.rows} for t in sec.tables],
            })
    with open(chunks_dir / "text_sections.json", "w", encoding="utf-8") as fp:
        fp.write(to_json(all_sections, indent=2))
    print(f"  ✓ text_sections.json ({len(all_sections)} sections)")

    summary = {
        "client_dir": str(client_path),
        "files_processed": len(parsed_docs),
        "files_failed": len(errors),
        "errors": errors,
        "total_sections": len(all_sections),
        "total_tables": len(all_tables),
        "output_files": [
            str(knowledge_dir / "document_outline.json"),
            str(chunks_dir / "parameters.json"),
            str(chunks_dir / "text_sections.json"),
        ],
    }
    with open(knowledge_dir / "ingest_summary.json", "w", encoding="utf-8") as fp:
        fp.write(to_json(summary, indent=2))
    print(f"  ✓ ingest_summary.json")

    if errors:
        print(f"\n  ⚠ {len(errors)} file(s) failed:")
        for e in errors:
            print(f"     - {e['file']}: {e['error']}")

    return summary


def main():
    parser = argparse.ArgumentParser(description="GEO ingest - document parsing pipeline")
    parser.add_argument("--client-dir", required=True, help="Path to client directory (must contain raw_docs/)")
    parser.add_argument("--validate", action="store_true", help="Run validation on existing output and exit")
    args = parser.parse_args()

    if args.validate:
        from ingest.validate import validate_client, print_report
        report = validate_client(args.client_dir)
        print_report(report)
        return

    try:
        summary = process_client(args.client_dir)
        print(f"\nDone. {summary['files_processed']} file(s) processed.")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

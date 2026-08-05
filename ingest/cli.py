#!/usr/bin/env python3
"""Parse client documents into doc2geo structured ingest JSON."""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from ingest.models import ParsedDoc, to_json
from ingest.outline import build_outline
from ingest.parsers import SUPPORTED, parse_one
from ingest.quality import evaluate


OK = "OK"
WARN = "WARN"
FAIL = "FAILED"


def is_ignored_source(path: Path) -> bool:
    return path.name.startswith(".") or path.name.startswith("~$")


def configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8", errors="replace")


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


def process_client(
    client_dir: str,
    only_file: str | None = None,
    output_dir: str | None = None,
) -> dict:
    client_path = Path(client_dir)
    raw_dir = client_path / "raw_docs"
    knowledge_dir = Path(output_dir).resolve() if output_dir else client_path / "knowledge"
    chunks_dir = knowledge_dir / "chunks"

    if not raw_dir.exists():
        raise FileNotFoundError(f"raw_docs directory not found: {raw_dir}")

    knowledge_dir.mkdir(parents=True, exist_ok=True)
    chunks_dir.mkdir(parents=True, exist_ok=True)

    if only_file:
        candidate = Path(only_file).resolve()
        if not candidate.exists():
            raise FileNotFoundError(f"Input file not found: {candidate}")
        if is_ignored_source(candidate):
            raise ValueError(f"Ignored temporary/source control file: {candidate.name}")
        if candidate.suffix.lower() not in SUPPORTED:
            raise ValueError(f"Unsupported file type: {candidate.suffix}")
        input_files = [candidate]
    else:
        input_files = sorted(
            p for p in raw_dir.iterdir()
            if p.suffix.lower() in SUPPORTED and not is_ignored_source(p)
        )
    if not input_files:
        raise FileNotFoundError(
            f"No supported files found in {raw_dir} (supported: {set(SUPPORTED.keys())})"
        )

    parsed_docs: list[ParsedDoc] = []
    errors = []

    print(f"Found {len(input_files)} file(s) to process\n")

    for path in input_files:
        print(f"  [{path.suffix[1:].upper()}] {path.name} ...", end=" ", flush=True)
        try:
            parsed = parse_one(str(path))
            parsed_docs.append(parsed)
            quality = evaluate(parsed)
            status = WARN if quality["warnings"] else OK
            print(
                f"{status} [{parsed.parser_backend}] "
                f"{quality['sections']} sections, "
                f"{quality['paragraphs']} paragraphs, "
                f"{quality['tables']} tables"
            )
        except Exception as exc:
            errors.append({"file": path.name, "error": str(exc)})
            print(f"{FAIL}: {exc}")

    outline = build_outline(parsed_docs)
    with open(knowledge_dir / "document_outline.json", "w", encoding="utf-8") as fp:
        fp.write(to_json(outline, indent=2))
    print(f"\n  {OK} document_outline.json")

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
    print(f"  {OK} parameters.json ({len(all_tables)} tables)")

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
    print(f"  {OK} text_sections.json ({len(all_sections)} sections)")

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
    print(f"  {OK} ingest_summary.json")

    if errors:
        print(f"\n  {WARN} {len(errors)} file(s) failed:")
        for item in errors:
            print(f"     - {item['file']}: {item['error']}")

    return summary


def main() -> None:
    configure_stdio()
    parser = argparse.ArgumentParser(description="GEO ingest - document parsing pipeline")
    parser.add_argument("--env-file", default=".env", help="Path to .env file")
    parser.add_argument("--client-dir", required=True, help="Client directory containing raw_docs/")
    parser.add_argument("--file", default=None, help="Parse one source document for testing")
    parser.add_argument("--output-dir", default=None, help="Output directory for parsed JSON")
    parser.add_argument("--validate", action="store_true", help="Run validation on existing output and exit")
    args = parser.parse_args()
    load_dotenv(Path(args.env_file).resolve())

    if args.validate:
        from ingest.validate import print_report, validate_client

        report = validate_client(args.client_dir)
        print_report(report)
        return

    try:
        output_dir = args.output_dir
        if args.file and output_dir is None:
            output_dir = str(Path(args.client_dir) / "knowledge" / "test_parse")
        summary = process_client(args.client_dir, only_file=args.file, output_dir=output_dir)
        print(f"\nDone. {summary['files_processed']} file(s) processed.")
        if summary["files_failed"]:
            sys.exit(1)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

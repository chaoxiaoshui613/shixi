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
    force: bool = False,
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

    # --- 增量模式：跳过已解析的文件，只解析新文件 ---
    import json as _json

    text_sections_path = chunks_dir / "text_sections.json"
    existing_source_files: set[str] = set()
    existing_sections: list[dict] = []
    existing_tables: list[dict] = []
    existing_outline: dict = {}

    if text_sections_path.exists() and not force:
        try:
            existing_sections = _json.loads(text_sections_path.read_text(encoding="utf-8"))
            existing_source_files = {s["source_file"] for s in existing_sections}
        except (ValueError, KeyError):
            pass

    # 读取已有的 parameters.json
    params_path = chunks_dir / "parameters.json"
    if params_path.exists():
        try:
            existing_tables = _json.loads(params_path.read_text(encoding="utf-8"))
        except ValueError:
            pass

    # 读取已有的 document_outline.json
    outline_path = knowledge_dir / "document_outline.json"
    if outline_path.exists():
        try:
            existing_outline = _json.loads(outline_path.read_text(encoding="utf-8"))
        except ValueError:
            pass

    new_files = [f for f in input_files if f.name not in existing_source_files]
    skipped_count = len(input_files) - len(new_files)

    parsed_docs: list[ParsedDoc] = []
    errors = []

    if skipped_count > 0:
        print(f"Found {len(input_files)} file(s), {skipped_count} already parsed, {len(new_files)} new file(s) to process\n")
    else:
        print(f"Found {len(input_files)} file(s) to process\n")

    if not new_files and existing_sections:
        print("  No new files to process. Skipping ingest.")
        return

    for path in new_files:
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

    # 合并新解析结果到已有数据（追加，不覆盖）
    new_outline = build_outline(parsed_docs)
    all_outline: dict
    if existing_outline:
        all_outline = {
            "sections": existing_outline.get("sections", []) + new_outline["sections"],
            "tables": existing_outline.get("tables", []) + new_outline["tables"],
            "stats": new_outline["stats"],
        }
    else:
        all_outline = new_outline
    with open(outline_path, "w", encoding="utf-8") as fp:
        fp.write(to_json(all_outline, indent=2))
    print(f"\n  {OK} document_outline.json ({all_outline['stats']['total_sections']} sections)")

    new_tables = []
    for doc in parsed_docs:
        for tbl in doc.tables:
            new_tables.append({
                "source_file": doc.source_file,
                "headers": tbl.headers,
                "rows": tbl.rows,
                "nearest_heading": tbl.nearest_heading,
            })
    all_tables = existing_tables + new_tables
    with open(params_path, "w", encoding="utf-8") as fp:
        fp.write(to_json(all_tables, indent=2))
    print(f"  {OK} parameters.json ({len(all_tables)} tables)")

    new_sections = []
    for doc in parsed_docs:
        for sec in doc.sections:
            new_sections.append({
                "source_file": doc.source_file,
                "heading": sec.heading,
                "level": sec.level,
                "paragraphs": sec.paragraphs,
                "page_number": sec.page_number,
                "needs_llm_segmentation": sec.needs_llm_segmentation,
                "tables": [{"headers": t.headers, "rows": t.rows} for t in sec.tables],
            })
    all_sections = existing_sections + new_sections
    with open(text_sections_path, "w", encoding="utf-8") as fp:
        fp.write(to_json(all_sections, indent=2))
    print(f"  {OK} text_sections.json ({len(all_sections)} sections, +{len(new_sections)} new)")

    summary = {
        "client_dir": str(client_path),
        "files_processed": len(new_files),
        "files_skipped": skipped_count,
        "files_failed": len(errors),
        "errors": errors,
        "total_sections": len(all_sections),
        "total_tables": len(all_tables),
        "new_sections": len(new_sections),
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
    parser.add_argument("--force", action="store_true", help="Re-parse all files, ignoring existing data")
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
        summary = process_client(args.client_dir, only_file=args.file, output_dir=output_dir, force=args.force)
        if summary is None:
            print("\nDone. 0 file(s) processed.")
            return
        print(f"\nDone. {summary['files_processed']} file(s) processed.")
        if summary["files_failed"]:
            sys.exit(1)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

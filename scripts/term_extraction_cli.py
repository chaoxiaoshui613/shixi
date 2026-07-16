#!/usr/bin/env python3
"""CLI entrypoint for term extraction.

Usage:
  # Standalone LLM mode (requires ANTHROPIC_API_KEY)
  python scripts/term_extraction_cli.py --client-dir clients/baishan

  # Specify output path
  python scripts/term_extraction_cli.py --client-dir clients/baishan --output custom_path.json

  # Dry-run: print stats without calling LLM
  python scripts/term_extraction_cli.py --client-dir clients/baishan --dry-run
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Ensure project root is on path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from ingest.term_extraction import extract_and_build_glossary
from ingest.term_extraction.service import load_chunks


def dry_run(client_dir: str) -> None:
    chunks_path = Path(client_dir) / "knowledge" / "chunks" / "text_sections.json"
    docs = load_chunks(str(chunks_path))
    total_sections = sum(len(v) for v in docs.values())
    total_chars = sum(
        len(p) for sections in docs.values()
        for s in sections for p in s.get("paragraphs", [])
    )
    print(f"Client: {Path(client_dir).name}")
    print(f"Documents: {len(docs)}")
    print(f"Total sections: {total_sections}")
    print(f"Total text chars: {total_chars}")
    print(f"Estimated LLM calls: ~{sum(len(v) // 40 + 1 for v in docs.values())}")
    for src, sections in sorted(docs.items()):
        paras = sum(len(s.get("paragraphs", [])) for s in sections)
        chars = sum(len(p) for s in sections for p in s.get("paragraphs", []))
        print(f"  {src}: {len(sections)} sections, {paras} paras, {chars} chars")


def main():
    parser = argparse.ArgumentParser(description="Term extraction from parsed documents")
    parser.add_argument("--client-dir", required=True, help="Path to client directory")
    parser.add_argument("--output", help="Output path for glossary JSON")
    parser.add_argument("--dry-run", action="store_true", help="Print stats without extracting")
    args = parser.parse_args()

    if args.dry_run:
        dry_run(args.client_dir)
        return

    extract_and_build_glossary(args.client_dir, args.output)


if __name__ == "__main__":
    main()

"""Term extraction orchestration — pure data processing, no LLM calls.

This module:
1. Reads parsed sections from text_sections.json
2. Groups and prepares context for LLM processing
3. Post-processes: parses raw LLM output → dedup → merge → save

The actual LLM extraction is performed by Claude Code CLI (Layer 2).
"""
from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path
from typing import Optional

from ingest.term_extraction.models import Glossary, Term


def load_chunks(chunks_path: str) -> dict[str, list[dict]]:
    """Load text_sections.json and group by source_file."""
    path = Path(chunks_path)
    if not path.exists():
        raise FileNotFoundError(f"Chunks file not found: {chunks_path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    docs: dict[str, list[dict]] = {}
    for sec in data:
        src = sec.get("source_file", "unknown")
        docs.setdefault(src, []).append(sec)
    return docs


def section_to_text(sec: dict) -> str:
    """Render a section as plain text for LLM consumption."""
    lines = []
    heading = sec.get("heading", "") or ""
    level = sec.get("level", 1)
    lines.append(f"[H{level}] {heading}")
    for p in sec.get("paragraphs", []):
        if p.strip():
            lines.append(p)
    for t in sec.get("tables", []):
        if isinstance(t, dict):
            rows = t.get("rows", [])
        else:
            rows = getattr(t, "rows", [])
        if rows:
            lines.append(f"[表格: {len(rows)} 行]")
    return "\n".join(lines)


def build_doc_context(source_file: str, sections: list[dict], max_chars: int = 12000) -> str:
    """Build a document-level context string for LLM term extraction."""
    parts = [f"文档: {source_file}\n"]
    char_count = 0
    for sec in sections:
        text = section_to_text(sec)
        if char_count + len(text) > max_chars:
            parts.append("\n...（因长度限制截断，后续内容见下一批）")
            break
        parts.append(text)
        char_count += len(text)
    return "\n".join(parts)


CATEGORY_MAP = {
    "产品服务": "concept",
    "产品": "product",
    "服务": "concept",
    "概念": "concept",
    "acronym": "acronym",
    "concept": "concept",
    "product": "product",
    "jargon": "jargon",
}


def _normalize_category(cat: str) -> str:
    return CATEGORY_MAP.get(cat.lower(), "jargon" if cat.isascii() else "concept")


def parse_llm_terms(raw_json: str) -> list[Term]:
    """Parse LLM output (JSON array) into Term objects.

    Handles markdown code fences and partial JSON recovery.
    """
    cleaned = raw_json.strip()
    # Strip markdown fences
    if cleaned.startswith("```json"):
        cleaned = cleaned[7:]
    elif cleaned.startswith("```"):
        cleaned = cleaned[3:]
    if cleaned.endswith("```"):
        cleaned = cleaned[:-3]
    cleaned = cleaned.strip()

    # Locate JSON array
    start = cleaned.find("[")
    end = cleaned.rfind("]")
    if start == -1 or end == -1:
        raise ValueError("No JSON array found in LLM output")

    cleaned = cleaned[start:end + 1]
    entries = json.loads(cleaned)

    terms = []
    for e in entries:
        terms.append(Term(
            term=e.get("term", "unknown"),
            plain=e.get("plain", ""),
            category=_normalize_category(e.get("category", "")),
            source=e.get("source", ""),
            variants=e.get("variants", []),
        ))
    return terms


def dedup_and_merge(terms: list[Term]) -> list[Term]:
    """Deduplicate terms across documents.

    Same term name → keep the longest plain explanation.
    """
    best: dict[str, Term] = {}
    for t in terms:
        key = t.term.strip().lower()
        if key not in best:
            best[key] = t
        else:
            existing = best[key]
            # Keep longer explanation (more detailed)
            if len(t.plain) > len(existing.plain):
                existing.plain = t.plain
            # Merge sources
            if t.source and t.source not in existing.source:
                existing.source = existing.source + ", " + t.source
            # Merge variants
            existing_variants = set(existing.variants)
            for v in t.variants:
                if v not in existing_variants:
                    existing.variants.append(v)
    return list(best.values())


def build_and_save_glossary(
    client_dir: str,
    llm_raw_output: str,
    output_path: Optional[str] = None,
) -> Glossary:
    """Parse LLM output → dedup → save glossary JSON."""
    terms = parse_llm_terms(llm_raw_output)
    terms = dedup_and_merge(terms)

    # Determine source docs from terms
    source_docs = list(set(t.source for t in terms if t.source))

    glossary = Glossary(
        generated_at=str(date.today()),
        source_docs=source_docs,
        terms=terms,
    )

    if output_path is None:
        output_path = str(Path(client_dir) / "knowledge" / "term_glossary.json")

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        json.dumps(glossary.to_dict(), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return glossary


def glossary_stats(client_dir: str) -> dict:
    """Print stats for an existing glossary."""
    path = Path(client_dir) / "knowledge" / "term_glossary.json"
    if not path.exists():
        return {"exists": False}
    data = json.loads(path.read_text(encoding="utf-8"))
    meta = data.get("meta", {})
    terms = data.get("terms", [])
    cats = {}
    for t in terms:
        c = t.get("category", "unknown")
        cats[c] = cats.get(c, 0) + 1
    return {
        "exists": True,
        "term_count": meta.get("term_count", len(terms)),
        "source_docs": meta.get("source_docs", []),
        "categories": cats,
    }

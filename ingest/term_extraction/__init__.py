"""Term extraction — pure data processing layer.

NO LLM API calls. The actual extraction runs via Claude Code CLI (Layer 2).
This module handles: data models, prompt construction, output parsing, dedup.
"""
from ingest.term_extraction.models import Term, Glossary
from ingest.term_extraction.service import (
    load_chunks,
    build_doc_context,
    parse_llm_terms,
    dedup_and_merge,
    build_and_save_glossary,
    glossary_stats,
)

__all__ = [
    "Term", "Glossary",
    "load_chunks", "build_doc_context",
    "parse_llm_terms", "dedup_and_merge",
    "build_and_save_glossary", "glossary_stats",
]

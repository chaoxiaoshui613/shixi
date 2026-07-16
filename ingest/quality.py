from __future__ import annotations

from ingest.models import ParsedDoc


def evaluate(doc: ParsedDoc) -> dict:
    total_paras = sum(len(s.paragraphs) for s in doc.sections)
    total_tables_in_sections = sum(len(s.tables) for s in doc.sections)

    level_counts = {}
    for s in doc.sections:
        level_counts[s.level] = level_counts.get(s.level, 0) + 1

    empty_sections = sum(
        1 for s in doc.sections if not s.paragraphs and not s.tables and not s.needs_llm_segmentation
    )

    warnings = []
    if total_paras == 0:
        warnings.append("No paragraphs extracted")
    if empty_sections > len(doc.sections) * 0.3:
        warnings.append(f"Empty sections: {empty_sections}/{len(doc.sections)} ({empty_sections * 100 // max(len(doc.sections), 1)}%)")

    all_text = " ".join(p for s in doc.sections for p in s.paragraphs)

    return {
        "source": doc.source_file,
        "format": doc.file_type,
        "sections": len(doc.sections),
        "paragraphs": total_paras,
        "tables": len(doc.tables),
        "text_chars": len(all_text),
        "heading_levels": level_counts,
        "empty_sections": empty_sections,
        "has_native_toc": doc.has_native_toc,
        "warnings": warnings,
        "status": "REVIEW" if warnings else "OK",
    }

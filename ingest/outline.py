from __future__ import annotations

from ingest.models import ParsedDoc


def build_outline(docs: list[ParsedDoc]) -> dict:
    sections_out = []
    tables_out = []
    sec_counter = 0
    tbl_counter = 0
    needs_llm = 0

    for doc in docs:
        for sec in doc.sections:
            sec_counter += 1
            if sec.needs_llm_segmentation:
                needs_llm += 1
            sections_out.append({
                "id": f"s{sec_counter}",
                "source_file": doc.source_file,
                "heading": sec.heading,
                "level": sec.level,
                "paragraphs": len(sec.paragraphs),
                "char_count": sum(len(p) for p in sec.paragraphs),
                "needs_llm_segmentation": sec.needs_llm_segmentation,
            })
        for tbl in doc.tables:
            tbl_counter += 1
            tables_out.append({
                "id": f"t{tbl_counter}",
                "source_file": doc.source_file,
                "row_count": len(tbl.rows),
                "headers": tbl.headers[:5],
                "nearest_heading": tbl.nearest_heading,
            })

    return {
        "sections": sections_out,
        "tables": tables_out,
        "stats": {
            "total_files": len(docs),
            "total_sections": sec_counter,
            "total_tables": tbl_counter,
            "sections_needing_llm_segmentation": needs_llm,
        },
    }

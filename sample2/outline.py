"""
把多个文件的解析结果，汇总成一份客户级别的大纲索引。
这一步只做汇总编号，不做语义理解。
"""


def build_outline(parsed_docs: list) -> dict:
    """
    parsed_docs: [{"source_file":..., "sections":[...], "tables":[...], ...}, ...]
    返回:
    {
        "sections": [{"id": "s1", "source_file":..., "heading":..., "level":..., "needs_llm_segmentation": bool}],
        "tables": [{"id": "t1", ...}],
        "stats": {...}
    }
    """
    outline_sections = []
    outline_tables = []
    section_counter = 0
    table_counter = 0
    needs_llm_segmentation_count = 0

    for doc in parsed_docs:
        for sec in doc.get("sections", []):
            section_counter += 1
            sid = f"s{section_counter}"
            if sec.get("needs_llm_segmentation"):
                needs_llm_segmentation_count += 1
            outline_sections.append({
                "id": sid,
                "source_file": doc["source_file"],
                "heading": sec["heading"],
                "level": sec["level"],
                "char_count": len(sec.get("text", "")),
                "needs_llm_segmentation": sec.get("needs_llm_segmentation", False),
            })

        for tbl in doc.get("tables", []):
            table_counter += 1
            tid = f"t{table_counter}"
            outline_tables.append({
                "id": tid,
                "source_file": doc["source_file"],
                "table_id": tbl["table_id"],
                "row_count": len(tbl.get("rows", [])),
                # 定位信息因格式而异：docx用最近标题，pdf用页码，xlsx用sheet名，pptx用页码
                "location": (
                    tbl.get("nearest_heading")
                    or tbl.get("sheet_name")
                    or (f"page_{tbl['page']}" if "page" in tbl else None)
                    or (f"slide_{tbl['slide']}" if "slide" in tbl else None)
                ),
            })

    return {
        "sections": outline_sections,
        "tables": outline_tables,
        "stats": {
            "total_files": len(parsed_docs),
            "total_sections": section_counter,
            "total_tables": table_counter,
            "sections_needing_llm_segmentation": needs_llm_segmentation_count,
        },
    }

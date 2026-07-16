"""
pptx解析器
职责：把.pptx文件解析成结构化的 sections（每页一个section，heading取标题占位符，
text取其余文本框内容）+ tables（页内表格独立抽取，不经LLM改写）

客户常见用法：培训/介绍类PPT当素材给，标题层级不像docx那样规范，
这里用"每页当一个section"的粒度处理，比强行按标题层级分更稳妥，
因为PPT本身就是按页组织内容的。

备注frames（演讲者备注）默认一并纳入text，因为备注里经常有正文没写全的补充说明，
GEO素材场景下这类信息也有价值，不建议丢弃。
"""
from pptx import Presentation
from pptx.util import Emu


def _extract_title(slide) -> str:
    if slide.shapes.title and slide.shapes.title.text.strip():
        return slide.shapes.title.text.strip()
    return "（无标题）"


def _extract_body_text(slide, title_shape_id) -> str:
    parts = []
    for shape in slide.shapes:
        if shape.shape_id == title_shape_id:
            continue  # 标题已经单独取过，避免重复
        if shape.has_text_frame and shape.text_frame.text.strip():
            parts.append(shape.text_frame.text.strip())
    return "\n".join(parts)


def _extract_notes(slide) -> str:
    if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
        return slide.notes_slide.notes_text_frame.text.strip()
    return ""


def _extract_tables(slide, slide_index: int, source_file: str, table_index_start: int):
    tables = []
    table_index = table_index_start
    for shape in slide.shapes:
        if not shape.has_table:
            continue
        table_index += 1
        gtable = shape.table
        rows = []
        for row in gtable.rows:
            rows.append([cell.text.strip() for cell in row.cells])
        tables.append({
            "table_id": f"table_{table_index}",
            "source_file": source_file,
            "slide": slide_index,
            "rows": rows,
            "likely_header_row": rows[0] if rows else None,
        })
    return tables, table_index


def parse_pptx(filepath: str) -> dict:
    """
    返回:
    {
        "source_file": str,
        "sections": [{"heading": 标题, "level": 1, "text": 正文+备注, "slide": 页码}],
        "tables": [...]
    }
    每页固定level=1（PPT没有天然的多级标题结构，不强行伪造层级）
    """
    prs = Presentation(filepath)
    sections = []
    tables = []
    table_index = 0

    for slide_index, slide in enumerate(prs.slides, start=1):
        title = _extract_title(slide)
        title_shape_id = slide.shapes.title.shape_id if slide.shapes.title else -1
        body_text = _extract_body_text(slide, title_shape_id)
        notes_text = _extract_notes(slide)

        combined_text_parts = [t for t in [body_text, notes_text] if t]
        sections.append({
            "heading": title,
            "level": 1,
            "text": "\n".join(combined_text_parts),
            "slide": slide_index,
        })

        slide_tables, table_index = _extract_tables(slide, slide_index, filepath, table_index)
        tables.extend(slide_tables)

    return {
        "source_file": filepath,
        "sections": sections,
        "tables": tables,
    }

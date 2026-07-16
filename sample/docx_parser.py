"""
docx解析器
职责：把.docx文件解析成结构化的 sections（按标题层级切分）+ tables（独立抽取，不经LLM改写）
不做任何语义理解，只做确定性的结构提取。
"""
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
import re


HEADING_STYLE_RE = re.compile(r"^Heading (\d+)$|^标题\s*(\d+)$")


def _heading_level(style_name: str):
    """判断一个段落样式是否是标题，返回层级(1/2/3...)，不是标题返回None"""
    if not style_name:
        return None
    m = HEADING_STYLE_RE.match(style_name.strip())
    if m:
        return int(m.group(1) or m.group(2))
    return None


def _table_to_dict(table: Table, table_index: int, source_file: str, nearest_heading: str):
    """把docx表格转成结构化JSON，行列原样保留，不做数值改写"""
    rows = []
    for row in table.rows:
        rows.append([cell.text.strip() for cell in row.cells])

    return {
        "table_id": f"table_{table_index}",
        "source_file": source_file,
        "nearest_heading": nearest_heading,
        "rows": rows,
        # 若首行像是表头（非纯数字），标记出来，方便下游快速识别 key-value 结构
        "likely_header_row": rows[0] if rows else None,
    }


def parse_docx(filepath: str) -> dict:
    """
    解析单个docx文件
    返回:
    {
        "source_file": str,
        "sections": [{"heading": str, "level": int, "text": str}],
        "tables": [{...}]
    }
    """
    doc = Document(filepath)
    sections = []
    tables = []

    current_heading = "（文档开头，无标题）"
    current_level = 0
    current_text_buf = []

    def flush_section():
        if current_text_buf:
            sections.append({
                "heading": current_heading,
                "level": current_level,
                "text": "\n".join(current_text_buf).strip(),
            })
        current_text_buf.clear()

    # docx的body是段落和表格混排的，需要按文档流顺序遍历，而不是分别遍历
    # python-docx没有直接暴露混排顺序的高层API，用底层xml element顺序处理
    table_index = 0
    body = doc.element.body
    para_map = {p._p: p for p in doc.paragraphs}
    table_map = {t._tbl: t for t in doc.tables}

    for child in body.iterchildren():
        if child in para_map:
            para: Paragraph = para_map[child]
            level = _heading_level(para.style.name if para.style else None)
            text = para.text.strip()
            if level:
                flush_section()
                current_heading = text or f"未命名标题_{level}"
                current_level = level
            elif text:
                current_text_buf.append(text)
        elif child in table_map:
            table: Table = table_map[child]
            table_index += 1
            tables.append(_table_to_dict(table, table_index, filepath, current_heading))

    flush_section()

    return {
        "source_file": filepath,
        "sections": sections,
        "tables": tables,
    }

"""DOCX parser: XML-level paragraph/table interleaving + font-size heading detection."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Optional

from docx import Document
from docx.table import Table as DocxTable
from docx.text.paragraph import Paragraph

from ingest.models import ParsedDoc, Section, Table


def _heading_from_style(style_name: str) -> Optional[int]:
    """Named heading styles: Heading 1/2/3, 标题 1/2/3."""
    m = re.match(r"(?:heading|标题)\s*(\d+)", (style_name or "").strip(), re.IGNORECASE)
    if m:
        return int(m.group(1))
    return None


def _heading_from_font(paragraph: Paragraph) -> Optional[int]:
    """Font-size heuristic for docs where all styles are Normal."""
    sizes = []
    for run in paragraph.runs:
        if run.font.size:
            sizes.append(run.font.size)
    if not sizes:
        return None

    avg_pt = sum(sizes) / len(sizes) / 12700
    text = paragraph.text.strip()

    if avg_pt >= 22:
        return 1
    elif avg_pt >= 16:
        return 2
    elif avg_pt >= 14 and len(text) < 50 and not text[-1] in "。，；：":
        return 3
    return None


def _is_heading(paragraph: Paragraph) -> Optional[int]:
    style_name = paragraph.style.name if paragraph.style else ""
    level = _heading_from_style(style_name)
    if level is not None:
        return level
    return _heading_from_font(paragraph)


def _table_to_model(table: DocxTable, source_file: str, near_heading: str) -> Table:
    rows_data = [[cell.text.strip() for cell in row.cells] for row in table.rows]
    headers = rows_data[0] if rows_data else []
    data = rows_data[1:] if len(rows_data) > 1 else []
    return Table(headers=headers, rows=data, source_file=source_file, nearest_heading=near_heading)


def parse(filepath: str) -> ParsedDoc:
    doc = Document(filepath)
    source = Path(filepath).name

    sections: list[Section] = []
    all_tables: list[Table] = []
    current: Optional[Section] = None
    near_heading = "（文档开头）"

    body = doc.element.body
    para_map = {p._p: p for p in doc.paragraphs}
    table_map = {t._tbl: t for t in doc.tables}

    for child in body.iterchildren():
        if child in para_map:
            para = para_map[child]
            text = para.text.strip()
            if not text:
                continue

            level = _is_heading(para)
            if level is not None:
                if current:
                    sections.append(current)
                near_heading = text
                current = Section(heading=text, level=level, paragraphs=[], tables=[])
            else:
                if current is not None:
                    current.paragraphs.append(text)
                else:
                    current = Section(heading=near_heading, level=0, paragraphs=[text], tables=[])

        elif child in table_map:
            tbl = _table_to_model(table_map[child], source, near_heading)
            all_tables.append(tbl)
            if current is not None:
                current.tables.append(tbl)
            else:
                current = Section(heading=near_heading, level=0, paragraphs=[], tables=[tbl])

    if current:
        sections.append(current)

    for sec in sections:
        if not sec.paragraphs and not sec.tables:
            sec.needs_llm_segmentation = True

    return ParsedDoc(
        source_file=source,
        file_type="docx",
        total_pages=None,
        sections=sections,
        tables=all_tables,
    )

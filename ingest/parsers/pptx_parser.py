"""PPTX parser: slide-by-slide text extraction + table extraction."""
from __future__ import annotations

from pathlib import Path
from typing import Optional

from pptx import Presentation
from pptx.shapes.group import GroupShape
from pptx.table import Table as PptxTable

from ingest.models import ParsedDoc, Section, Table

FONT_SIZE_H1 = 22
FONT_SIZE_H2 = 16
FONT_SIZE_H3 = 14


def _font_size_pt(shape) -> Optional[float]:
    """Best-effort font size from the first paragraph run in a shape."""
    try:
        for para in shape.text_frame.paragraphs:
            for run in para.runs:
                if run.font.size:
                    return run.font.size.pt
        return None
    except Exception:
        return None


def _heading_level_from_text(text: str, font_pt: Optional[float]) -> Optional[int]:
    """Heuristic: infer heading level from font size + text characteristics."""
    raw = text.strip()
    if not raw or font_pt is None:
        return None

    if font_pt >= FONT_SIZE_H1:
        return 1
    if font_pt >= FONT_SIZE_H2:
        return 2
    if font_pt >= FONT_SIZE_H3 and len(raw) < 50 and raw[-1] not in "。，；：":
        return 3
    return None


def _extract_notes(slide) -> str:
    """Extract speaker notes (演讲者备注) — often contains supplementary explanations."""
    try:
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            return slide.notes_slide.notes_text_frame.text.strip()
    except Exception:
        pass
    return ""


def _extract_table(model: PptxTable, source_file: str, near_heading: str) -> Table:
    rows_data = []
    for row in model.rows:
        cells = [cell.text.strip() for cell in row.cells]
        rows_data.append(cells)
    headers = rows_data[0] if rows_data else []
    data = rows_data[1:] if len(rows_data) > 1 else []
    return Table(headers=headers, rows=data, source_file=source_file, nearest_heading=near_heading)


def _walk_shapes(shapes):
    """Recursively iterate shapes, flattening GroupShape hierarchies.

    PPT Group Shapes contain child shapes (textboxes, auto shapes, tables,
    even nested groups).  Without recursion, text inside groups is silently lost.
    PPTX format is an XML tree — no circular references possible.
    """
    for shape in shapes:
        if isinstance(shape, GroupShape):
            yield from _walk_shapes(shape.shapes)
        else:
            yield shape


def parse(filepath: str) -> ParsedDoc:
    prs = Presentation(filepath)
    source = Path(filepath).name

    sections: list[Section] = []
    all_tables: list[Table] = []

    for slide_index, slide in enumerate(prs.slides, 1):
        # Determine slide title and heading level
        slide_title = ""
        title_shape = slide.shapes.title
        title_shape_id = None
        if title_shape and title_shape.has_text_frame:
            slide_title = title_shape.text.strip()
            font_pt = _font_size_pt(title_shape)
            title_shape_id = title_shape.shape_id
        else:
            font_pt = None

        # If no title from placeholder, look at the largest text shape (incl. groups)
        if not slide_title:
            best_text = ""
            best_size = 0
            best_shape_id = None
            for shape in _walk_shapes(slide.shapes):
                if shape.has_text_frame:
                    pt = _font_size_pt(shape)
                    text = shape.text.strip()
                    if pt and pt > best_size and text:
                        best_size = pt
                        best_text = text
                        best_shape_id = shape.shape_id
            slide_title = best_text or f"（第 {slide_index} 页）"
            font_pt = best_size if best_size > 0 else None
            title_shape_id = best_shape_id

        level = _heading_level_from_text(slide_title, font_pt) or 1

        paragraphs: list[str] = []
        slide_tables: list[Table] = []

        for shape in _walk_shapes(slide.shapes):
            if shape.has_table:
                tbl = _extract_table(shape.table, source, slide_title)
                all_tables.append(tbl)
                slide_tables.append(tbl)
                continue

            if not shape.has_text_frame:
                continue
            if title_shape_id is not None and shape.shape_id == title_shape_id:
                continue

            for para in shape.text_frame.paragraphs:
                text = para.text.strip()
                if text:
                    paragraphs.append(text)

        notes = _extract_notes(slide)
        if notes:
            paragraphs.append(f"[演讲者备注] {notes}")

        sec = Section(
            heading=slide_title,
            level=level,
            paragraphs=paragraphs,
            tables=slide_tables,
        )
        if not paragraphs and not slide_tables:
            sec.needs_llm_segmentation = True
        sections.append(sec)

    return ParsedDoc(
        source_file=source,
        file_type="pptx",
        total_pages=len(prs.slides),
        sections=sections,
        tables=all_tables,
    )

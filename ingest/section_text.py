"""Helpers for rendering parsed sections and tables into prompt text."""

from __future__ import annotations

import re


def _cell_text(value) -> str:
    return str(value).strip()


def section_heading_line(sec: dict) -> str:
    heading = sec.get("heading", "") or ""
    level = min(sec.get("level", 1), 6)
    return f"{'#' * level} {heading}".strip()


def section_paragraphs(sec: dict) -> list[str]:
    parts: list[str] = []
    for p in sec.get("paragraphs", []) or []:
        t = p.get("text", "") if isinstance(p, dict) else str(p)
        t = t.strip()
        if t:
            parts.append(t)
    return parts


def section_body_blocks(sec: dict) -> list[str]:
    blocks = section_paragraphs(sec)
    paragraph_text = "\n".join(blocks)
    for idx, table in enumerate(sec.get("tables", []) or [], start=1):
        table_text = table_to_text(table, table_index=idx)
        if table_text and not _table_text_is_redundant(table_text, paragraph_text):
            blocks.append(table_text)
    return blocks


def _non_empty_cells(values: list) -> list[tuple[int, str]]:
    return [
        (idx, _cell_text(value))
        for idx, value in enumerate(values or [])
        if _cell_text(value)
    ]


def _is_key_value_layout(headers: list[str], rows: list[list]) -> bool:
    """Recognize form-like tables whose first row carries field/value content."""
    header_cells = _non_empty_cells(headers)
    if len(header_cells) < 2:
        return False

    has_long_header_value = any(
        idx > 0 and (len(value) >= 80 or "\n" in value)
        for idx, value in header_cells
    )
    compact_rows = [
        _non_empty_cells(row)
        for row in rows
        if _non_empty_cells(row)
    ]
    mostly_two_cells = bool(compact_rows) and all(len(row) <= 2 for row in compact_rows)
    return has_long_header_value and mostly_two_cells


def _key_value_table_lines(headers: list[str], rows: list[list]) -> list[str]:
    lines: list[str] = []
    header_cells = _non_empty_cells(headers)
    if len(header_cells) >= 2:
        lines.append(f"{header_cells[0][1]}：{header_cells[1][1]}")

    for row in rows:
        cells = _non_empty_cells(row)
        if not cells:
            continue
        if len(cells) == 1:
            lines.append(cells[0][1])
            continue
        label = cells[0][1]
        value = "；".join(cell for _, cell in cells[1:])
        lines.append(f"{label}：{value}")
    return lines


def table_row_to_sentence(headers: list[str], row: list) -> str:
    cells = [_cell_text(cell) for cell in (row or [])]
    if not cells:
        return ""

    if headers:
        parts = []
        for idx, cell in enumerate(cells):
            if not cell:
                continue
            header = headers[idx] if idx < len(headers) and _cell_text(headers[idx]) else f"第{idx + 1}列"
            parts.append(f"{header}为{cell}")
        if parts:
            return "；".join(parts) + "。"

    return "；".join(cell for cell in cells if cell) + ("。" if any(cells) else "")


def table_to_text(table: dict, table_index: int | None = None) -> str:
    headers = [_cell_text(h) for h in table.get("headers", []) or []]
    rows = table.get("rows", []) or []
    nearest_heading = _cell_text(table.get("nearest_heading", ""))

    title_parts = []
    if table_index is not None:
        title_parts.append(f"表格{table_index}")
    if nearest_heading:
        title_parts.append(nearest_heading)

    lines = []
    if title_parts:
        lines.append("；".join(title_parts) + "：")
    if _is_key_value_layout(headers, rows):
        lines.extend(_key_value_table_lines(headers, rows))
        return "\n".join(lines).strip()
    if any(headers):
        lines.append("列包括：" + "、".join(headers) + "。")
    for row in rows:
        sentence = table_row_to_sentence(headers, row)
        if sentence:
            lines.append(sentence)
    return "\n".join(lines).strip()


def _normalized_for_overlap(text: str) -> str:
    return re.sub(r"[\W_]+", "", str(text or "")).lower()


def _table_text_is_redundant(table_text: str, paragraph_text: str) -> bool:
    """Avoid sending MinerU's duplicated paragraph-and-table text twice."""
    paragraph_key = _normalized_for_overlap(paragraph_text)
    if len(paragraph_key) < 40:
        return False

    meaningful_lines = [
        _normalized_for_overlap(line)
        for line in table_text.splitlines()
        if len(_normalized_for_overlap(line)) >= 24
    ]
    if len(meaningful_lines) < 2:
        return False
    covered = sum(line in paragraph_key for line in meaningful_lines)
    return covered / len(meaningful_lines) >= 0.75


def section_to_text(sec: dict, include_tables: bool = True) -> str:
    heading = section_heading_line(sec)
    body_lines = section_body_blocks(sec) if include_tables else section_paragraphs(sec)

    body = "\n".join(body_lines).strip()
    if not body:
        return ""
    return f"{heading}\n{body}\n"

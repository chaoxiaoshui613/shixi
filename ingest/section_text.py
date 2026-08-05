"""Helpers for rendering parsed sections and tables into prompt text."""

from __future__ import annotations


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
    for idx, table in enumerate(sec.get("tables", []) or [], start=1):
        table_text = table_to_text(table, table_index=idx)
        if table_text:
            blocks.append(table_text)
    return blocks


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
    headers = [_cell_text(h) for h in table.get("headers", []) or [] if _cell_text(h)]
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
    if headers:
        lines.append("列包括：" + "、".join(headers) + "。")
    for row in rows:
        sentence = table_row_to_sentence(headers, row)
        if sentence:
            lines.append(sentence)
    return "\n".join(lines).strip()


def section_to_text(sec: dict, include_tables: bool = True) -> str:
    heading = section_heading_line(sec)
    body_lines = section_body_blocks(sec) if include_tables else section_paragraphs(sec)

    body = "\n".join(body_lines).strip()
    if not body:
        return ""
    return f"{heading}\n{body}\n"

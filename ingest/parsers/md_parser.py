"""Markdown parser: heading-based sections with simple pipe table support."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Optional

from ingest.models import ParsedDoc, Section, Table


HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
PIPE_TABLE_SEPARATOR_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$")


def _strip_inline_markup(text: str) -> str:
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[*_`~]+", "", text)
    return text.strip()


def _split_pipe_row(line: str) -> list[str]:
    row = line.strip()
    if row.startswith("|"):
        row = row[1:]
    if row.endswith("|"):
        row = row[:-1]
    return [_strip_inline_markup(cell.strip()) for cell in row.split("|")]


def _parse_table(lines: list[str], source_file: str, heading: str) -> Optional[Table]:
    if len(lines) < 2 or not PIPE_TABLE_SEPARATOR_RE.match(lines[1]):
        return None
    headers = _split_pipe_row(lines[0])
    rows = [_split_pipe_row(line) for line in lines[2:] if line.strip()]
    width = len(headers)
    normalized_rows = [
        row[:width] + [""] * max(0, width - len(row))
        for row in rows
    ]
    return Table(
        headers=headers,
        rows=normalized_rows,
        source_file=source_file,
        nearest_heading=heading,
    )


def _flush_paragraph(buffer: list[str], current: Section) -> None:
    if not buffer:
        return
    text = " ".join(line.strip() for line in buffer if line.strip()).strip()
    text = _strip_inline_markup(text)
    if text:
        current.paragraphs.append(text)
    buffer.clear()


def parse(filepath: str) -> ParsedDoc:
    path = Path(filepath)
    source = path.name
    text = path.read_text(encoding="utf-8-sig")
    lines = text.splitlines()

    sections: list[Section] = []
    tables: list[Table] = []
    current = Section(heading=path.stem, level=1, paragraphs=[], tables=[])
    paragraph_buffer: list[str] = []
    in_code_block = False
    code_buffer: list[str] = []
    i = 0

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```") or stripped.startswith("~~~"):
            if in_code_block:
                if code_buffer:
                    current.paragraphs.append("\n".join(code_buffer).strip())
                code_buffer = []
                in_code_block = False
            else:
                _flush_paragraph(paragraph_buffer, current)
                in_code_block = True
            i += 1
            continue

        if in_code_block:
            code_buffer.append(line.rstrip())
            i += 1
            continue

        heading_match = HEADING_RE.match(line)
        if heading_match:
            _flush_paragraph(paragraph_buffer, current)
            if current.paragraphs or current.tables or current.heading != path.stem:
                sections.append(current)
            current = Section(
                heading=_strip_inline_markup(heading_match.group(2)),
                level=len(heading_match.group(1)),
                paragraphs=[],
                tables=[],
            )
            i += 1
            continue

        if i + 1 < len(lines) and PIPE_TABLE_SEPARATOR_RE.match(lines[i + 1]):
            _flush_paragraph(paragraph_buffer, current)
            table_lines = [line, lines[i + 1]]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i])
                i += 1
            table = _parse_table(table_lines, source, current.heading)
            if table:
                current.tables.append(table)
                tables.append(table)
            continue

        if not stripped:
            _flush_paragraph(paragraph_buffer, current)
            i += 1
            continue

        paragraph_buffer.append(line)
        i += 1

    _flush_paragraph(paragraph_buffer, current)
    if code_buffer:
        current.paragraphs.append("\n".join(code_buffer).strip())
    if current.paragraphs or current.tables or not sections:
        sections.append(current)

    for section in sections:
        if not section.paragraphs and not section.tables:
            section.needs_llm_segmentation = True

    return ParsedDoc(
        source_file=source,
        file_type="md",
        total_pages=None,
        sections=sections,
        tables=tables,
    )

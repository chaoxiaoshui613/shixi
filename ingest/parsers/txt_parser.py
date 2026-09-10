"""Plain text parser: blank-line-delimited sections, no table support."""
from __future__ import annotations

from pathlib import Path

from ingest.models import ParsedDoc, Section


def parse(filepath: str) -> ParsedDoc:
    path = Path(filepath)
    source = path.name
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    lines = text.splitlines()

    sections: list[Section] = []
    current = Section(heading=path.stem, level=1, paragraphs=[], tables=[])
    buffer: list[str] = []

    for line in lines:
        if line.strip():
            buffer.append(line.strip())
        else:
            if buffer:
                current.paragraphs.append(" ".join(buffer))
                buffer.clear()

    if buffer:
        current.paragraphs.append(" ".join(buffer))

    if current.paragraphs:
        sections.append(current)

    if not sections:
        sections.append(current)

    return ParsedDoc(
        source_file=source,
        file_type="txt",
        total_pages=None,
        sections=sections,
        tables=[],
    )

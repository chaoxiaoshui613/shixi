"""PDF parser: TOC-first, font-size fallback + pdfplumber tables."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Optional

import fitz
import pdfplumber

from ingest.models import ParsedDoc, Section, Table


FONT_SIZE_H1 = 24
FONT_SIZE_H2 = 18
FONT_SIZE_H3 = 15

# Chart labels / metric values that happen to use large display fonts.
_NON_HEADING_RE = re.compile(
    r"^[\d\s,.+\-%TbpsMbpsGbpskbpsQPS\w@#/\\()]+$",
    re.ASCII,
)


def _heading_level(font_size: float, text: str) -> Optional[int]:
    raw = text.strip()
    if not raw or len(raw) <= 1:
        return None
    if re.match(r"^[•·●✓\s\+\-]+$", raw):
        return None

    compact = raw.replace(" ", "")
    if len(compact) <= 2:
        return None

    # Chart labels / metric values — not headings
    if _NON_HEADING_RE.match(raw):
        return None

    if font_size >= FONT_SIZE_H1:
        return 1
    if font_size >= FONT_SIZE_H2:
        return 2
    if font_size >= FONT_SIZE_H3:
        if len(raw) < 50 and raw[-1] not in "。，；：":
            return 3
    return None


def _sections_from_toc(toc: list, pages_text: list[str], source: str) -> list[Section]:
    sections = []
    for i, (level, title, start_page) in enumerate(toc):
        end_page = toc[i + 1][2] - 1 if i + 1 < len(toc) else len(pages_text)
        paragraphs = []
        for bp in range(max(0, start_page - 1), min(len(pages_text), end_page)):
            pt = pages_text[bp].strip()
            if pt:
                paragraphs.append(re.sub(r"\s+", " ", pt).strip())
        sections.append(Section(
            heading=title,
            level=min(level, 3),
            paragraphs=paragraphs,
            tables=[],
            page_number=start_page,
        ))
    return sections


def _collect_headings(fitz_doc) -> list[dict]:
    """Return all detected headings sorted by (page, y0)."""
    items = []
    for page_num in range(fitz_doc.page_count):
        page = fitz_doc[page_num]
        for block in page.get_text("dict")["blocks"]:
            if block.get("type") != 0:
                continue
            for line in block.get("lines", []):
                spans = line.get("spans", [])
                if not spans:
                    continue
                text = "".join(s.get("text", "") for s in spans).strip()
                font_size = spans[0].get("size", 0)
                hl = _heading_level(font_size, text)
                if hl is not None:
                    items.append({
                        "text": text,
                        "level": hl,
                        "page": page_num + 1,
                        "y0": line["bbox"][1],
                    })
    # Deduplicate adjacent same-heading entries (identical text + level on the same page)
    merged = []
    for item in items:
        if merged and (
            merged[-1]["text"] == item["text"]
            and merged[-1]["level"] == item["level"]
            and merged[-1]["page"] == item["page"]
        ):
            continue
        merged.append(item)
    return merged


def _page_lines(fitz_doc) -> list[list[dict]]:
    pages: list[list[dict]] = []
    for page_num in range(fitz_doc.page_count):
        page_items = []
        page = fitz_doc[page_num]
        for block in page.get_text("dict")["blocks"]:
            if block.get("type") != 0:
                continue
            for line in block.get("lines", []):
                spans = line.get("spans", [])
                if not spans:
                    continue
                text = "".join(s.get("text", "") for s in spans).strip()
                if text:
                    page_items.append({
                        "text": text,
                        "y0": line["bbox"][1],
                    })
        page_items.sort(key=lambda item: item["y0"])
        pages.append(page_items)
    return pages


def _sections_from_fonts(fitz_doc, pdf_doc, source: str) -> list[Section]:
    """
    Hybrid section builder.

    1. PyMuPDF scans font sizes to locate headings (with position).
    2. pdfplumber extracts page-level text (better paragraph assembly).
    3. Each heading owns the pdfplumber text from its page up to the next heading's
       page, so body text is assembled at the paragraph level rather than as
       individual PDF text-line fragments.
    """
    headings = _collect_headings(fitz_doc)
    if not headings:
        pages_text = [p.extract_text() or "" for p in pdf_doc.pages]
        paragraphs = [
            re.sub(r"\s+", " ", pt).strip()
            for pt in pages_text
            if pt and pt.strip()
        ]
        return [Section(
            heading="（全文）",
            level=0,
            paragraphs=paragraphs,
            tables=[],
            page_number=1 if paragraphs else None,
            needs_llm_segmentation=not paragraphs,
        )]

    pages_lines = _page_lines(fitz_doc)

    sections: list[Section] = []
    for i, h in enumerate(headings):
        next_h = headings[i + 1] if i + 1 < len(headings) else None
        body_parts = []
        for page_no in range(h["page"], (next_h["page"] if next_h else len(pages_lines) + 1) + 1):
            if page_no < 1 or page_no > len(pages_lines):
                continue

            for line in pages_lines[page_no - 1]:
                if page_no == h["page"] and line["y0"] <= h["y0"]:
                    continue
                if next_h and page_no == next_h["page"] and line["y0"] >= next_h["y0"]:
                    continue
                if line["text"] == h["text"]:
                    continue
                body_parts.append(line["text"])

        body = " ".join(body_parts) if body_parts else ""
        body = re.sub(r"\s+", " ", body).strip()
        sections.append(Section(
            heading=h["text"],
            level=h["level"],
            paragraphs=[body] if body else [],
            tables=[],
            page_number=h["page"],
        ))
    return sections


def _merge_duplicate_headings(sections: list[Section]) -> list[Section]:
    if not sections:
        return sections
    merged = [sections[0]]
    for s in sections[1:]:
        if s.heading == merged[-1].heading and s.level == merged[-1].level:
            merged[-1].paragraphs.extend(s.paragraphs)
            merged[-1].tables.extend(s.tables)
        else:
            merged.append(s)
    return merged


def parse(filepath: str) -> ParsedDoc:
    source = Path(filepath).name
    fitz_doc = fitz.open(filepath)
    total_pages = fitz_doc.page_count
    toc = fitz_doc.get_toc()

    with pdfplumber.open(filepath) as pdf:
        if toc:
            pages_text = [(p.extract_text() or "") for p in pdf.pages]
            sections = _sections_from_toc(toc, pages_text, source)
            has_native_toc = True
        else:
            sections = _sections_from_fonts(fitz_doc, pdf, source)
            has_native_toc = False

        sections = _merge_duplicate_headings(sections)

        for sec in sections:
            if not sec.paragraphs and not sec.tables:
                sec.needs_llm_segmentation = True

        all_tables: list[Table] = []
        for page_num, page in enumerate(pdf.pages, 1):
            for t in page.find_tables():
                data = t.extract()
                if not data or len(data) < 2:
                    continue
                headers = [(c or "").strip() for c in data[0]]
                rows = [[(c or "").strip() for c in row] for row in data[1:]]
                tbl = Table(headers=headers, rows=rows, source_file=source)
                all_tables.append(tbl)
                for sec in sections:
                    sp = sec.page_number or 1
                    if abs(sp - page_num) <= 2:
                        sec.tables.append(tbl)
                        break

    fitz_doc.close()
    return ParsedDoc(
        source_file=source,
        file_type="pdf",
        total_pages=total_pages,
        sections=sections,
        tables=all_tables,
        has_native_toc=has_native_toc,
    )

"""XLSX parser: sheet-by-sheet table extraction.

Each worksheet is treated as a section. Data regions separated by blank rows
are extracted as individual Table objects. Non-tabular text content (rows with
a single column or labelled key-value pairs) is stored as paragraphs.
"""
from __future__ import annotations

from pathlib import Path

from openpyxl import load_workbook

from ingest.models import ParsedDoc, Section, Table


def _fill_merged_values(ws) -> dict[tuple[int, int], str]:
    """Broadcast merged-cell top-left values to all cells in the merge range.

    openpyxl reads merged cells as None everywhere except the top-left cell.
    For parameter sheets with merged headers this prevents downstream data gaps.
    """
    merged = {}
    for mr in ws.merged_cells.ranges:
        top = ws.cell(mr.min_row, mr.min_col).value
        val = str(top).strip() if top is not None else ""
        for row in range(mr.min_row, mr.max_row + 1):
            for col in range(mr.min_col, mr.max_col + 1):
                merged[(row, col)] = val
    return merged


def _sheet_rows(ws) -> list[list[str]]:
    """Read all rows, filling merged-cell gaps with the merge-range value."""
    fill = _fill_merged_values(ws)
    rows = []
    for row_idx, row in enumerate(ws.iter_rows(values_only=True), 1):
        vals = []
        for col_idx, v in enumerate(row, 1):
            if v is not None:
                vals.append(str(v).strip())
            else:
                vals.append(fill.get((row_idx, col_idx), ""))
        if any(c for c in vals):
            rows.append(vals)
    return rows


def _table_regions_from_rows(rows: list[list[str]]) -> list[list[list[str]]]:
    """Split rows into contiguous table regions separated by blank rows."""
    regions: list[list[list[str]]] = []
    current: list[list[str]] = []
    for row in rows:
        if all(c == "" for c in row):
            if current:
                regions.append(current)
                current = []
        else:
            current.append(row)
    if current:
        regions.append(current)
    return regions


def _region_to_paragraphs(region: list[list[str]]) -> list[str]:
    """Convert a non-tabular region to paragraph lines."""
    parts = []
    for row in region:
        line = "  ".join(c.strip() for c in row if c.strip())
        if line:
            parts.append(line)
    return parts


def _region_to_table(region: list[list[str]], source: str, sheet_name: str) -> Table:
    """Convert a 2+ column data region to a Table object (first row = headers)."""
    headers = region[0] if region else []
    data = region[1:] if len(region) > 1 else []
    return Table(headers=headers, rows=data, source_file=source, nearest_heading=sheet_name)


def parse(filepath: str) -> ParsedDoc:
    wb = load_workbook(filepath, data_only=True)
    source = Path(filepath).name

    sections: list[Section] = []
    all_tables: list[Table] = []

    for ws in wb.worksheets:
        sheet_name = ws.title
        rows = _sheet_rows(ws)
        if not rows:
            continue  # skip empty sheets
        regions = _table_regions_from_rows(rows)

        sheet_tables: list[Table] = []
        paragraphs: list[str] = []

        for region in regions:
            col_count = max(len(r) for r in region) if region else 0
            # Multi-column → table; single column → paragraph text
            if col_count >= 2 and len(region) >= 2:
                tbl = _region_to_table(region, source, sheet_name)
                all_tables.append(tbl)
                sheet_tables.append(tbl)
            else:
                paragraphs.extend(_region_to_paragraphs(region))

        sec = Section(
            heading=sheet_name,
            level=1,
            paragraphs=paragraphs,
            tables=sheet_tables,
        )
        if not paragraphs and not sheet_tables:
            sec.needs_llm_segmentation = True
        sections.append(sec)

    wb.close()
    return ParsedDoc(
        source_file=source,
        file_type="xlsx",
        total_pages=None,
        sections=sections,
        tables=all_tables,
    )

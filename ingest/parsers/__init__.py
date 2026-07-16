from ingest.parsers.docx_parser import parse as parse_docx
from ingest.parsers.pdf_parser import parse as parse_pdf
from ingest.parsers.pptx_parser import parse as parse_pptx
from ingest.parsers.xlsx_parser import parse as parse_xlsx

SUPPORTED = {
    ".docx": parse_docx,
    ".pdf": parse_pdf,
    ".pptx": parse_pptx,
    ".xlsx": parse_xlsx,
}


def parse_one(filepath: str):
    from pathlib import Path
    ext = Path(filepath).suffix.lower()
    parser = SUPPORTED.get(ext)
    if parser is None:
        raise ValueError(f"Unsupported file type: {ext} (supported: {set(SUPPORTED.keys())})")
    return parser(filepath)

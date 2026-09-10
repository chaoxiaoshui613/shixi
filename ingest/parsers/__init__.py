from importlib import import_module

SUPPORTED = {
    ".docx": "ingest.parsers.docx_parser",
    ".pdf": "ingest.parsers.pdf_parser",
    ".pptx": "ingest.parsers.pptx_parser",
    ".xlsx": "ingest.parsers.xlsx_parser",
    ".md": "ingest.parsers.md_parser",
    ".markdown": "ingest.parsers.md_parser",
    ".txt": "ingest.parsers.txt_parser",
    ".png": "ingest.parsers.mineru_adapter",
    ".jpg": "ingest.parsers.mineru_adapter",
    ".jpeg": "ingest.parsers.mineru_adapter",
}
# MinerU emits the same content_list schema for supported Office formats, and
# mineru_adapter.py normalizes that schema into this project's ParsedDoc.
# Images (PNG/JPG/JPEG) are also routed through MinerU which runs OCR on them.
MINERU_SUPPORTED = {".pdf", ".docx", ".pptx", ".xlsx", ".png", ".jpg", ".jpeg"}


def parse_one(filepath: str):
    from pathlib import Path
    ext = Path(filepath).suffix.lower()
    module_name = SUPPORTED.get(ext)
    if module_name is None:
        raise ValueError(f"Unsupported file type: {ext} (supported: {set(SUPPORTED.keys())})")

    if ext in MINERU_SUPPORTED and mineru_enabled():
        try:
            from ingest.parsers.mineru_adapter import parse_with_mineru

            parsed = parse_with_mineru(filepath)
            if parsed is not None:
                return parsed
            if mineru_required():
                raise RuntimeError("MinerU produced no usable content_list output")
        except Exception:
            if mineru_required():
                raise

    parser = import_module(module_name).parse
    return parser(filepath)


def mineru_enabled() -> bool:
    from ingest.parsers.mineru_adapter import mineru_enabled as enabled

    return enabled()


def mineru_required() -> bool:
    from ingest.parsers.mineru_adapter import mineru_required as required

    return required()

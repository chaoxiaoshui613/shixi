"""
pdf解析器
职责：
1. 用PyMuPDF读文档自带书签(TOC)作为大纲；没有书签则退化为按页分段，交给上游用LLM做语义分段
2. 用pdfplumber抽表格（确定性，不经LLM）
3. 抽正文文本，按页/按TOC区间归并成sections
"""
import fitz  # PyMuPDF
import pdfplumber


def _extract_toc(filepath: str):
    doc = fitz.open(filepath)
    toc = doc.get_toc()  # [[level, title, page_num], ...]
    doc.close()
    return toc


def _extract_tables(filepath: str, source_file: str):
    tables = []
    table_index = 0
    with pdfplumber.open(filepath) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):
            page_tables = page.extract_tables()
            for t in page_tables:
                table_index += 1
                cleaned_rows = [
                    [(cell or "").strip() for cell in row]
                    for row in t
                ]
                tables.append({
                    "table_id": f"table_{table_index}",
                    "source_file": source_file,
                    "page": page_num,
                    "rows": cleaned_rows,
                    "likely_header_row": cleaned_rows[0] if cleaned_rows else None,
                })
    return tables


def _extract_text_by_page(filepath: str):
    pages_text = []
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            pages_text.append(page.extract_text() or "")
    return pages_text


def _sections_from_toc(toc, pages_text, source_file):
    """用书签区间切分正文文本；toc格式: [level, title, start_page(1-indexed)]"""
    sections = []
    for i, (level, title, start_page) in enumerate(toc):
        end_page = toc[i + 1][2] - 1 if i + 1 < len(toc) else len(pages_text)
        start_idx = max(0, start_page - 1)
        end_idx = min(len(pages_text), end_page)
        text = "\n".join(pages_text[start_idx:end_idx]).strip()
        sections.append({"heading": title, "level": level, "text": text})
    return sections


def _sections_fallback_by_page(pages_text):
    """没有TOC书签时的退化方案：按页给一个占位heading，标记needs_llm_segmentation
    上游应该把这种情况丢给LLM做语义分段，而不是直接当正文用"""
    sections = []
    for i, text in enumerate(pages_text, start=1):
        if text.strip():
            sections.append({
                "heading": f"第{i}页（无书签，待语义分段）",
                "level": 0,
                "text": text.strip(),
                "needs_llm_segmentation": True,
            })
    return sections


def parse_pdf(filepath: str) -> dict:
    toc = _extract_toc(filepath)
    pages_text = _extract_text_by_page(filepath)
    tables = _extract_tables(filepath, filepath)

    if toc:
        sections = _sections_from_toc(toc, pages_text, filepath)
    else:
        sections = _sections_fallback_by_page(pages_text)

    return {
        "source_file": filepath,
        "sections": sections,
        "tables": tables,
        "has_native_toc": bool(toc),
    }

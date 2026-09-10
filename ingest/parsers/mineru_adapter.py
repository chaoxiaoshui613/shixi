"""Optional MinerU parser adapter.

MinerU is much better at complex layouts, scanned PDFs, reading order, and
native Office parsing.  This adapter keeps it optional: if MinerU is not
enabled or fails in auto mode, the lightweight local parsers still run.
"""
from __future__ import annotations

import hashlib
import html
import json
import mimetypes
import os
import queue
import re
import shutil
import subprocess
import threading
import time
import uuid
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable, Optional
from urllib import error as urllib_error
from urllib import request

from ingest.models import ParsedDoc, Section, Table
from ingest.models import to_json
from ingest.outline import build_outline
from ingest.quality import evaluate


DISCARDED_TYPES = {
    "header",
    "footer",
    "page_header",
    "page_footer",
    "page_number",
    "page_aside_text",
    "aside_text",
    "page_footnote",
}


def mineru_mode() -> str:
    return os.environ.get("DOC2GEO_USE_MINERU", "required").strip().lower()


def mineru_enabled() -> bool:
    return mineru_mode() in {"1", "true", "yes", "auto", "required"}


def mineru_required() -> bool:
    return mineru_mode() == "required"


_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg"}


def parse(filepath: str) -> ParsedDoc:
    """Entry point used by parsers.parse_one fallback for image files."""
    parsed = parse_with_mineru(filepath)
    if parsed is None:
        raise RuntimeError(f"MinerU produced no usable content for {filepath}")
    return parsed


def parse_with_mineru(filepath: str) -> Optional[ParsedDoc]:
    path = Path(filepath).resolve()
    output_dir = _output_dir_for(path)
    content_file = _ensure_mineru_output(path, output_dir)
    return parse_mineru_output(path, content_file)


def parse_mineru_output(source_path: Path, content_file: Path | None) -> Optional[ParsedDoc]:
    if content_file is None:
        return None

    with open(content_file, "r", encoding="utf-8") as fp:
        content = json.load(fp)
    if isinstance(content, str):
        content = json.loads(content)

    items = list(_flatten_content(content))
    if not items:
        return None

    parsed = _items_to_parsed_doc(items, source_path)
    _patch_empty_sections_from_markdown(parsed, content_file)
    return parsed


def write_project_outputs(parsed: ParsedDoc, output_dir: Path) -> None:
    chunks_dir = output_dir / "chunks"
    chunks_dir.mkdir(parents=True, exist_ok=True)

    (output_dir / "document_outline.json").write_text(
        to_json(build_outline([parsed]), indent=2),
        encoding="utf-8",
    )

    tables = [
        {
            "source_file": parsed.source_file,
            "headers": tbl.headers,
            "rows": tbl.rows,
            "nearest_heading": tbl.nearest_heading,
        }
        for tbl in parsed.tables
    ]
    (chunks_dir / "parameters.json").write_text(
        to_json(tables, indent=2),
        encoding="utf-8",
    )

    sections = [
        {
            "source_file": parsed.source_file,
            "heading": sec.heading,
            "level": sec.level,
            "paragraphs": sec.paragraphs,
            "page_number": sec.page_number,
            "needs_llm_segmentation": sec.needs_llm_segmentation,
            "tables": [{"headers": t.headers, "rows": t.rows} for t in sec.tables],
        }
        for sec in parsed.sections
    ]
    (chunks_dir / "text_sections.json").write_text(
        to_json(sections, indent=2),
        encoding="utf-8",
    )

    summary = {
        "source_file": parsed.source_file,
        "parser_backend": parsed.parser_backend,
        "files_processed": 1,
        "files_failed": 0,
        "total_sections": len(sections),
        "total_tables": len(tables),
        "quality": evaluate(parsed),
        "output_files": [
            str(output_dir / "document_outline.json"),
            str(chunks_dir / "parameters.json"),
            str(chunks_dir / "text_sections.json"),
        ],
    }
    (output_dir / "ingest_summary.json").write_text(
        to_json(summary, indent=2),
        encoding="utf-8",
    )


def _output_dir_for(path: Path) -> Path:
    configured = os.environ.get("DOC2GEO_MINERU_OUTPUT_DIR")
    if configured:
        root = Path(configured).resolve()
    elif path.parent.name == "raw_docs":
        root = path.parent.parent / "knowledge" / "mineru"
    else:
        root = path.parent / ".mineru"

    # MinerU's output filenames are not always a byte-for-byte match for a
    # source filename. Keep each source document in its own cache directory so
    # fallback discovery can never return another document's content list.
    source_hash = hashlib.sha1(str(path).encode("utf-8")).hexdigest()[:12]
    return root / f"{path.stem}-{source_hash}"


def _patch_empty_sections_from_markdown(parsed: ParsedDoc, content_file: Path) -> None:
    """用 MinerU 生成的 Markdown 补全空 section。

    不能仅靠 heading 文本匹配（因为"产品参数"等子标题在文档中反复出现），
    需要按出现顺序匹配：第 N 个同名 heading 对应第 N 个空 section。
    """
    md_files = sorted(content_file.parent.glob("*.md"))
    if not md_files:
        return
    md_sections = _parse_markdown_sections(md_files[0])
    if not md_sections:
        return

    empty_by_heading: dict[str, list] = defaultdict(list)
    for sec in parsed.sections:
        if not sec.paragraphs and not sec.tables:
            empty_by_heading[sec.heading.strip()].append(sec)

    for heading, empty_secs in empty_by_heading.items():
        md_list = md_sections.get(heading, [])
        if not md_list:
            continue
        if len(empty_secs) != len(md_list):
            continue
        for idx, sec in enumerate(empty_secs):
            paragraphs = md_list[idx]
            _apply_md_paragraphs_to_section(sec, paragraphs, parsed.source_file)
            sec.needs_llm_segmentation = False


def _apply_md_paragraphs_to_section(sec, paragraphs: list[str], source: str) -> None:
    """将 markdown 段落应用到 section，提取 HTML 表格转为 Table 对象。"""
    from ingest.models import Table
    in_table = False
    table_html_parts: list[str] = []
    for para in paragraphs:
        if "<table" in para:
            in_table = True
            table_html_parts = [para]
            continue
        if "</table>" in para:
            table_html_parts.append(para)
            full_html = "\n".join(table_html_parts)
            tbl = _parse_html_table(full_html, source, sec.heading)
            if tbl:
                sec.tables.append(tbl)
                summary_parts = []
                for row in tbl.rows[:3]:
                    if len(row) >= 2:
                        summary_parts.append(f"{row[0]} {row[1]}")
                sec.paragraphs.append("表格：" + "，".join(summary_parts))
            in_table = False
            table_html_parts = []
            continue
        if in_table:
            table_html_parts.append(para)
            continue
        sec.paragraphs.append(para)


def _parse_html_table(html: str, source: str, near_heading: str):
    """从 HTML <table> 字符串解析出 Table 对象。"""
    from ingest.models import Table
    try:
        import html as html_mod
        rows = []
        tr_pattern = re.compile(r"<tr[^>]*>(.*?)</tr>", re.DOTALL)
        td_pattern = re.compile(r"<t[hd][^>]*>(.*?)</t[hd]>", re.DOTALL)
        for tr_match in tr_pattern.finditer(html):
            cells = []
            for td_match in td_pattern.finditer(tr_match.group(1)):
                cell_text = re.sub(r"<[^>]+>", "", td_match.group(1)).strip()
                cell_text = html_mod.unescape(cell_text)
                cells.append(cell_text)
            if cells:
                rows.append(cells)
        if not rows:
            return None
        headers = rows[0]
        data_rows = rows[1:]
        return Table(
            headers=headers,
            rows=data_rows,
            source_file=source,
            nearest_heading=near_heading,
        )
    except Exception:
        return None


def _parse_markdown_sections(path: Path) -> dict[str, list[list[str]]]:
    """解析 markdown 文件，返回 {heading: [[para1, para2], [para1, para2], ...]}。

    同名 heading 会按出现顺序保存为多个列表（因为"产品参数"等子标题会反复出现）。
    """
    sections: dict[str, list[list[str]]] = defaultdict(list)
    current_heading = ""
    current_paragraphs: list[str] = []

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        m = re.match(r"^#{1,6}\s+(.+)$", line)
        if m:
            if current_heading and current_paragraphs:
                sections[current_heading].append(current_paragraphs)
            current_heading = m.group(1).strip()
            current_paragraphs = []
            continue
        if not current_heading:
            continue
        text = _markdown_line_to_text(line)
        if text:
            current_paragraphs.append(text)

    if current_heading and current_paragraphs:
        sections[current_heading].append(current_paragraphs)

    return sections


def _markdown_line_to_text(line: str) -> str:
    line = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", line).strip()
    line = re.sub(r"\s{2,}$", "", line)
    return _compact_text(line)


def _ensure_mineru_output(path: Path, output_dir: Path) -> Optional[Path]:
    rebuild = os.environ.get("DOC2GEO_MINERU_REBUILD", "").strip().lower() in {
        "1",
        "true",
        "yes",
    }
    if not rebuild:
        existing = _find_content_file(output_dir, path.stem)
        if existing:
            return existing

    api_url = os.environ.get("DOC2GEO_MINERU_API_URL", "").strip()
    if api_url:
        return _ensure_mineru_api_output(path, output_dir, api_url)

    exe = os.environ.get("DOC2GEO_MINERU_COMMAND", "mineru")
    if shutil.which(exe) is None and not Path(exe).exists():
        return None

    output_dir.mkdir(parents=True, exist_ok=True)
    cmd = [exe, "-p", str(path), "-o", str(output_dir)]

    # Use the deterministic OCR/layout pipeline by default.  Do not opt into
    # MinerU's VLM or hybrid image-analysis backends for this text-first flow.
    backend = os.environ.get("DOC2GEO_MINERU_BACKEND", "pipeline").strip()
    cmd.extend(["-b", backend])
    # Image files must use OCR mode; text mode cannot extract text from images.
    if path.suffix.lower() in _IMAGE_EXTENSIONS:
        parse_method = os.environ.get("DOC2GEO_MINERU_METHOD", "ocr").strip()
    else:
        parse_method = os.environ.get("DOC2GEO_MINERU_METHOD", "txt").strip()
    table_enabled = os.environ.get("DOC2GEO_MINERU_TABLE", "true").strip().lower()
    formula_enabled = os.environ.get("DOC2GEO_MINERU_FORMULA", "false").strip().lower()
    cmd.extend([
        "-m", parse_method,
        "--formula", "true" if formula_enabled in {"1", "true", "yes"} else "false",
        "--table", "true" if table_enabled not in {"0", "false", "no"} else "false",
    ])

    timeout_s = int(os.environ.get("DOC2GEO_MINERU_TIMEOUT", "1800"))
    env = os.environ.copy()
    device_mode = os.environ.get("DOC2GEO_MINERU_DEVICE_MODE") or os.environ.get("MINERU_DEVICE_MODE")
    if device_mode:
        env["MINERU_DEVICE_MODE"] = device_mode
    else:
        env.setdefault("MINERU_DEVICE_MODE", "cpu")
    env.setdefault("MINERU_API_MAX_CONCURRENT_REQUESTS", "1")
    env.setdefault("MINERU_PROCESSING_WINDOW_SIZE", "1")
    env.setdefault("MINERU_FORMULA_ENABLE", "true" if formula_enabled in {"1", "true", "yes"} else "false")
    env.setdefault("MINERU_TABLE_ENABLE", "true" if table_enabled not in {"0", "false", "no"} else "false")
    process = subprocess.Popen(
        cmd,
        cwd=str(path.parent),
        env=env,
        text=True,
        encoding="utf-8",
        errors="replace",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    output_lines = []
    stop_status = threading.Event()
    started_at = time.monotonic()
    output_queue: queue.Queue[str | None] = queue.Queue()

    def print_status() -> None:
        while not stop_status.wait(15):
            elapsed_s = int(time.monotonic() - started_at)
            files_written = sum(1 for _ in output_dir.rglob("*") if _.is_file())
            print(
                f"    [MinerU] 仍在处理中，已运行 {elapsed_s}s，"
                f"当前输出文件 {files_written} 个",
                flush=True,
            )

    status_thread = threading.Thread(target=print_status, daemon=True)
    status_thread.start()

    def read_output() -> None:
        assert process.stdout is not None
        try:
            for line in process.stdout:
                output_queue.put(line)
        finally:
            output_queue.put(None)

    output_thread = threading.Thread(target=read_output, daemon=True)
    output_thread.start()
    try:
        while True:
            remaining_s = timeout_s - (time.monotonic() - started_at)
            if remaining_s <= 0:
                process.kill()
                raise RuntimeError(f"MinerU timed out after {timeout_s}s for {path.name}")

            try:
                line = output_queue.get(timeout=min(1, remaining_s))
            except queue.Empty:
                if process.poll() is not None:
                    break
                continue

            if line is None:
                break
            print(f"    [MinerU] {line}", end="", flush=True)
            output_lines.append(line)
        return_code = process.wait()
    finally:
        stop_status.set()
        status_thread.join(timeout=1)
        output_thread.join(timeout=1)

    if return_code != 0:
        output = "".join(output_lines)
        raise RuntimeError(f"MinerU failed for {path.name}: {output[-2000:]}")

    return _find_content_file(output_dir, path.stem)


def _find_content_file(output_dir: Path, stem: str) -> Optional[Path]:
    if not output_dir.exists():
        return None

    preferred = [
        f"{stem}_content_list_v2.json",
        f"{stem}_content_list.json",
    ]
    for name in preferred:
        matches = sorted(output_dir.rglob(name))
        if matches:
            return matches[0]

    matches = sorted(output_dir.rglob("*_content_list_v2.json"))
    if matches:
        return matches[0]
    matches = sorted(output_dir.rglob("*_content_list.json"))
    if matches:
        return matches[0]
    return None


def _ensure_mineru_api_output(path: Path, output_dir: Path, api_url: str) -> Optional[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    endpoint = api_url.rstrip("/")
    if not endpoint.endswith("/file_parse"):
        endpoint = f"{endpoint}/file_parse"

    parse_method = os.environ.get("DOC2GEO_MINERU_METHOD", "txt").strip()
    if path.suffix.lower() in _IMAGE_EXTENSIONS:
        parse_method = os.environ.get("DOC2GEO_MINERU_METHOD", "ocr").strip()
    table_enabled = os.environ.get("DOC2GEO_MINERU_TABLE", "true").strip().lower()
    formula_enabled = os.environ.get("DOC2GEO_MINERU_FORMULA", "false").strip().lower()
    timeout_s = int(os.environ.get("DOC2GEO_MINERU_TIMEOUT", "1800"))
    max_retries = int(os.environ.get("DOC2GEO_MINERU_RETRIES", "3"))
    retry_delay = int(os.environ.get("DOC2GEO_MINERU_RETRY_DELAY", "45"))

    fields = {
        "backend": os.environ.get("DOC2GEO_MINERU_BACKEND", "pipeline").strip(),
        "lang_list": os.environ.get("DOC2GEO_MINERU_LANG", "ch").strip(),
        "parse_method": parse_method,
        "formula_enable": "true" if formula_enabled in {"1", "true", "yes"} else "false",
        "table_enable": "true" if table_enabled not in {"0", "false", "no"} else "false",
        "return_md": "true",
        "return_content_list": "true",
    }

    last_err = None
    for attempt in range(max_retries):
        data, content_type = _multipart_form_data(fields, "files", path)
        attempt_label = f" (attempt {attempt + 1}/{max_retries})" if attempt > 0 else ""
        print(f"    [MinerU API] POST {endpoint} ({path.name}){attempt_label}", flush=True)
        req = request.Request(
            endpoint,
            data=data,
            headers={"Content-Type": content_type},
            method="POST",
        )
        try:
            with request.urlopen(req, timeout=timeout_s) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
        except urllib_error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            if exc.code in (400, 422):
                raise RuntimeError(f"MinerU API bad request HTTP {exc.code}: {body[:2000]}") from exc
            if exc.code == 409 or exc.code >= 500:
                last_err = f"HTTP {exc.code}: {body[:200]}"
                print(f"    [MinerU API] {last_err} — retrying in {retry_delay}s", flush=True)
                if attempt < max_retries - 1:
                    time.sleep(retry_delay)
                continue
            raise RuntimeError(f"MinerU API failed HTTP {exc.code}: {body[:2000]}") from exc
        except urllib_error.URLError as exc:
            last_err = str(exc.reason)
            print(f"    [MinerU API] connection error: {last_err} — retrying in {retry_delay}s", flush=True)
            if attempt < max_retries - 1:
                time.sleep(retry_delay)
            continue

        status = str(payload.get("status", "")).lower()
        if status and status not in {"completed", "success", "succeeded"}:
            raise RuntimeError(f"MinerU API task status={status}: {payload.get('error') or payload}")

        result = _mineru_api_result(payload, path)
        content_list = result.get("content_list")
        if isinstance(content_list, str):
            content_list = json.loads(content_list)
        if not content_list:
            raise RuntimeError("MinerU API response has no content_list; make sure return_content_list=true is supported")

        content_file = output_dir / f"{path.stem}_content_list.json"
        content_file.write_text(json.dumps(content_list, ensure_ascii=False, indent=2), encoding="utf-8")

        md_content = result.get("md_content")
        if md_content:
            (output_dir / f"{path.stem}.md").write_text(str(md_content), encoding="utf-8")
        return content_file

    raise RuntimeError(f"MinerU API failed after {max_retries} retries: {last_err}")


def _mineru_api_result(payload: dict[str, Any], path: Path) -> dict[str, Any]:
    results = payload.get("results") or payload.get("result") or {}
    if isinstance(results, dict):
        for key in (path.stem, path.name, path.stem.replace(" ", "_")):
            value = results.get(key)
            if isinstance(value, dict):
                return value
        for value in results.values():
            if isinstance(value, dict):
                return value
    if isinstance(results, list) and results and isinstance(results[0], dict):
        return results[0]
    if "content_list" in payload or "md_content" in payload:
        return payload
    return {}


def _multipart_form_data(fields: dict[str, str], file_field: str, path: Path) -> tuple[bytes, str]:
    boundary = f"----doc2geo-mineru-{uuid.uuid4().hex}"
    body = bytearray()

    def add_line(line: str = "") -> None:
        body.extend(line.encode("utf-8"))
        body.extend(b"\r\n")

    for name, value in fields.items():
        add_line(f"--{boundary}")
        add_line(f'Content-Disposition: form-data; name="{name}"')
        add_line()
        add_line(str(value))

    mime_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    add_line(f"--{boundary}")
    add_line(f'Content-Disposition: form-data; name="{file_field}"; filename="{path.name}"')
    add_line(f"Content-Type: {mime_type}")
    add_line()
    body.extend(path.read_bytes())
    body.extend(b"\r\n")
    add_line(f"--{boundary}--")
    return bytes(body), f"multipart/form-data; boundary={boundary}"


def _flatten_content(data: Any, page_idx: Optional[int] = None) -> Iterable[dict]:
    if isinstance(data, dict):
        if "type" in data:
            item = dict(data)
            if page_idx is not None and "page_idx" not in item:
                item["page_idx"] = page_idx
            yield item
            return

        for key in ("pages", "pdf_info"):
            if key in data:
                yield from _flatten_content(data[key], page_idx)
                return

        for value in data.values():
            yield from _flatten_content(value, page_idx)
        return

    if isinstance(data, list):
        for idx, value in enumerate(data):
            child_page_idx = page_idx
            if isinstance(value, list):
                child_page_idx = idx
            elif isinstance(value, dict) and "page_idx" in value:
                child_page_idx = value.get("page_idx")
            yield from _flatten_content(value, child_page_idx)


def _items_to_parsed_doc(items: list[dict], path: Path) -> ParsedDoc:
    source = path.name
    file_type = path.suffix.lower().lstrip(".")
    sections: list[Section] = []
    all_tables: list[Table] = []
    current: Optional[Section] = None
    pending_heading_prefix = ""

    def ensure_current(item: dict) -> Section:
        nonlocal current
        if current is None:
            current = Section(
                heading="（文档开头）",
                level=0,
                paragraphs=[],
                tables=[],
                page_number=_page_number(item),
            )
        return current

    for item in items:
        item_type = _item_type(item)
        if item_type in DISCARDED_TYPES:
            continue

        title = _title_text(item)
        if title:
            if _is_numeric_heading(title):
                pending_heading_prefix = title
                continue
            if pending_heading_prefix:
                title = f"{pending_heading_prefix} {title}"
                pending_heading_prefix = ""
            if current is not None:
                sections.append(current)
            current = Section(
                heading=title,
                level=_title_level(item),
                paragraphs=[],
                tables=[],
                page_number=_page_number(item),
            )
            continue

        if item_type == "index":
            text = _index_text(item)
            if text:
                ensure_current(item).paragraphs.extend(text)
            continue

        if item_type == "table":
            table_text = _table_text(item)
            if not table_text:
                continue
            sec = ensure_current(item)
            tbl = _text_to_table(table_text, source, sec.heading)
            all_tables.append(tbl)
            sec.tables.append(tbl)
            sec.paragraphs.append(f"表格：{_compact_text(table_text)}")
            continue

        text = _body_text(item)
        if text:
            ensure_current(item).paragraphs.append(text)

    if current is not None:
        sections.append(current)

    for sec in sections:
        if not sec.paragraphs and not sec.tables:
            sec.needs_llm_segmentation = True

    total_pages = _total_pages(items)
    return ParsedDoc(
        source_file=source,
        file_type=file_type,
        total_pages=total_pages,
        sections=sections,
        tables=all_tables,
        has_native_toc=False,
        parser_backend="mineru",
    )


def _item_type(item: dict) -> str:
    return str(item.get("type") or item.get("sub_type") or "").strip()


def _page_number(item: dict) -> int:
    page_idx = item.get("page_idx")
    if page_idx is None:
        return 0
    try:
        return int(page_idx) + 1
    except (TypeError, ValueError):
        return 0


def _total_pages(items: list[dict]) -> Optional[int]:
    pages = [_page_number(item) for item in items if _page_number(item) > 0]
    return max(pages) if pages else None


def _title_level(item: dict) -> int:
    content = item.get("content")
    raw = item.get("text_level")
    if isinstance(content, dict):
        raw = content.get("level", raw)
    try:
        level = int(raw or 1)
    except (TypeError, ValueError):
        level = 1
    return max(1, min(level, 3))


def _title_text(item: dict) -> str:
    item_type = _item_type(item)
    content = item.get("content")

    if item_type == "title":
        return _compact_text(_content_text(content) or item.get("text", ""))

    text_level = item.get("text_level")
    if item_type == "text" and text_level:
        return _compact_text(item.get("text", ""))

    if isinstance(content, dict) and "title_content" in content:
        return _compact_text(_content_text(content.get("title_content")))

    return ""


def _is_numeric_heading(text: str) -> bool:
    return bool(re.fullmatch(r"\d{1,2}", text.strip()))


def _index_text(item: dict) -> list[str]:
    content = item.get("content")
    lines: list[str] = []

    def collect(value: Any) -> None:
        if value is None:
            return
        if isinstance(value, str):
            text = _compact_text(value)
            if text:
                lines.append(text)
            return
        if isinstance(value, list):
            for child in value:
                collect(child)
            return
        if isinstance(value, dict):
            for key in (
                "index_content",
                "table_of_contents",
                "toc",
                "content",
                "text",
                "title",
                "title_content",
                "paragraph_content",
                "children",
            ):
                if key in value:
                    collect(value[key])

    collect(content)
    if lines:
        return lines
    text = _compact_text(item.get("text", ""))
    return [text] if text else []


def _body_text(item: dict) -> str:
    item_type = _item_type(item)
    content = item.get("content")

    if item_type in {"text", "paragraph", "index"}:
        return _compact_text(
            item.get("text")
            or _content_text(content)
            or item.get("content", "")
        )
    if item_type == "list":
        if isinstance(content, dict):
            values = content.get("list_items") or item.get("list_items") or []
        else:
            values = item.get("list_items") or content or []
        if isinstance(values, list):
            return "\n".join(f"• {_compact_text(_content_text(v))}" for v in values if _content_text(v))
        return _compact_text(values)
    if item_type in {"equation", "equation_interline", "interline_equation"}:
        return _compact_text(item.get("text") or _content_text(content) or item.get("latex", ""))
    if item_type in {"code", "algorithm"}:
        return _compact_text(item.get("code_body") or _content_text(content))
    if item_type == "chart":
        return _media_text(item, "图表")
    if item_type in {"image", "image_body", "image_caption"}:
        return _media_text(item, "图片")
    return ""


def _media_text(item: dict, label: str) -> str:
    content = item.get("content")
    parts = []

    if isinstance(content, dict):
        body = _content_text(content.get("content"))
        if body:
            parts.append(body)

        for key, prefix in (
            ("image_caption", ""),
            ("image_footnote", ""),
            ("chart_caption", ""),
            ("chart_footnote", ""),
        ):
            text = _content_text(content.get(key))
            if text:
                parts.append(text)

    else:
        text = _content_text(content)
        if text:
            parts.append(text)

    text = _compact_text("\n".join(parts))
    return text


def _table_text(item: dict) -> str:
    content = item.get("content")
    if isinstance(content, dict):
        for key in ("table_body", "table_content", "html", "content"):
            text = _content_text(content.get(key))
            if text:
                return text
    for key in ("table_body", "table_content", "html", "content", "text"):
        text = _content_text(item.get(key))
        if text:
            return text
    return ""


def _content_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, list):
        return "".join(_content_text(v) for v in value)
    if isinstance(value, dict):
        for key in (
            "content",
            "text",
            "title_content",
            "paragraph_content",
            "math_content",
            "code_content",
            "table_content",
            "table_body",
            "image_caption",
            "image_footnote",
            "chart_caption",
            "chart_footnote",
        ):
            if key in value:
                text = _content_text(value[key])
                if text:
                    return text
        if "children" in value:
            return _content_text(value["children"])
    return ""


def _compact_text(text: Any) -> str:
    raw = _content_text(text)
    raw = html.unescape(raw)
    raw = re.sub(r"<br\s*/?>", "\n", raw, flags=re.I)
    raw = re.sub(r"<[^>]+>", " ", raw)
    raw = re.sub(r"[ \t]+", " ", raw)
    raw = re.sub(r"\n\s+", "\n", raw)
    return raw.strip()


def _text_to_table(text: str, source: str, near_heading: str) -> Table:
    html_rows = _parse_html_table(text)
    if html_rows:
        headers = html_rows[0]
        rows = html_rows[1:] if len(html_rows) > 1 else []
        return Table(headers=headers, rows=rows, source_file=source, nearest_heading=near_heading)

    md_rows = _parse_markdown_table(text)
    if md_rows:
        headers = md_rows[0]
        rows = md_rows[1:] if len(md_rows) > 1 else []
        return Table(headers=headers, rows=rows, source_file=source, nearest_heading=near_heading)

    return Table(headers=["content"], rows=[[_compact_text(text)]], source_file=source, nearest_heading=near_heading)


def _parse_html_table(text: str) -> list[list[str]]:
    rows = []
    for row_html in re.findall(r"<tr\b[^>]*>(.*?)</tr>", text, flags=re.I | re.S):
        cells = re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", row_html, flags=re.I | re.S)
        row = [_compact_text(cell) for cell in cells]
        if any(row):
            rows.append(row)
    return rows


def _parse_markdown_table(text: str) -> list[list[str]]:
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|") or not line.endswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if cells and all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) for c in cells):
            continue
        if any(cells):
            rows.append(cells)
    return rows


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Run/convert MinerU output into doc2geo ingest JSON")
    parser.add_argument("--source-file", required=True, help="原始 PDF 路径")
    parser.add_argument("--output-dir", required=True, help="输出项目标准 JSON 的目录")
    parser.add_argument(
        "--mineru-output-dir",
        help="已有 MinerU 输出目录；提供后只转换，不重新运行 MinerU",
    )
    parser.add_argument(
        "--run-mineru",
        action="store_true",
        help="运行 MinerU 后再转换；未提供 --mineru-output-dir 时默认开启",
    )
    args = parser.parse_args()

    source_path = Path(args.source_file).resolve()
    output_dir = Path(args.output_dir).resolve()

    if args.mineru_output_dir and not args.run_mineru:
        mineru_dir = Path(args.mineru_output_dir).resolve()
        content_file = _find_content_file(mineru_dir, source_path.stem)
        parsed = parse_mineru_output(source_path, content_file)
    else:
        parsed = parse_with_mineru(str(source_path))

    if parsed is None:
        raise ValueError("MinerU did not produce usable content")

    write_project_outputs(parsed, output_dir)
    print(f"source: {source_path}")
    print(f"backend: {parsed.parser_backend}")
    print(f"sections: {len(parsed.sections)}")
    print(f"tables: {len(parsed.tables)}")
    print(f"output: {output_dir}")


if __name__ == "__main__":
    main()

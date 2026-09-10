"""Term extraction orchestration — pure data processing, no LLM calls.

This module:
1. Reads parsed sections from text_sections.json
2. Groups and prepares context for LLM processing
3. Post-processes: parses raw LLM output → dedup → merge → save

The actual LLM extraction is performed by Claude Code CLI (Layer 2).
"""
from __future__ import annotations

import json
import re
import unicodedata
from datetime import date
from pathlib import Path
from typing import Optional

from ingest.term_extraction.models import Glossary, Term


def load_chunks(chunks_path: str) -> dict[str, list[dict]]:
    """Load text_sections.json and group by source_file."""
    path = Path(chunks_path)
    if not path.exists():
        raise FileNotFoundError(f"Chunks file not found: {chunks_path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    docs: dict[str, list[dict]] = {}
    for sec in data:
        src = sec.get("source_file", "unknown")
        docs.setdefault(src, []).append(sec)
    return docs


def section_to_text(sec: dict) -> str:
    """Render a section as plain text for LLM consumption."""
    lines = []
    heading = sec.get("heading", "") or ""
    level = sec.get("level", 1)
    lines.append(f"[H{level}] {heading}")
    for p in sec.get("paragraphs", []):
        if p.strip():
            lines.append(p)
    for t in sec.get("tables", []):
        if isinstance(t, dict):
            rows = t.get("rows", [])
        else:
            rows = getattr(t, "rows", [])
        if rows:
            lines.append(f"[表格: {len(rows)} 行]")
    return "\n".join(lines)


def build_doc_context(source_file: str, sections: list[dict], max_chars: int = 12000) -> str:
    """Build a document-level context string for LLM term extraction."""
    parts = [f"文档: {source_file}\n"]
    char_count = 0
    for sec in sections:
        text = section_to_text(sec)
        if char_count + len(text) > max_chars:
            parts.append("\n...（因长度限制截断，后续内容见下一批）")
            break
        parts.append(text)
        char_count += len(text)
    return "\n".join(parts)


CATEGORY_MAP = {
    "产品服务": "concept",
    "产品": "product",
    "服务": "concept",
    "概念": "concept",
    "acronym": "acronym",
    "concept": "concept",
    "product": "product",
    "jargon": "jargon",
    "contact": "contact",
}


def _normalize_category(cat: str) -> str:
    return CATEGORY_MAP.get(cat.lower(), "jargon" if cat.isascii() else "concept")


def _normalize_term_text(text: str) -> str:
    """Normalize a term string for stable deduplication and aliasing."""
    s = unicodedata.normalize("NFKC", str(text or "")).strip()
    if not s:
        return ""
    s = s.replace("×", "x").replace("*", "x").replace("／", "/").replace("｜", "/")
    s = re.sub(r"\s+", "", s)
    s = re.sub(r"[“”\"'`]", "", s)
    s = re.sub(r"[()（）【】\[\]{}<>＜＞]", "", s)
    s = re.sub(r"(?<=\d)[xX/](?=\d)", "x", s)
    s = re.sub(r"(?:等|等等|等类|相关|相关的)$", "", s)
    s = re.sub(r"(?:相关服务|相关能力|相关产品|相关方案|相关内容|相关场景|相关业务)$", "", s)
    s = re.sub(r"[/,，;；|]+$", "", s)
    s = re.sub(r"[。．.]+$", "", s)
    return s.strip()


def _normalize_term_key(text: str) -> str:
    return _normalize_term_text(text).lower()


def _display_term_text(text: str) -> str:
    s = _normalize_term_text(text)
    if not s:
        return ""
    if s.isascii() and re.fullmatch(r"[A-Za-z][A-Za-z0-9._+\-/]*", s) and len(re.sub(r"[^A-Za-z]", "", s)) <= 6 and s == s.lower():
        return s.upper()
    return s


_GENERIC_TERM_RE = re.compile(
    r"^(?:优化|提升|提高|降低|减少|支持|提供|保障|满足|实现|覆盖|服务|应用|适用|部署|高效|低成本)$"
)

_ACTION_CLAUSE_RE = re.compile(
    r"^(?:覆盖|提升|提高|降低|减少|达到|超过|提供|支持|实现|满足|优化|保障|"
    r"服务|应用|适用|部署|触达|转接|发送)"
)

_METRIC_LABEL_RE = re.compile(
    r"(?:率|可用性|稳定性|时延|延迟|时长|规模|数量|范围|覆盖范围|成本|效率)$"
)

_NUMERIC_VALUE_RE = re.compile(
    r"(?:\d+(?:\.\d+)?\s*[+＋-]?\s*(?:%|％|万|亿|元|美元|欧元|"
    r"人|家|个|户|名|件|项|台|套|部|条|次|年|月|日|天|小时|分钟|秒|毫秒|"
    r"国家|地区|客户|用户|企业|机构|员工|资源|数量|范围|规模)"
    r"|\d+(?:\.\d+)?\s*(?:以上|以下|以内|左右|至|到)"
    r"|\d+\s*[xX×]\s*\d+(?:\s*[xX×]\s*\d+)*)"
)

_ALPHANUMERIC_NAME_RE = re.compile(
    r"^(?=.*[A-Za-z])[A-Za-z0-9._+/\-]{2,40}$",
    re.IGNORECASE,
)

_GENERIC_ENTITY_SUFFIX_RE = re.compile(
    r"(?:平台|系统|产品|服务|模块|组件|协议|标准|认证|证书|模型|算法|方法|"
    r"框架|数据库|工具|药物|疾病|材料|设备|机构|公司|项目|计划|指标|率|"
    r"可用性|稳定性|时延|延迟|时长|数量|规模|范围|成本|效率|版本|系列)$",
    re.IGNORECASE,
)


_CONTACT_VALUE_PATTERN = (
    r"(?:[A-Z0-9._%+\-]+@[A-Z0-9.\-]+\.[A-Z]{2,}"
    r"|(?:https?://|www\.)[^\s,;]+"
    r"|\+?\d(?:[\s().\-]*\d){5,})"
)
_CONTACT_ENDPOINT_RE = re.compile(
    rf"^[^:\n]{{1,48}}[\uFF1A:]\s*{_CONTACT_VALUE_PATTERN}$",
    re.IGNORECASE,
)
_CONTACT_LABEL_RE = re.compile(
    r"(?:热线|电话|手机|邮箱|邮件|客服|咨询|联络|联系|官网|网址|"
    r"地址|住址|办公地址|公司地址|注册地址|备案|"
    r"hotline|phone|mobile|email|e-mail|website|web|"
    r"address|registration|filing)",
    re.IGNORECASE,
)
_CONTACT_SECTION_RE = re.compile(
    r"(?:联系我们|联系方式|联络我们|contact|about\s*us|about\s*company)",
    re.IGNORECASE,
)

_IDENTIFIER_CONTEXT_RE = re.compile(
    r"(?:\u4e13\u5229(?:\u53f7|\u7f16\u53f7|\u7533\u8bf7\u53f7|\u516c\u544a\u53f7)|"
    r"\u8bc1\u4e66(?:\u53f7|\u7f16\u53f7)|"
    r"\u62a5\u544a(?:\u53f7|\u7f16\u53f7)|"
    r"\u767b\u8bb0\u53f7|\u6ce8\u518c\u53f7|\u8bb8\u53ef\u8bc1\u53f7|\u6587\u4ef6\u7f16\u53f7|"
    r"patent\s*(?:no|number)|certificate\s*(?:no|number)|"
    r"report\s*(?:no|number)|serial\s*(?:no|number)|"
    r"registration\s*(?:no|number)|license\s*(?:no|number))",
    re.IGNORECASE,
)
_PATENT_IDENTIFIER_RE = re.compile(
    r"^(?:ZL|CN|US|EP|WO|PCT)\s*\d{4,}(?:[\s._-]*[A-Z0-9]+){1,}$",
    re.IGNORECASE,
)
_DOCUMENT_IDENTIFIER_RE = re.compile(
    r"^(?=.*\d)[A-Z][A-Z0-9._/-]{5,}$",
    re.IGNORECASE,
)
_RECORD_WRAPPER_RE = re.compile(
    r"^(?P<base>.+?)(?:"
    r"\u8bc1\u4e66|\u8bc1\u660e|\u62a5\u544a|\u68c0\u6d4b\u62a5\u544a|"
    r"\u6d4b\u8bd5\u62a5\u544a|\u8bc4\u4f30\u62a5\u544a|"
    r"certificate|attestation|report|testreport|assessmentreport"
    r")$",
    re.IGNORECASE,
)

_HONOR_TERM_RE = re.compile(r"(?:奖|奖项|荣誉|奖章)$")

_DOCUMENT_LABEL_TERM_RE = re.compile(
    r"(?:指南|白皮书|报告|新闻|资讯|动态|活动|展会|案例|手册|清单|合集|资料|下载|目录|简介|介绍|报道)$"
)

_PROMO_LABEL_TERM_RE = re.compile(
    r"(?:开箱即用|即插即用|一站式|零代码|免配置|免安装|品牌影响力|权威媒体报道)$"
)

_TECH_SLASH_NAME_RE = re.compile(
    r"^(?:[A-Za-z]{2,}/[A-Za-z]{2,}(?:\s*\d+(?:\.\d+)?)?|[A-Za-z]{2,}/\d+(?:\.\d+)?)$",
    re.IGNORECASE,
)

_NUMERIC_EVIDENCE_NOUN_RE = re.compile(
    r"(?:家|人|名|个|户|台|套|条|次|年|月|日|天|小时|分钟|秒|"
    r"用户|客户|企业|员工|团队|人员|资源|运营商|国家|地区|市场|分支机构|"
    r"通道|节点|线路|专线|订单|账号|设备|终端|门店|城市|站点|服务|覆盖|"
    r"回填率|到达率|可用性|成功率|真实性|投诉率|处理量|交易额|规模|范围|数量|成本|效率)"
)


def _has_cjk(text: str) -> bool:
    return bool(re.search(r"[\u4e00-\u9fff]", text or ""))


def _has_forbidden_list_separator(text: str) -> bool:
    raw = unicodedata.normalize("NFKC", str(text or "")).strip()
    if _TECH_SLASH_NAME_RE.fullmatch(raw):
        return False
    if re.search(r"[??,?;|]", raw):
        return True
    if "/" not in raw:
        return False
    safe = re.sub(
        r"\b(?:ISO/IEC|TCP/IP|HTTP/\d(?:\.\d+)?|SIP/2\.0)\b",
        "",
        raw,
        flags=re.IGNORECASE,
    )
    return "/" in safe


def _is_allowed_numeric_name(text: str) -> bool:
    raw = unicodedata.normalize("NFKC", str(text or "")).strip()
    normalized = _normalize_term_text(raw)
    if not re.search(r"\d", normalized):
        return True
    if _NUMERIC_VALUE_RE.search(raw):
        return False
    if re.fullmatch(r"[\d.]+", normalized):
        return False
    if _ALPHANUMERIC_NAME_RE.fullmatch(normalized):
        return True
    if re.search(r"[A-Za-z]", normalized):
        return True
    return bool(re.search(r"(?:第?\d+[一二三四五六七八九十百千万]*[版代型级类期章])", normalized))


def _is_metric_label(text: str) -> bool:
    normalized = _normalize_term_text(text)
    return bool(_METRIC_LABEL_RE.search(normalized) and not re.search(r"\d|%|％", normalized))


def _source_span_is_example_list(text: str) -> bool:
    raw = unicodedata.normalize("NFKC", str(text or "")).strip()
    return bool(raw and (_has_forbidden_list_separator(raw) or re.search(r"(?:等|等等|等类)$", raw)))


def _has_literal_source_support(
    term: str,
    source_span: str,
    variants: list[str] | str | None = None,
) -> bool:
    """Require the returned term or an explicit alias to occur in its source span."""
    span_key = _normalize_term_key(source_span)
    if not span_key:
        return False

    forms = [term]
    if isinstance(variants, str):
        forms.append(variants)
    elif variants:
        forms.extend(variants)

    for form in forms:
        form_key = _normalize_term_key(form)
        if form_key and form_key in span_key:
            return True
    return False


def _has_strong_entity_signal(text: str, category: str = "") -> bool:
    normalized = _normalize_term_text(text)
    raw = unicodedata.normalize("NFKC", str(text or "")).strip()
    if _normalize_category(category) == "acronym":
        return True
    if _TECH_SLASH_NAME_RE.fullmatch(raw):
        return True
    if _is_metric_label(normalized):
        return True
    if re.search(r"\d", normalized) and _is_allowed_numeric_name(normalized):
        return True
    if normalized.isascii() and re.fullmatch(r"[A-Za-z][A-Za-z0-9._+\-/]*", normalized):
        return True
    return bool(_GENERIC_ENTITY_SUFFIX_RE.search(normalized))


def _has_list_entity_signal(text: str, category: str = "") -> bool:
    """Allow genuine named items in a list without treating all list items as terms."""
    normalized = _normalize_term_text(text)
    raw = unicodedata.normalize("NFKC", str(text or "")).strip()
    if not normalized:
        return False
    if _TECH_SLASH_NAME_RE.fullmatch(raw):
        return True
    if _is_metric_label(normalized):
        return True
    if re.search(r"\d", normalized) and _is_allowed_numeric_name(normalized):
        return True
    if (
        _normalize_category(category) == "product"
        and _has_cjk(normalized)
        and not _ACTION_CLAUSE_RE.search(normalized)
    ):
        return True
    return bool(_GENERIC_ENTITY_SUFFIX_RE.search(normalized))


def _is_numeric_evidence_phrase(text: str) -> bool:
    raw = unicodedata.normalize("NFKC", str(text or "")).strip()
    if not raw or not re.search(r"\d", raw):
        return False
    if re.fullmatch(r"[\d,\.]+(?:%|％|以上|以下|以内|左右|至|到)?", raw):
        return True
    if re.search(r"\d[\d,\.]*\s*[+＋]", raw) and _NUMERIC_EVIDENCE_NOUN_RE.search(raw):
        return True
    if re.search(r"\d+\s*[xX×*]\s*\d+", raw) and _NUMERIC_EVIDENCE_NOUN_RE.search(raw):
        return True
    if re.search(r"\d[\d,\.]*\s*(?:万|亿)\b", raw) and _NUMERIC_EVIDENCE_NOUN_RE.search(raw):
        return True
    if re.search(r"\d[\d,\.]*\s*(?:%|％|以上|以下|以内|左右|至|到)", raw) and _NUMERIC_EVIDENCE_NOUN_RE.search(raw):
        return True
    return False


def _is_contact_endpoint(text: str) -> bool:
    raw = unicodedata.normalize("NFKC", str(text or "")).strip()
    return _parse_contact_endpoint(raw) is not None


def is_public_contact_endpoint(text: str) -> bool:
    """Return whether text is a labelled public contact endpoint."""
    return _is_contact_endpoint(text)


def _parse_contact_endpoint(
    text: str, skip_label_check: bool = False
) -> tuple[str, str] | None:
    """Return a normalized contact label/value pair when ``text`` is explicit."""
    raw = unicodedata.normalize("NFKC", str(text or "")).strip()
    match = re.fullmatch(
        rf"(?P<label>[^:\n]{{1,48}}):\s*(?P<value>{_CONTACT_VALUE_PATTERN})",
        raw,
        flags=re.IGNORECASE,
    )
    if not match:
        match = re.fullmatch(
            r"(?P<label>[^:\n]{1,48})[\uFF1A:]\s*(?P<value>\S.{1,120})",
            raw,
        )
        if not match:
            return None

    label = re.sub(r"^[\s\-•·]+", "", match.group("label")).strip()
    value = match.group("value").strip().rstrip("，,；;。")
    if not label or not value:
        return None
    if not skip_label_check and not _CONTACT_LABEL_RE.search(label):
        return None
    return _display_term_text(label), value


def _is_document_identifier(
    text: str,
    source_span: str = "",
    plain: str = "",
) -> bool:
    """Identify record IDs that should remain searchable evidence, not graph nodes."""
    raw = unicodedata.normalize("NFKC", str(text or "")).strip()
    compact = re.sub(r"\s+", "", raw)
    if _PATENT_IDENTIFIER_RE.fullmatch(raw):
        return True
    context = f"{source_span} {plain}"
    return bool(
        _IDENTIFIER_CONTEXT_RE.search(context)
        and _DOCUMENT_IDENTIFIER_RE.fullmatch(compact)
    )


def _record_wrapper_base(text: str) -> str:
    """Return the reusable subject inside a certificate/report-style label."""
    normalized = _normalize_term_text(text)
    match = _RECORD_WRAPPER_RE.fullmatch(normalized)
    if not match:
        return ""
    return _display_term_text(match.group("base"))


def _normalize_contact_value(value: str) -> str:
    """Create a stable identity key without losing the human-readable value."""
    value = unicodedata.normalize("NFKC", str(value or "")).strip()
    value = value.rstrip("，,；;。")
    if "@" in value:
        return re.sub(r"\s+", "", value).lower()
    if re.fullmatch(r"\+?\d(?:[\s().\-]*\d){5,}", value):
        digits = re.sub(r"\D", "", value)
        return ("+" if value.startswith("+") else "") + digits
    if re.match(r"(?i)(?:https?://|www\.)", value):
        return re.sub(r"\s+", "", value).rstrip(".,;").lower()
    return re.sub(r"\s+", "", value).lower()


def _display_contact_value(value: str) -> str:
    value = unicodedata.normalize("NFKC", str(value or "")).strip()
    return value.rstrip("，,；;。")


def _canonical_contact_name(text: str, skip_label_check: bool = False) -> str:
    endpoint = _parse_contact_endpoint(text, skip_label_check=skip_label_check)
    if endpoint:
        label, value = endpoint
        return f"{label}:{_display_contact_value(value)}"
    return _display_term_text(text)


def _is_contact_label(text: str, category: str = "") -> bool:
    raw = unicodedata.normalize("NFKC", str(text or "")).strip()
    if not raw or _is_contact_endpoint(raw):
        return False
    if re.search(r"[@]", raw) or re.match(r"(?i)(?:https?://|www\.)", raw):
        return False
    return bool(_CONTACT_LABEL_RE.search(raw))


def _contact_identity(text: str, category: str = "") -> tuple[str, str, str] | None:
    """Return ``(group_key, label, value)`` for contact-specific deduplication."""
    is_contact = _normalize_category(category) == "contact"
    endpoint = _parse_contact_endpoint(text, skip_label_check=is_contact)
    if endpoint:
        label, value = endpoint
        return f"value:{_normalize_contact_value(value)}", label, value
    if _is_contact_label(text, category):
        label = _display_term_text(text)
        return f"label:{_normalize_term_key(label)}", label, ""
    return None


def _contact_label_score(label: str) -> tuple[int, int]:
    """Prefer a specific label over a generic one such as ``邮箱``."""
    generic = 1 if _normalize_term_key(label) in {
        "邮箱", "邮件", "电话", "手机", "联系方式", "联系", "客服", "热线",
        "email", "phone", "mobile", "hotline",
    } else 0
    return (generic, -len(_normalize_term_key(label)))


def _add_term_variant(term: Term, value: str) -> None:
    item = _canonical_contact_name(value)
    if not item:
        return
    item_key = _normalize_term_key(item)
    term_key = _normalize_term_key(term.term)
    existing = {_normalize_term_key(v) for v in term.variants}
    if item_key and item_key != term_key and item_key not in existing:
        term.variants.append(item)


def _dedup_contact_terms(terms: list[Term]) -> list[Term]:
    """Merge contact aliases by endpoint value, then by bare contact label."""
    endpoint_groups: dict[str, list[tuple[Term, str, str]]] = {}
    bare_groups: dict[str, list[tuple[Term, str, str]]] = {}

    for term in terms:
        identity = _contact_identity(term.term, term.category)
        if not identity:
            continue
        key, label, value = identity
        bucket = endpoint_groups if key.startswith("value:") else bare_groups
        bucket.setdefault(key, []).append((term, label, value))

    # A bare label can merge into an endpoint only when the label is exact.
    # Generic "邮箱" stays separate if several different mailboxes exist.
    for label_key, bare_items in list(bare_groups.items()):
        label = bare_items[0][1]
        matches = [
            (value_key, items)
            for value_key, items in endpoint_groups.items()
            if _normalize_term_key(items[0][1]) == _normalize_term_key(label)
        ]
        if len(matches) == 1:
            value_key, items = matches[0]
            items.extend(bare_items)
            del bare_groups[label_key]

    merged: list[Term] = []
    for items in list(endpoint_groups.values()) + list(bare_groups.values()):
        # The most specific label becomes canonical; all original spellings
        # remain searchable as variants.
        canonical_item = min(
            items,
            key=lambda item: (
                0 if item[2] else 1,
                _contact_label_score(item[1]),
                len(item[0].term),
            ),
        )
        canonical_term, canonical_label, canonical_value = canonical_item
        if canonical_value:
            canonical_name = (
                f"{canonical_label}:{_display_contact_value(canonical_value)}"
            )
        else:
            canonical_name = canonical_label

        result = Term(
            term=canonical_name,
            plain=canonical_term.plain,
            category="contact",
            source=canonical_term.source,
            variants=[],
        )
        for incoming, label, value in items:
            _merge_term_entry(result, incoming)
            _add_term_variant(result, label)
            if value:
                _add_term_variant(
                    result,
                    f"{label}:{_display_contact_value(value)}",
                )
        result.term = _display_term_text(canonical_name)
        result.category = "contact"
        normalized_variants: list[str] = []
        seen_variants: set[str] = set()
        for variant in result.variants:
            item = _canonical_contact_name(variant)
            key = _normalize_term_key(item)
            if not item or not key or key == _normalize_term_key(result.term):
                continue
            if key not in seen_variants:
                normalized_variants.append(item)
                seen_variants.add(key)
        result.variants = normalized_variants
        merged.append(result)
    return merged


def extract_contact_terms_from_sections(
    text_sections_path: str,
    exclude_sources: set[str] | None = None,
) -> list[dict]:
    """Recover contact endpoints from parsed source text using context-based detection.

    Two-tier strategy:
    1. In contact sections (联系我们/联系方式/Contact), extract ALL ``label: value``
       pairs — no label or value format whitelist. Any new contact type (微信, QQ,
       邮编, etc.) is automatically caught.
    2. In non-contact sections, only extract phone/email/URL endpoints via strict
       value-pattern matching to avoid false positives in general prose.
    """
    data = json.loads(Path(text_sections_path).read_text(encoding="utf-8"))
    recovered: list[dict] = []
    seen: set[tuple[str, str]] = set()
    strict_labels: set[str] = set()
    strict_re = re.compile(
        rf"(?P<label>[^:\n\-]{{1,48}})[\uFF1A:]\s*"
        rf"(?P<value>{_CONTACT_VALUE_PATTERN})",
        re.IGNORECASE,
    )
    broad_re = re.compile(
        r"(?P<label>[^\s:\n\-]{1,12})[\uFF1A:]\s*"
        r"(?P<value>[^\n\-]{2,120})",
        re.IGNORECASE,
    )
    for section in data:
        source = str(section.get("source_file", "unknown"))
        if exclude_sources and source in exclude_sources:
            continue
        heading = str(section.get("heading", ""))
        is_contact_section = bool(_CONTACT_SECTION_RE.search(heading))
        paragraphs = section.get("paragraphs", []) or []
        blocks: list[str] = []
        for paragraph in paragraphs:
            blocks.append(
                paragraph.get("text", "")
                if isinstance(paragraph, dict)
                else str(paragraph)
            )
        for table in section.get("tables", []) or []:
            for row in table.get("rows", []) or []:
                blocks.append("：".join(str(cell) for cell in (row or [])))
        for block in blocks:
            text = unicodedata.normalize("NFKC", str(block or ""))
            for match in strict_re.finditer(text):
                label = re.sub(r"^[\s\-•·]+", "", match.group("label")).strip()
                value = match.group("value").strip().rstrip("，,；;。")
                if not label or not value:
                    continue
                endpoint = _parse_contact_endpoint(f"{label}:{value}")
                if not endpoint:
                    continue
                label, value = endpoint
                term = f"{label}:{value}"
                key = (_normalize_term_key(term), source)
                if key in seen:
                    continue
                seen.add(key)
                recovered.append({
                    "term": term,
                    "plain": f"公开联系方式：{label}={value}",
                    "category": "contact",
                    "variants": [],
                    "source": source,
                    "source_span": f"{label}：{value}",
                })
                strict_labels.add(_normalize_term_key(label))
            if is_contact_section:
                for match in broad_re.finditer(text):
                    label = re.sub(r"^[\s\-•·]+", "", match.group("label")).strip()
                    value = match.group("value").strip().rstrip("，,；;。")
                    if not label or not value:
                        continue
                    if _normalize_term_key(label) in strict_labels:
                        continue
                    endpoint = _parse_contact_endpoint(
                        f"{label}:{value}", skip_label_check=True
                    )
                    if not endpoint:
                        continue
                    label, value = endpoint
                    term = f"{label}:{value}"
                    key = (_normalize_term_key(term), source)
                    if key in seen:
                        continue
                    seen.add(key)
                    recovered.append({
                        "term": term,
                        "plain": f"公开联系方式：{label}={value}",
                        "category": "contact",
                        "variants": [],
                        "source": source,
                        "source_span": f"{label}：{value}",
                    })
    return recovered


def _should_reject_term(
    text: str,
    source_span: str = "",
    category: str = "",
    plain: str = "",
) -> bool:
    raw = unicodedata.normalize("NFKC", str(text or "")).strip()
    normalized = _normalize_term_text(raw)
    if not normalized or normalized.lower() == "unknown":
        return True
    # Contact labels are valid nodes even when the source does not expose the
    # endpoint value in the same extraction result. They may merge later with
    # a more specific ``label:value`` contact entity.
    if _is_contact_label(raw, category):
        return False
    if _GENERIC_TERM_RE.fullmatch(normalized):
        return True
    if _is_contact_endpoint(raw):
        return False
    if _is_document_identifier(raw, source_span, plain):
        return True
    # A list-only mention is not enough unless the candidate itself has a
    # strong naming signal, such as a product name or a standard/version.
    if _source_span_is_example_list(source_span) and not _has_list_entity_signal(
        normalized,
        category,
    ):
        return True
    if _HONOR_TERM_RE.search(normalized) and not _has_strong_entity_signal(normalized, category):
        return True
    if _DOCUMENT_LABEL_TERM_RE.search(normalized) and not _has_strong_entity_signal(normalized, category):
        return True
    if _PROMO_LABEL_TERM_RE.search(normalized) and not _has_strong_entity_signal(normalized, category):
        return True
    if _is_numeric_evidence_phrase(normalized) and not _has_strong_entity_signal(normalized, category):
        return True
    if re.search(r"(?:及|和|与)", normalized) and not _has_strong_entity_signal(normalized, category):
        return True
    if _has_forbidden_list_separator(raw) or _has_forbidden_list_separator(normalized):
        return True
    if re.search(r"(?:等|等等|等类)$", raw) and len(normalized) > 4:
        return True
    if re.search(r"[。！？!?]", raw):
        return True
    if re.search(r"\d|%|％", normalized) and not _is_allowed_numeric_name(normalized):
        return True
    if _NUMERIC_VALUE_RE.search(raw) and not _is_allowed_numeric_name(normalized):
        return True
    if _ACTION_CLAUSE_RE.search(normalized) and not _is_metric_label(normalized):
        return True
    if _has_cjk(normalized) and len(normalized) > 24:
        return True
    if not _has_cjk(normalized) and len(normalized.split()) > 5:
        return True
    return False


def _normalize_variants(variants: list[str] | str | None, term_key: str) -> list[str]:
    if not variants:
        return []
    if isinstance(variants, str):
        variants = [variants]
    seen: set[str] = set()
    out: list[str] = []
    for raw in variants:
        if _should_reject_term(raw, category="jargon"):
            continue
        item = _display_term_text(raw)
        key = _normalize_term_key(item)
        if not key or key == term_key or key in seen:
            continue
        seen.add(key)
        out.append(item)
    return out


def _source_parts(source: str) -> list[str]:
    parts = []
    for raw in str(source or "").split(","):
        part = raw.strip()
        if part:
            parts.append(part)
    return parts


def _merge_sources(existing: str, incoming: str) -> str:
    seen = set(_source_parts(existing))
    merged = list(_source_parts(existing))
    for part in _source_parts(incoming):
        if part not in seen:
            merged.append(part)
            seen.add(part)
    return ", ".join(merged)


def _term_preference_score(term: str, plain: str) -> tuple[int, int, int, int]:
    normalized = _normalize_term_text(term)
    separators = sum(normalized.count(ch) for ch in ("/", ",", "，", ";", "；", "、", "|"))
    noisy_suffix = 1 if re.search(r"(等|相关|相关的|解决方案|服务|产品)$", normalized) else 0
    has_digits = 1 if re.search(r"\d", normalized) else 0
    # Prefer shorter, cleaner, less noisy labels.
    return (noisy_suffix, len(normalized), separators, has_digits)


def _merge_term_entry(existing: Term, incoming: Term) -> None:
    if len(incoming.plain) > len(existing.plain):
        existing.plain = incoming.plain
    if incoming.source:
        existing.source = _merge_sources(existing.source, incoming.source)
    existing_variants = {_normalize_term_key(v) for v in existing.variants if _normalize_term_key(v)}
    for v in incoming.variants:
        v_key = _normalize_term_key(v)
        if v_key and v_key not in existing_variants and v_key != _normalize_term_key(existing.term):
            existing.variants.append(v)
            existing_variants.add(v_key)


def parse_llm_terms(raw_json: str) -> list[Term]:
    """Parse LLM output (JSON array) into Term objects.

    Handles markdown code fences and partial JSON recovery.
    """
    cleaned = raw_json.strip()
    # Strip markdown fences
    if cleaned.startswith("```json"):
        cleaned = cleaned[7:]
    elif cleaned.startswith("```"):
        cleaned = cleaned[3:]
    if cleaned.endswith("```"):
        cleaned = cleaned[:-3]
    cleaned = cleaned.strip()

    # Locate JSON array
    start = cleaned.find("[")
    end = cleaned.rfind("]")
    if start == -1 or end == -1:
        raise ValueError("No JSON array found in LLM output")

    cleaned = cleaned[start:end + 1]
    entries = json.loads(cleaned)

    terms = []
    for e in entries:
        category = e.get("category", "")
        source_span = e.get("source_span", "")
        plain = e.get("plain", "")
        variants = e.get("variants", [])
        if _should_reject_term(
            e.get("term", ""),
            source_span=source_span,
            category=category,
            plain=plain,
        ):
            continue
        if not _has_literal_source_support(
            e.get("term", ""),
            source_span,
            variants,
        ):
            continue
        raw_term = e.get("term", "unknown")
        contact_identity = _contact_identity(raw_term, category)
        is_contact = contact_identity is not None
        term_text = (
            _canonical_contact_name(raw_term, skip_label_check=is_contact)
            if contact_identity
            else _display_term_text(raw_term)
        )
        term_key = _normalize_term_key(term_text)
        term_category = _normalize_category(category)
        if term_category == "contact" and not contact_identity:
            term_category = "concept"
        terms.append(Term(
            term=term_text or "unknown",
            plain=plain,
            category=term_category,
            source=e.get("source", ""),
            variants=_normalize_variants(variants, term_key),
        ))
    return terms


def dedup_and_merge(terms: list[Term]) -> list[Term]:
    """Deduplicate terms across documents.

    Merge by normalized term key so obvious aliases collapse together.
    """
    best: dict[str, Term] = {}
    regular_terms: list[Term] = []
    contact_terms: list[Term] = []
    for t in terms:
        if _normalize_category(t.category) == "contact" and not _contact_identity(
            t.term,
            t.category,
        ):
            t.category = "concept"
        if _should_reject_term(t.term, category=t.category, plain=t.plain):
            continue
        contact_identity = _contact_identity(t.term, t.category)
        if contact_identity:
            t.category = "contact"
            contact_terms.append(t)
            continue
        t.term = _display_term_text(t.term) or t.term
        t.variants = _normalize_variants(t.variants, _normalize_term_key(t.term))
        regular_terms.append(t)

    for t in regular_terms:
        key = _normalize_term_key(t.term)
        if not key:
            continue
        if key not in best:
            best[key] = t
        else:
            existing = best[key]
            if _term_preference_score(t.term, t.plain) < _term_preference_score(existing.term, existing.plain):
                preferred, other = t, existing
                _merge_term_entry(preferred, other)
                best[key] = preferred
            else:
                _merge_term_entry(existing, t)

    # Canonicalize aliases in a second pass so newly merged variants are deduped.
    # A record title such as "CE certificate" is evidence of the reusable
    # "CE" concept when that base term already exists; keep it as an alias
    # instead of exporting another definition-only node.
    for key, term in list(best.items()):
        base = _record_wrapper_base(term.term)
        base_key = _normalize_term_key(base)
        target = best.get(base_key)
        if not base_key or not target or target is term:
            continue
        _merge_term_entry(target, term)
        existing_variant_keys = {_normalize_term_key(item) for item in target.variants}
        if key not in existing_variant_keys and key != _normalize_term_key(target.term):
            target.variants.append(term.term)
        del best[key]

    for term in best.values():
        term.variants = _normalize_variants(term.variants, _normalize_term_key(term.term))
    return list(best.values()) + _dedup_contact_terms(contact_terms)


def build_and_save_glossary(
    client_dir: str,
    llm_raw_output: str,
    output_path: Optional[str] = None,
    terms: list[Term] | None = None,
) -> Glossary:
    """Parse LLM output → dedup → save glossary JSON."""
    if terms is None:
        terms = parse_llm_terms(llm_raw_output)
        terms = dedup_and_merge(terms)

    # Determine source docs from terms
    source_docs = list(set(t.source for t in terms if t.source))

    glossary = Glossary(
        generated_at=str(date.today()),
        source_docs=source_docs,
        terms=terms,
    )

    if output_path is None:
        output_path = str(Path(client_dir) / "knowledge" / "term_glossary.json")

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        json.dumps(glossary.to_dict(), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return glossary


def glossary_stats(client_dir: str) -> dict:
    """Print stats for an existing glossary."""
    path = Path(client_dir) / "knowledge" / "term_glossary.json"
    if not path.exists():
        return {"exists": False}
    data = json.loads(path.read_text(encoding="utf-8"))
    meta = data.get("meta", {})
    terms = data.get("terms", [])
    cats = {}
    for t in terms:
        c = t.get("category", "unknown")
        cats[c] = cats.get(c, 0) + 1
    return {
        "exists": True,
        "term_count": meta.get("term_count", len(terms)),
        "source_docs": meta.get("source_docs", []),
        "categories": cats,
    }

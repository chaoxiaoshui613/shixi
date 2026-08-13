"""Fact extraction orchestrator — Phase 2b pipeline.

Architecture (Python + LLM API, no subprocess):
  build_prompts() → execute() → parse → dedup → merge → save

Usage:
  # Test: run 1 doc to verify the approach
  python -m ingest.fact_extraction.orchestrator \
    --client-dir clients/baishan --execute --max-docs 1

  # Full run with resume
  python -m ingest.fact_extraction.orchestrator \
    --client-dir clients/baishan --execute --resume

  # Regenerate derived views only
  python -m ingest.fact_extraction.orchestrator \
    --client-dir clients/baishan --derive
"""

from __future__ import annotations

import json
import os
import re
import sys
import tempfile
import time
import unicodedata
from pathlib import Path

from ingest.llm import LLMClient
from ingest.llm.client import get_reasoning_effort
from ingest.section_text import (
    section_body_blocks,
    section_heading_line,
)
from ingest.fact_extraction.service import (
    dedup_edges,
    import_from_glossary,
    load_graph,
    parse_llm_facts,
    save_graph,
    _edge_id,
    _normalize_entity_id,
)
from ingest.entity_resolution import (
    aliases_from_observations,
    build_entity_resolution_index,
    normalize_entity_id,
    resolve_entity_reference,
)
from ingest.fact_extraction.models import (
    GraphEdge, GraphEntity, KnowledgeGraph,
    FACT_PREDICATES,
)


def _build_system_prompt() -> str:
    pred_lines = "\n".join(
        f"- {k:15s} — {v}"
        for k, v in FACT_PREDICATES.items()
    )
    return (
        "You are a fact extraction expert. Extract factual assertions "
        "from the document as structured fact cards (subject-predicate-object triples). "
        "Adapt to whatever domain the document covers.\n\n"
        "Use these predicate types:\n"
        f"{pred_lines}\n\n"
        "Rules:\n"
        "1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. "
        "If it does not, omit the fact.\n"
        "2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when "
        "the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). "
        "Do not introduce a new entity merely because an object is short or noun-like.\n"
        "3. confidence: high = explicitly stated, medium = clearly implied, low = inferred\n"
        "4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)\n"
        "5. For an explicit public contact endpoint written as 'label: value', emit a has_contact fact. "
        "Keep the label and exact value together as the object; contact endpoints may become entities.\n"
        "   Only an explicit public contact endpoint written as 'label: value' may be a new object entity. "
        "Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric "
        "scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional "
        "phrases must stay as literal evidence text instead of becoming new entities\n"
        "   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object\n"
        "6. Only extract facts with clear supporting text — don't invent\n"
        "7. Prioritize non-obvious facts that add knowledge beyond term definitions\n\n"
        "Return ONLY valid JSON. No explanations, no markdown fences, no preamble — "
        'start directly with {"facts":\n'
        '{"facts": [\n'
        '  {"subject": "...", "predicate": "provides", "object": "...",\n'
        '   "confidence": "high", "context": "原文证据...",\n'
        '   "category": "capability|requirement|architecture|compliance|use_case|competitive|contact"}\n]}'
    )


SYSTEM_PROMPT = _build_system_prompt()


def build_fact_prompts(
    text_sections_path: str,
    entities: list[GraphEntity],
    max_chars: int = 1000,
    overlap_chars: int = 80,
    exclude: set[str] | None = None,
) -> list[dict]:
    """Build fact extraction prompts from parsed sections + glossary entities."""
    with open(text_sections_path, encoding="utf-8") as f:
        sections = json.load(f)

    doc_map: dict[str, list[dict]] = {}
    for sec in sections:
        sf = sec.get("source_file", "unknown")
        doc_map.setdefault(sf, []).append(sec)
    if exclude:
        doc_map = {k: v for k, v in doc_map.items() if k not in exclude}

    # Build source-file → text map for primary entity detection
    doc_texts_map: dict[str, str] = {}
    for sf, secs in doc_map.items():
        parts = []
        for sec in secs:
            for p in sec.get("paragraphs", []):
                parts.append(p)
            for t in sec.get("tables", []):
                parts.append(str(t))
        doc_texts_map[sf] = "\n".join(parts)

    primary_entity = _detect_primary_entity(entities, doc_texts_map)

    jobs = []
    for source_file, secs in doc_map.items():
        doc_chunks = _build_doc_chunks(secs, max_chars, overlap_chars)
        total_parts = len(doc_chunks)
        for i, chunk in enumerate(doc_chunks, start=1):
            sf = f"{source_file} [part {i}]" if total_parts > 1 else source_file
            jobs.append(_build_job_for_chunk(sf, source_file, chunk, entities, primary_entity))
    return [j for j in jobs if j["char_count"] > 0 and j.get("entity_count", 0) > 0]


_COMPANY_KEYWORDS = ("公司", "科技", "集团", "有限", "实业", "Corp", "Ltd", "Inc", "LLC", "Co.", "Technologies")

# Names matching these patterns are contact endpoints, not organization names.
_CONTACT_PATTERNS = ("电话", "地址", "邮箱", "网址", ":", "@", " hotline", "tel")


def _detect_primary_entity(
    entities: list[GraphEntity],
    doc_texts_map: dict[str, str] | None = None,
) -> GraphEntity | None:
    """Auto-detect the client's primary entity (company) from the glossary.

    Scoring:
      - Document frequency (how many source files mention the entity): ×5
      - Name contains "公司" (Chinese company suffix): +10
      - Name is in Chinese (CJK characters present): +3
      - Each observation: +2
      - Name length (longer = more specific): +0.1 per char
    Picks the highest-scoring entity among company-like names.
    Falls back to the entity with the most observations.
    """
    import unicodedata

    def _has_cjk(text: str) -> bool:
        return any(unicodedata.category(ch).startswith("Lo") for ch in text)

    def _is_contact(name: str) -> bool:
        lower = name.lower()
        return any(p in lower for p in _CONTACT_PATTERNS)

    def _doc_frequency(entity: GraphEntity) -> int:
        if not doc_texts_map:
            return 0
        names = [entity.name.strip().lower(), *aliases_from_observations(entity.observations)]
        names = [n for n in names if n]
        count = 0
        for text in doc_texts_map.values():
            text_lower = text.lower()
            if any(n in text_lower for n in names):
                count += 1
        return count

    candidates = []
    for entity in entities:
        name = entity.name.strip()
        if not any(kw.lower() in name.lower() for kw in _COMPANY_KEYWORDS):
            continue
        if _is_contact(name):
            continue
        score = 0.0
        score += _doc_frequency(entity) * 5
        if "公司" in name:
            score += 10
        if _has_cjk(name):
            score += 3
        score += len(entity.observations) * 2
        score += len(name) * 0.1
        candidates.append((score, entity))

    if candidates:
        candidates.sort(key=lambda x: x[0], reverse=True)
        return candidates[0][1]

    if entities:
        return max(entities, key=lambda e: len(e.observations))
    return None


def _matching_entities_for_chunk(
    entities: list[GraphEntity],
    doc_text: str,
    primary_entity: GraphEntity | None = None,
) -> list[GraphEntity]:
    text_lower = doc_text.lower()
    matches = []
    seen = set()
    for entity in entities:
        names = [entity.name.strip(), *aliases_from_observations(entity.observations)]
        if not any(name and name.lower() in text_lower for name in names):
            continue
        if entity.id in seen:
            continue
        seen.add(entity.id)
        matches.append(entity)
    # Always include the primary entity so documents that don't mention the
    # company name can still be linked to it.
    if primary_entity and primary_entity.id not in seen:
        matches.append(primary_entity)
    return matches


def _entities_text(entities: list[GraphEntity], primary_entity: GraphEntity | None = None) -> str:
    lines = []
    for entity in entities:
        obs = (entity.observations[0][:100] if entity.observations else "")
        aliases = aliases_from_observations(entity.observations)
        alias_text = f" aliases={','.join(sorted(aliases))}" if aliases else ""
        is_primary = primary_entity and entity.id == primary_entity.id
        primary_tag = " (primary)" if is_primary else ""
        lines.append(f"  - {entity.name}{primary_tag} — [{entity.type}]{alias_text} {obs}")
    return "\n".join(lines) if lines else "(no glossary terms appear in this chunk)"


def _entities_text_for_chunk(
    entities: list[GraphEntity],
    doc_text: str,
    primary_entity: GraphEntity | None = None,
) -> str:
    matched = _matching_entities_for_chunk(entities, doc_text, primary_entity)
    return _entities_text(matched, primary_entity)


def _build_job_for_chunk(
    source_file: str,
    base_source: str,
    doc_text: str,
    entities: list[GraphEntity],
    primary_entity: GraphEntity | None = None,
) -> dict:
    entities_text = _entities_text_for_chunk(entities, doc_text, primary_entity)
    return {
        "source_file": source_file,
        "base_source": base_source,
        "doc_text": doc_text,
        "prompt_text": _make_user_prompt(source_file, entities_text, doc_text),
        "char_count": len(doc_text),
        "entity_count": _count_entity_lines(entities_text),
    }


def _count_entity_lines(entities_text: str) -> int:
    if entities_text.startswith("(no glossary terms"):
        return 0
    return sum(1 for line in entities_text.splitlines() if line.strip().startswith("-"))


def _make_user_prompt(source_file: str, entities_text: str, doc_text: str) -> str:
    primary_hint = ""
    if "(primary)" in entities_text:
        primary_hint = (
            "\nNote: The entity marked (primary) is the client's main organization. "
            "Document content may implicitly describe its attributes, capabilities, or business "
            "even when the entity name is not explicitly mentioned in the text. "
            "If the document describes a mission, vision, value, slogan, certification, "
            "achievement, or any organizational attribute, link it to the (primary) entity.\n"
        )
    return (
        f"Document: {source_file}\n\n"
        f"Known glossary terms (reference these as subjects):\n{entities_text}\n\n"
        f"{primary_hint}"
        f"---BEGIN DOCUMENT---\n{doc_text}\n---END DOCUMENT---\n\n"
        f"Extract fact cards. Return ONLY valid JSON per the schema."
    )


def _build_doc_chunks(secs: list[dict], max_chars: int, overlap_chars: int = 80) -> list[str]:
    chunks: list[str] = []
    current = ""
    for sec in secs:
        rendered = _render_section(sec).strip()
        if not rendered:
            continue

        pieces = _section_chunks(sec, max_chars, overlap_chars) if len(rendered) > max_chars else [rendered]
        for piece in pieces:
            piece = piece.strip()
            if not piece:
                continue
            candidate = f"{current}\n{piece}".strip() if current else piece
            if current and len(candidate) > max_chars:
                chunks.append(current.strip())
                current = piece
            else:
                current = candidate

    if current.strip():
        chunks.append(current.strip())
    return chunks


def _render_section(sec: dict) -> str:
    heading = sec.get("heading", "") or ""
    level = min(sec.get("level", 1), 6)
    text_parts = section_body_blocks(sec)
    body = "\n".join(text_parts)
    return f"{'#' * level} {heading}\n{body}\n" if body else ""


def _section_paragraphs(sec: dict) -> list[str]:
    return section_body_blocks(sec)


def _section_heading_line(sec: dict) -> str:
    return section_heading_line(sec)


def _with_heading(sec: dict, body: str) -> str:
    body = body.strip()
    if not body:
        return ""
    return f"{_section_heading_line(sec)}\n{body}"


def _section_chunks(sec: dict, max_chars: int, overlap_chars: int = 80) -> list[str]:
    """Use section as the semantic unit; split only when the section is too large."""
    section_text = _render_section(sec).strip()
    if not section_text:
        return []
    if len(section_text) <= max_chars:
        return [section_text]

    paragraphs = _section_paragraphs(sec)
    body_chunks = []
    current = ""
    for paragraph in paragraphs:
        candidate = f"{current}\n{paragraph}".strip() if current else paragraph
        if current and len(_with_heading(sec, candidate)) > max_chars:
            body_chunks.append(current)
            current = ""

        if len(_with_heading(sec, paragraph)) <= max_chars:
            current = f"{current}\n{paragraph}".strip() if current else paragraph
            continue

        for sentence_chunk in _split_text(paragraph, max_chars=max_chars - len(_section_heading_line(sec)) - 1):
            if sentence_chunk.strip():
                body_chunks.append(sentence_chunk.strip())

    if current:
        body_chunks.append(current)

    chunks = []
    previous_body = ""
    for body in body_chunks:
        merged_body = _merge_overlap(previous_body, body, overlap_chars)
        chunk = _with_heading(sec, merged_body)
        if chunk:
            chunks.append(chunk)
        previous_body = body
    return chunks


def _merge_overlap(previous_body: str, body: str, overlap_chars: int) -> str:
    body = body.strip()
    if not previous_body or overlap_chars <= 0:
        return body
    overlap = previous_body.strip()[-overlap_chars:].strip()
    if not overlap or body.startswith(overlap):
        return body
    return f"上文：{overlap}\n{body}"


def _split_text(text: str, max_chars: int) -> list[str]:
    max_chars = max(50, max_chars)
    units = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if len(line) <= max_chars:
            units.append(line)
            continue

        sentences = re.split(r'(?<=[。！？；.!?;•])\s*', line)
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
            if len(sentence) <= max_chars:
                units.append(sentence)
            else:
                step = max(1, max_chars)
                for i in range(0, len(sentence), step):
                    units.append(sentence[i:i + step])

    chunks, current, current_len = [], [], 0
    for unit in units:
        unit_len = len(unit) + 1
        if current and current_len + unit_len > max_chars:
            chunks.append("\n".join(current))
            current, current_len = [], 0
        current.append(unit)
        current_len += unit_len
    if current:
        chunks.append("\n".join(current))
    return chunks


def _safe_name(source_file: str) -> str:
    return (source_file.replace(" ", "_").replace("/", "_")
            .replace(".", "_").replace("[", "").replace("]", ""))


def _base_source_name(source_file: str) -> str:
    return re.sub(r"\s+\[(?:part|subpart)\s+\d+\]", "", source_file).strip()


_ENTITY_HINT_RE = re.compile(
    r"(?:api|sdk|sip|http|smpp|cpaas|ccaas|did|erp|crm|saas|paas|"
    r"iso\d{3,5}|pse|vasp|app|"
    r"云呼叫中心|国际短信|国际语音|短信验证码|语音验证码|"
    r"公司|协会|平台|系统|中心|协议|标准|认证|证书|产品|服务)$",
    re.IGNORECASE,
)

_LITERAL_VERB_RE = re.compile(
    r"^(提供|支持|覆盖|提升|提高|降低|减少|达到|超过|实现|满足|识别|生成|自动|优化|保障|"
    r"服务|应用|适用|部署|触达|转接|发送|回填|验证)",
)

_LITERAL_METRIC_RE = re.compile(
    r"(?:\d|%|％|万|亿|家|人|个|年|月|日|天|小时|分钟|次|倍|国家|地区|用户|企业|团队|员工|订单|交易额|"
    r"成本|回填率|送达率|可用性|成功率|真实性|效率|规模|范围|数量|分支机构)"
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
_LITERAL_HONOR_RE = re.compile(r"(?:奖|奖项|荣誉|奖章)$")
_LITERAL_DOC_LABEL_RE = re.compile(
    r"(?:指南|白皮书|报告|新闻|资讯|动态|活动|展会|案例|手册|清单|合集|资料|目录|简介|介绍|报道)$"
)
_LITERAL_PROMO_RE = re.compile(r"(?:开箱即用|即插即用|一站式|零代码|免配置|免安装)$")
_LITERAL_TASK_RE = re.compile(r"(?:预约确认|客户反馈|信息收集)$")
_NUMERIC_EVIDENCE_NOUN_RE = re.compile(
    r"(?:家|人|名|个|户|台|套|条|次|年|月|日|天|小时|分钟|秒|"
    r"用户|客户|企业|员工|团队|人员|资源|运营商|国家|地区|市场|分支机构|"
    r"通道|节点|线路|专线|订单|账号|设备|终端|门店|城市|站点|服务|覆盖|"
    r"回填率|到达率|可用性|成功率|真实性|投诉率|处理量|交易额|规模|范围|数量|成本|效率)"
)


def _is_observation_only_phrase(text: str) -> bool:
    raw = (text or "").strip()
    if not raw or raw == "__text__":
        return True
    if _CONTACT_ENDPOINT_RE.fullmatch(raw):
        return False
    if re.search(r"[、，,;/|]", raw):
        if "/" in raw:
            safe = re.sub(
                r"\b(?:ISO/IEC|TCP/IP|HTTP/\d(?:\.\d+)?|SIP/2\.0)\b",
                "",
                raw,
                flags=re.IGNORECASE,
            )
            if "/" not in safe:
                return False
        return True
    if _LITERAL_HONOR_RE.search(raw):
        return True
    if _LITERAL_DOC_LABEL_RE.search(raw):
        return True
    if _LITERAL_PROMO_RE.search(raw):
        return True
    if _LITERAL_TASK_RE.search(raw):
        return True
    if _is_numeric_evidence_phrase(raw):
        return True
    if re.search(r"(?:及|和|与)", raw) and not _ENTITY_HINT_RE.search(raw):
        return True
    return False


_LIST_SPLIT_RE = re.compile(r"[、，,;/|]+")


def _split_list_like_text(text: str) -> list[str]:
    raw = (text or "").strip().strip("。；;，,")
    if not raw:
        return []
    if "等" in raw:
        head = raw.split("等", 1)[0].strip()
        if head and re.search(r"[、，,;/|]", head):
            raw = head
    if not re.search(r"[、，,;/|]", raw):
        return [raw]
    parts = [p.strip(" 。；;，,") for p in _LIST_SPLIT_RE.split(raw)]
    cleaned = []
    for part in parts:
        part = " ".join(part.split()).strip()
        if not part or part in {"及", "和", "与", "以及"}:
            continue
        cleaned.append(part)
    return cleaned or [raw]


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


def _pretty_entity_name(entity_id: str) -> str:
    name = entity_id.replace("_", " ").strip()
    if name.isascii() and re.fullmatch(r"[A-Za-z][A-Za-z0-9._+\-/]*", name) and len(re.sub(r"[^A-Za-z]", "", name)) <= 6 and name == name.lower():
        return name.upper()
    return name


def _is_literal_fact_object(text: str) -> bool:
    raw = (text or "").strip()
    if _is_observation_only_phrase(raw):
        return True
    if re.search(r"(等|等等|等类|相关|相关的|类等)$", raw):
        return True
    if _is_numeric_evidence_phrase(raw):
        return True
    if _LITERAL_VERB_RE.search(raw) and _LITERAL_METRIC_RE.search(raw):
        return True
    if re.search(r"\d", raw) and re.search(r"(覆盖|提升|提高|降低|减少|达到|超过|回填率|送达率|可用性|成功率|真实性|成本|效率|国家|地区|企业|用户|团队|员工|规模|范围|数量|分支机构)", raw):
        return True
    if len(raw) > 24 and not _looks_like_entity_candidate(raw):
        return True
    return False


def _looks_like_entity_candidate(text: str) -> bool:
    raw = (text or "").strip()
    if not raw:
        return False
    if _CONTACT_ENDPOINT_RE.fullmatch(raw):
        return True
    if _is_observation_only_phrase(raw):
        return False
    if _is_numeric_evidence_phrase(raw):
        return False
    if re.fullmatch(r"(?:[A-Za-z]{2,}/\d+(?:\.\d+)?|[A-Za-z]{2,}/[A-Za-z]{2,}(?:/\d+(?:\.\d+)?)?)", raw):
        return True
    if re.fullmatch(r"[A-Za-z]{2,}/[A-Za-z]{2,}\s*\d+(?:\.\d+)?", raw):
        return True
    if _ENTITY_HINT_RE.search(raw):
        return True
    if len(raw) <= 12 and not re.search(r"[、，,;/|]", raw):
        if not _LITERAL_VERB_RE.search(raw):
            return True
    if len(raw) <= 20 and re.search(r"(解决方案|管理体系|会员单位|研究院|平台|系统|中心)$", raw):
        return True
    return False


def _expand_list_like_fact_edges(
    edges: list[GraphEdge],
    entity_index: dict[str, str],
    entity_by_id: dict[str, GraphEntity],
) -> list[GraphEdge]:
    expanded: list[GraphEdge] = []
    for edge in edges:
        expanded.append(edge)
        pieces = _split_list_like_text(edge.target)
        if len(pieces) <= 1:
            continue

        resolved_targets: list[str] = []
        for piece in pieces:
            if _is_literal_fact_object(piece):
                continue
            norm = _normalize_entity_id(piece)
            if not norm:
                continue
            resolved = entity_index.get(norm) or (norm if norm in entity_by_id else "")
            if resolved:
                resolved_targets.append(resolved)

        for target_id in dict.fromkeys(resolved_targets):
            expanded.append(
                GraphEdge(
                    id=_edge_id(edge.source, edge.relation, target_id),
                    source=edge.source,
                    relation=edge.relation,
                    target=target_id,
                    confidence=edge.confidence,
                    source_file=edge.source_file,
                    context=edge.context,
                    category=edge.category,
                )
            )
    return expanded


def _build_entity_resolution_index(graph: KnowledgeGraph) -> dict[str, str]:
    return build_entity_resolution_index(graph.entities)


def _resolve_fact_entity(
    graph: KnowledgeGraph,
    entity_ref: str,
    entity_index: dict[str, str],
    entity_by_id: dict[str, GraphEntity],
    *,
    allow_contact_creation: bool = False,
) -> tuple[str | None, bool]:
    """Resolve against the frozen term pool; only materialize contact endpoints."""
    resolved_existing = resolve_entity_reference(
        entity_ref,
        list(entity_by_id.values()),
    )
    if resolved_existing:
        return resolved_existing, False

    entity_id = normalize_entity_id(entity_ref)
    if entity_id in entity_by_id:
        return entity_id, False
    if not entity_id:
        return None, False

    resolved = entity_index.get(entity_id)
    if resolved:
        return resolved, False
    if not allow_contact_creation or not _CONTACT_ENDPOINT_RE.fullmatch(entity_ref.strip()):
        return None, False

    entity = GraphEntity(
        id=entity_id,
        name=_pretty_entity_name(entity_id),
        type="contact" if _CONTACT_ENDPOINT_RE.fullmatch(entity_ref.strip()) else "term",
        observations=[f"自动从事实抽取创建: {entity_ref}"],
    )
    graph.add_entity(entity)
    entity_by_id[entity.id] = entity
    entity_index[entity_id] = entity.id
    entity_index[_normalize_entity_id(entity.name)] = entity.id
    return entity.id, True


def _infer_document_subject(
    doc_text: str,
    entities: list[GraphEntity],
    source_file: str = "",
) -> GraphEntity | None:
    """Choose the most likely primary entity for document-level contact facts."""
    text = _compact_match_text(doc_text)
    source_name = _compact_match_text(Path(source_file).stem)
    primary_candidates: list[tuple[float, GraphEntity]] = []
    fallback_candidates: list[tuple[float, GraphEntity]] = []
    for entity in entities:
        if entity.type in {"contact", "acronym"}:
            continue
        name = entity.name.strip()
        compact_name = _compact_match_text(name)
        if len(compact_name) < 2 or compact_name not in text:
            continue
        occurrences = text.count(compact_name)
        first_pos = text.find(compact_name)
        is_primary_type = entity.type in {"product", "organization"}
        type_bonus = 100 if is_primary_type else 0
        title_bonus = 500 if compact_name in source_name else 0
        short_penalty = 80 if len(compact_name) <= 4 else 0
        length_bonus = min(len(compact_name), 30) / 10
        early_bonus = 10 if first_pos >= 0 and first_pos < 1000 else 0
        score = (
            title_bonus
            + type_bonus
            + min(occurrences, 5) * 10
            + length_bonus
            + early_bonus
            - short_penalty
        )
        (primary_candidates if is_primary_type else fallback_candidates).append((score, entity))
    candidates = primary_candidates or fallback_candidates
    if not candidates:
        return None
    return max(candidates, key=lambda item: (item[0], len(item[1].name)))[1]


def _compact_match_text(value: str) -> str:
    """Normalize harmless source/name formatting differences for matching."""
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", str(value or "")).lower())


def _add_deterministic_contact_edges(
    graph: KnowledgeGraph,
    jobs: list[dict],
    entity_index: dict[str, str],
    entity_by_id: dict[str, GraphEntity],
) -> int:
    """Connect recovered contact entities to each document's primary entity."""
    contacts = [entity for entity in graph.entities if entity.type == "contact"]
    if not contacts:
        return 0
    added = 0
    existing = {(edge.source, edge.relation, edge.target) for edge in graph.edges}
    documents: dict[str, list[str]] = {}
    for job in jobs:
        source = job.get("base_source") or job.get("source_file", "")
        documents.setdefault(source, []).append(job.get("doc_text", ""))

    for source_file, chunks in documents.items():
        document_text = "\n".join(chunks)
        subject = _infer_document_subject(document_text, graph.entities, source_file)
        if not subject:
            continue
        text = document_text
        compact_text = _compact_match_text(text)
        for contact in contacts:
            if _compact_match_text(contact.name) not in compact_text:
                continue
            key = (subject.id, "has_contact", contact.id)
            if key in existing:
                continue
            graph.add_edge(GraphEdge(
                id=_edge_id(subject.id, "has_contact", contact.id),
                source=subject.id,
                relation="has_contact",
                target=contact.id,
                confidence="high",
                source_file=source_file,
                context=f"原文明确列出：{contact.name}",
                category="contact",
            ))
            existing.add(key)
            added += 1
    return added


def _append_fact_observation(entity: GraphEntity, relation: str, target: str, context: str) -> None:
    snippet = f"事实证据({relation}): {_pretty_entity_name(target)}"
    if context:
        snippet += f"；证据: {context}"
    if snippet not in entity.observations:
        entity.observations.append(snippet)


def _fact_retry_prompt(prompt: str, reason: str) -> str:
    return (
        f"{prompt}\n\n"
        "The previous response was unusable because: "
        f"{reason}.\n"
        "Retry the same fact extraction task with stricter formatting:\n"
        "- Return ONLY valid JSON.\n"
        "- Keep each context between 10 and 60 Chinese characters.\n"
        "- Keep object under 30 characters.\n"
        "- Subject must resolve to a provided glossary term; omit unsupported subjects.\n"
        "- Use existing glossary terms as entity objects. Keep other objects as literal evidence, "
        "except an explicit contact endpoint written as label:value.\n"
        "- If one object contains multiple reusable concepts, split them into separate facts.\n"
        "- Do not include markdown, explanations, comments, or trailing commas.\n"
        "- If no supported facts exist, return {\"facts\": []}.\n"
        'Schema: {"facts":[{"subject":"...","predicate":"provides","object":"...",'
        '"confidence":"high","context":"...","category":"capability"}]}\n'
    )


def _call_fact_llm(llm: LLMClient, prompt: str, source_file: str) -> tuple[list[GraphEdge], dict]:
    attempts = [
        ("initial", prompt, 0),
        ("transient empty retry", prompt, 5),
        ("strict JSON retry", _fact_retry_prompt(prompt, "previous response was empty or invalid JSON"), 15),
    ]
    last_error: Exception | None = None
    last_resp = None

    for label, user_prompt, delay_s in attempts:
        if delay_s:
            print(f"({label}, wait {delay_s}s) ", end="", flush=True)
            time.sleep(delay_s)
        retry_max = 16384 if label == "strict JSON retry" else 8192
        resp = llm.chat(
            system=SYSTEM_PROMPT,
            user=user_prompt,
            max_tokens=retry_max,
            reasoning_effort=get_reasoning_effort("FACT", "none"),
        )
        last_resp = resp
        if not resp.content.strip():
            details = [f"{label} returned empty content"]
            if resp.finish_reason:
                details.append(f"finish_reason={resp.finish_reason}")
            if resp.reasoning_content:
                details.append(f"reasoning_chars={len(resp.reasoning_content)}")
            last_error = ValueError("; ".join(details))
            continue
        try:
            edges = parse_llm_facts(resp.content, source_file=source_file)
            usage = {
                "input_tokens": resp.input_tokens,
                "output_tokens": resp.output_tokens,
                "total_tokens": resp.total_tokens,
                "model": resp.model,
                "latency_ms": resp.latency_ms,
                "finish_reason": resp.finish_reason,
            }
            # If response was truncated but yielded partial results, warn.
            if resp.finish_reason == "length":
                print(f"(truncated, {len(edges)} facts recovered) ", end="", flush=True)
            return edges, usage
        except Exception as error:
            # If JSON parsing failed due to truncation, retry with larger budget.
            if resp.finish_reason == "length" and label == "initial":
                print("(truncated JSON, retry 16K) ", end="", flush=True)
                continue
            last_error = error

    if last_resp is not None:
        raise RuntimeError(
            f"LLM returned unusable fact JSON after {len(attempts)} attempts: {last_error}; "
            f"last_content_len={len(last_resp.content or '')}; "
            f"last_total_tokens={last_resp.total_tokens}; "
            f"last_latency_ms={last_resp.latency_ms}; "
            f"last_finish_reason={last_resp.finish_reason or 'unknown'}; "
            f"last_reasoning_chars={len(last_resp.reasoning_content or '')}"
        )
    raise RuntimeError(f"LLM fact extraction failed before response: {last_error}")


def _execute_fact_job(
    llm: LLMClient,
    job: dict,
    entities: list[GraphEntity],
    prompts_dir: Path,
    resume: bool,
    force: bool,
    depth: int = 0,
) -> tuple[list[GraphEdge], dict]:
    sf = _safe_name(job["source_file"])
    cached = prompts_dir / f"{sf}.fact.response.json"
    prompt_path = prompts_dir / f"{sf}.fact.prompt.md"
    prompt_path.write_text(f"{SYSTEM_PROMPT}\n\n---\n\n{job['prompt_text']}", encoding="utf-8")

    if resume and not force and cached.exists():
        wrapper = json.loads(cached.read_text(encoding="utf-8"))
        edges = [GraphEdge(**e) for e in wrapper.get("edges", [])]
        return edges, wrapper.get("_usage", {})

    try:
        edges, usage = _call_fact_llm(
            llm,
            job["prompt_text"],
            job.get("base_source") or _base_source_name(job["source_file"]),
        )
        cached.write_text(json.dumps({
            "edges": [e.to_dict() for e in edges],
            "_usage": usage,
        }, ensure_ascii=False, indent=2), encoding="utf-8")
        return edges, usage
    except Exception as error:
        doc_text = job.get("doc_text", "")
        if depth < 3 and len(doc_text) > 800:
            sub_max = max(500, len(doc_text) // 2)
            subchunks = _split_text(doc_text, sub_max)
            if len(subchunks) > 1:
                print(f"(split retry {len(subchunks)}) ", end="", flush=True)
                all_edges: list[GraphEdge] = []
                usage_total = {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0, "latency_ms": 0}
                for idx, chunk in enumerate(subchunks, start=1):
                    sub_source = f"{job['source_file']} [subpart {idx}]"
                    subjob = _build_job_for_chunk(
                        sub_source,
                        job.get("base_source") or _base_source_name(job["source_file"]),
                        chunk,
                        entities,
                    )
                    sub_edges, sub_usage = _execute_fact_job(
                        llm, subjob, entities, prompts_dir, resume, force, depth + 1
                    )
                    all_edges.extend(sub_edges)
                    for key in ("input_tokens", "output_tokens", "total_tokens", "latency_ms"):
                        usage_total[key] += int(sub_usage.get(key, 0) or 0)
                return all_edges, usage_total

        raw = ""
        (prompts_dir / f"{sf}.fact.raw_error.txt").write_text(
            f"Error: {error}\n\n_raw_content:\n{raw}", encoding="utf-8"
        )
        raise


def process_facts(
    client_dir: str,
    execute: bool = False,
    max_chars: int | None = None,
    model: str | None = None,
    resume: bool = False,
    force: bool = False,
    derive_only: bool = False,
    max_docs: int | None = None,
) -> dict:
    """Phase 2b pipeline: Fact Card Extraction."""
    t0 = time.time()
    client_path = Path(client_dir)
    chunks_dir = client_path / "knowledge" / "chunks"
    prompts_dir = chunks_dir / "facts"
    text_sections_path = chunks_dir / "text_sections.json"

    if not text_sections_path.exists():
        raise FileNotFoundError(f"text_sections.json not found: {text_sections_path}")

    print("=" * 60)
    print(f"Fact Extraction — {client_path.name}")
    print("=" * 60)

    # Step 0: Load or init graph
    # A forced facts run is a fresh materialization from the current term pool.
    # Otherwise stale fact-created nodes would survive even after terms changed.
    graph = None if force else load_graph(client_dir)
    if graph:
        print(f"\n[0] Loaded graph: {len(graph.entities)} entities, {len(graph.edges)} edges")
    else:
        print(f"\n[0] Importing from term_glossary.json...")
        graph = import_from_glossary(client_dir)
        if graph:
            print(f"  → {len(graph.entities)} entities, {len(graph.edges)} edges")
        else:
            graph = KnowledgeGraph()
            print("  (no existing knowledge artifacts — starting fresh)")

    # Build entities reference text
    entity_lines = []
    for e in graph.entities:
        obs = (e.observations[0][:100] if e.observations else "")
        entity_lines.append(f"  - {e.name} — [{e.type}] {obs}")
    entities_text = "\n".join(entity_lines) if entity_lines else "(no terms yet)"

    if derive_only:
        save_graph(graph, client_dir)
        print("\nGraph saved. term_glossary.json was preserved as the terms-stage entity pool.")
        return {"derived": True}

    # Step 1: Build prompts
    print(f"\n[1/4] Building prompts...")
    if max_chars is None:
        max_chars = int(os.environ.get("DOC2GEO_FACT_MAX_CHARS", "4000"))
    overlap_chars = int(os.environ.get("DOC2GEO_FACT_OVERLAP_CHARS", "80"))
    jobs = build_fact_prompts(
        str(text_sections_path),
        graph.entities,
        max_chars=max_chars,
        overlap_chars=overlap_chars,
    )
    if max_docs:
        jobs = jobs[:max_docs]

    prompts_dir.mkdir(parents=True, exist_ok=True)
    for job in jobs:
        path = prompts_dir / f"{_safe_name(job['source_file'])}.fact.prompt.md"
        path.write_text(f"{SYSTEM_PROMPT}\n\n---\n\n{job['prompt_text']}", encoding="utf-8")

    print(f"  {len(jobs)} prompt(s)")
    for j in jobs:
        print(f"    {j['char_count']:>6,} chars | {j.get('entity_count', 0):>3} terms | {j['source_file']}")

    if not execute:
        print(f"\n[2/4] Skipped (use --execute)")
        return {"client": client_path.name, "prompts": len(jobs), "executed": False}

    # Step 2: Execute via LLM API
    print(f"\n[2/4] Executing via API (model: {model or 'default'})...")
    llm = LLMClient(model=model)
    all_edges: list[GraphEdge] = []
    failed_jobs: list[str] = []
    tok_in, tok_out = 0, 0

    for i, job in enumerate(jobs):
        print(f"  [{i+1}/{len(jobs)}] {job['source_file']} ...", end=" ", flush=True)
        try:
            edges, usage = _execute_fact_job(
                llm, job, graph.entities, prompts_dir, resume, force
            )
            all_edges.extend(edges)
            tok_in += int(usage.get("input_tokens", 0) or 0)
            tok_out += int(usage.get("output_tokens", 0) or 0)
            total_tokens = int(usage.get("total_tokens", 0) or 0)
            latency_ms = int(usage.get("latency_ms", 0) or 0)
            cached_label = " cached" if total_tokens == 0 else ""
            print(f"{len(edges)} facts{cached_label} ({total_tokens} tok, {latency_ms}ms)")
        except Exception as e:
            print(f"FAILED: {e}")
            failed_jobs.append(f"{job['source_file']}: {e}")

    print(f"\n  Raw edges: {len(all_edges)}")
    if failed_jobs:
        raise RuntimeError(
            f"{len(failed_jobs)} fact-extraction LLM task(s) failed; "
            "fact extraction is incomplete.\n"
            + "\n".join(failed_jobs)
        )

    # Step 3: Dedup
    print(f"\n[3/4] Deduplicating...")
    deduped = dedup_edges(all_edges)
    print(f"  {len(all_edges)} -> {len(deduped)}")

    entity_index = _build_entity_resolution_index(graph)
    entity_by_id = {e.id: e for e in graph.entities}
    expanded = _expand_list_like_fact_edges(deduped, entity_index, entity_by_id)
    if len(expanded) != len(deduped):
        print(f"  [INFO] expanded list-like fact objects: {len(deduped)} -> {len(expanded)}")
    deduped = dedup_edges(expanded)

    # Step 4: Merge and save
    print(f"\n[4/4] Merging into graph...")
    created_entities = 0
    skipped_text_objects = 0
    skipped_unresolved_sources = 0
    for e in deduped:
        source_id, source_created = _resolve_fact_entity(
            graph,
            e.source,
            entity_index,
            entity_by_id,
        )
        if not source_id:
            skipped_unresolved_sources += 1
            continue

        target_id, target_created = _resolve_fact_entity(
            graph,
            e.target,
            entity_index,
            entity_by_id,
            allow_contact_creation=True,
        )
        if not target_id:
            skipped_text_objects += 1
            src_entity = entity_by_id.get(source_id)
            if src_entity:
                _append_fact_observation(src_entity, e.relation, e.target, e.context)
            continue

        if source_id == target_id:
            continue

        if source_created:
            created_entities += 1
            print(f"  + auto-create entity: {source_id}")
        if target_created:
            created_entities += 1
            print(f"  + auto-create entity: {target_id}")

        e.source = source_id
        e.target = target_id
        e.id = _edge_id(source_id, e.relation, target_id)
        graph.add_edge(e)

    contact_edges_added = _add_deterministic_contact_edges(
        graph,
        jobs,
        entity_index,
        entity_by_id,
    )
    if contact_edges_added:
        print(f"  [INFO] added {contact_edges_added} deterministic contact edge(s)")

    sources = set(graph.source_docs)
    sources.update(_base_source_name(j["source_file"]) for j in jobs)
    graph.source_docs = sorted(sources)
    try:
        save_graph(graph, client_dir)
    except Exception as e:
        fallback = tempfile.mktemp(suffix="_knowledge_graph_fallback.json")
        with open(fallback, "w", encoding="utf-8") as f:
            json.dump(graph.to_dict(), f, ensure_ascii=False, indent=2)
        print(f"\n[CRITICAL] Failed to save graph: {e}")
        print(f"[CRITICAL] Emergency backup written to: {fallback}")
        raise

    elapsed = time.time() - t0
    cost_cny = (tok_in / 1_000_000 * 1.0) + (tok_out / 1_000_000 * 4.0)

    if skipped_text_objects:
        print(f"  [INFO] {skipped_text_objects} literal fact object(s) stored as observations")
    if skipped_unresolved_sources:
        print(f"  [INFO] {skipped_unresolved_sources} fact row(s) skipped due to unresolved source entity")
    if created_entities:
        print(f"  [INFO] {created_entities} new entity(ies) materialized from fact objects")
    print(f"\n  Graph: {len(graph.entities)} entities, {len(graph.edges)} edges (+{len(deduped)} new)")
    print(f"\n── Token / Cost ──")
    print(f"  Input:  {tok_in:>8,}")
    print(f"  Output: {tok_out:>8,}")
    print(f"  Total:  {tok_in + tok_out:>8,}")
    print(f"  Cost:   ¥{cost_cny:.2f}  (DeepSeek Flash ¥1/¥4 per M)")
    print(f"  Time:   {elapsed:.0f}s")
    print(f"\nDone. → knowledge_graph.json")

    return {
        "client": client_path.name,
        "prompts": len(jobs),
        "new_edges": len(deduped),
        "contact_edges": contact_edges_added,
        "total_edges": len(graph.edges),
        "total_entities": len(graph.entities),
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "cost_cny": cost_cny,
    }


def main():
    import argparse
    p = argparse.ArgumentParser(description="Fact extraction orchestrator")
    p.add_argument("--client-dir", required=True)
    p.add_argument("--execute", action="store_true")
    p.add_argument("--resume", action="store_true")
    p.add_argument("--force", action="store_true", help="Ignore cached LLM responses")
    p.add_argument("--derive", action="store_true", help="Regenerate derived views only")
    p.add_argument(
        "--max-chars",
        type=int,
        default=int(os.environ.get("DOC2GEO_FACT_MAX_CHARS", "5000")),
        help="Max document characters per fact-extraction prompt",
    )
    p.add_argument("--model", default=None)
    p.add_argument("--max-docs", type=int, default=None, help="Limit for testing")
    args = p.parse_args()

    result = process_facts(
        client_dir=args.client_dir,
        execute=args.execute,
        max_chars=args.max_chars,
        model=args.model,
        resume=args.resume,
        force=args.force,
        derive_only=args.derive,
        max_docs=args.max_docs,
    )
    if isinstance(result, dict) and "error" in result:
        print(f"Error: {result['error']}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

"""Concept relation extraction orchestrator — Phase 2c pipeline.

Architecture (mode b: direct LLM API, no subprocess):
  build_prompts() -> execute -> parse -> dedup -> merge -> save

Usage:
  # Test: run 1 doc
  python -m ingest.relation_extraction.orchestrator \
    --client-dir clients/baishan --execute --max-docs 1

  # Full run with resume
  python -m ingest.relation_extraction.orchestrator \
    --client-dir clients/baishan --execute --resume
"""

from __future__ import annotations

import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path

from ingest.llm import LLMClient
from ingest.llm.client import get_reasoning_effort
from ingest.extraction_input import extraction_sections_path
from ingest.section_text import (
    section_body_blocks,
    section_heading_line,
)
from ingest.fact_extraction.models import (
    GraphEdge,
    GraphEntity,
    KnowledgeGraph,
    CONCEPT_RELATIONS,
)
from ingest.fact_extraction.service import (
    dedup_edges,
    load_graph,
    save_graph,
)
from ingest.relation_extraction.service import parse_concept_relations
from ingest.entity_resolution import aliases_from_observations, normalize_entity_key


def _build_system_prompt() -> str:
    rel_lines = "\n".join(
        f"- {k:15s} — {v}"
        for k, v in CONCEPT_RELATIONS.items()
    )
    return (
        "You are a knowledge graph relation extraction expert. Extract semantic "
        "relationships between known glossary terms from the document.\n\n"
        "Use these relation types:\n"
        f"{rel_lines}\n\n"
        "Rules:\n"
        "1. BOTH subject AND object MUST exactly match a term from the provided list\n"
        "2. If a term name appears in the text but is NOT in the glossary list, skip it\n"
        "3. confidence: high = explicitly stated, medium = clearly implied, low = inferred\n"
        "4. context: quote the exact sentence(s) supporting this relation (Chinese, 10-100 chars)\n"
        "5. Only extract relations with clear supporting text — don't invent\n"
        "6. A dated statement, timeline item, sequential log, or table row may mention multiple terms "
        "without asserting a relationship between them. Never infer depends_on, part_of, is_a, or any "
        "other relation from co-occurrence in such a record. Extract only when the same evidence explicitly "
        "states the relation.\n"
        "7. Prioritize non-obvious relations that add knowledge beyond term definitions\n\n"
        "Return ONLY valid JSON. No explanations, no markdown fences, no preamble — "
        'start directly with {"relations":\n'
        '{"relations": [\n'
        '  {"subject": "term_A", "relation": "depends_on", "object": "term_B",\n'
        '   "confidence": "high", "context": "原文证据..."}\n]}'
    )


SYSTEM_PROMPT = _build_system_prompt()

_TEMPORAL_MARKER_RE = re.compile(
    r"(?<!\d)(?:19|20)\d{2}"
    r"(?:\s*(?:年|[./-])\s*\d{1,2}"
    r"(?:\s*(?:月|[./-])\s*\d{1,2}(?:日)?)?)?"
    r"(?!\d)|\bQ[1-4]\b",
    re.IGNORECASE,
)
_RELATION_EVIDENCE_CUES: dict[str, re.Pattern] = {
    "is_a": re.compile(r"(?:是|属于|一种|类别|类型|为)"),
    "part_of": re.compile(r"(?:组成|构成|部件|部分|包含|由.+组成)"),
    "depends_on": re.compile(r"(?:依赖|依靠|前提|需要|基于)"),
    "enhances": re.compile(r"(?:提升|增强|改善|优化)"),
    "competes_with": re.compile(r"(?:竞品|竞争|对标)"),
    "synonym_of": re.compile(r"(?:又称|也称|简称|别名|即)"),
}


def _is_temporal_cooccurrence_relation(edge: GraphEdge) -> bool:
    context = str(edge.context or "")
    if not _TEMPORAL_MARKER_RE.search(context):
        return False
    cue = _RELATION_EVIDENCE_CUES.get(edge.relation)
    return bool(cue and not cue.search(context))


def build_relation_prompts(
    text_sections_path: str,
    entities: list[GraphEntity],
    max_chars: int = 1000,
    overlap_chars: int = 80,
    exclude: set[str] | None = None,
    llm: "LLMClient | None" = None,
) -> list[dict]:
    """Build relation extraction prompts from parsed sections + entities."""
    with open(text_sections_path, encoding="utf-8") as f:
        sections = json.load(f)

    doc_map: dict[str, list[dict]] = {}
    for sec in sections:
        sf = sec.get("source_file", "unknown")
        doc_map.setdefault(sf, []).append(sec)
    if exclude:
        doc_map = {k: v for k, v in doc_map.items() if k not in exclude}

    jobs = []
    for source_file, secs in doc_map.items():
        doc_chunks = _build_doc_chunks(secs, max_chars, overlap_chars, llm, source_file)
        total_parts = len(doc_chunks)
        for i, chunk in enumerate(doc_chunks, start=1):
            matched = _matching_entities_for_chunk(entities, chunk)
            if len(matched) < 2:
                continue

            sf = f"{source_file} [part {i}]" if total_parts > 1 else source_file
            entities_text = _entities_text(matched)
            jobs.append({
                "source_file": sf,
                "prompt_text": _make_user_prompt(sf, entities_text, chunk),
                "doc_text": chunk,
                "char_count": len(chunk),
                "entity_count": len(matched),
            })

    return [j for j in jobs if j["char_count"] > 0]


def _detect_recurring_headings(secs: list[dict]) -> set[str]:
    """找出重复出现的 heading（如"产品参数"、"产品简介"）。

    这些标题在不同产品/章节下反复出现，本身不携带主题信息。
    出现 >= 2 次的 heading 视为子标题，不作为主题边界。
    """
    counts: dict[str, int] = {}
    for sec in secs:
        h = (sec.get("heading", "") or "").strip()
        if h:
            counts[h] = counts.get(h, 0) + 1
    return {h for h, c in counts.items() if c >= 2}


_NON_HEADING_RE = re.compile(r'^[*\\]|^单位[:：]|^mm$', re.IGNORECASE)


def _is_real_heading(heading: str) -> bool:
    """过滤被解析器误判为标题的非标题文本（如 \\*单位:mm）。"""
    if not heading or len(heading.strip()) <= 1:
        return False
    return not _NON_HEADING_RE.match(heading.strip())


def _has_content(sec: dict) -> bool:
    """section 是否有实际内容（段落或表格）。"""
    if sec.get("paragraphs"):
        return True
    tables = sec.get("tables") or []
    return any(t.get("rows") for t in tables)


_heading_analysis_cache: dict[str, list[dict]] = {}


def _llm_classify_topic_headings(
    secs: list[dict],
    source_file: str,
    llm: "LLMClient | None" = None,
) -> list[dict] | None:
    """用 LLM 分析文档标题的层级归属关系。

    返回主题→子标题映射列表，每项形如：
        {"topic": "产品A", "subheadings": ["产品参数", "技术特点"]}

    返回 None 表示 LLM 不可用或调用失败，应回退到规则模式。
    """
    if llm is None:
        return None

    cache_key = source_file
    if cache_key in _heading_analysis_cache:
        return _heading_analysis_cache[cache_key]

    heading_lines: list[str] = []
    for i, sec in enumerate(secs, 1):
        heading = (sec.get("heading", "") or "").strip()
        if not heading or not _is_real_heading(heading):
            continue
        n_para = len(sec.get("paragraphs", []))
        tables = sec.get("tables") or []
        n_table_rows = sum(len(t.get("rows", [])) for t in tables)
        heading_lines.append(f"{i}. {heading} ({n_para}段落, {n_table_rows}表格行)")

    if not heading_lines:
        return None

    heading_list = "\n".join(heading_lines)

    system = (
        "你是文档结构分析专家。给定文档的所有标题列表（按出现顺序），"
        "分析标题之间的层级归属关系。\n\n"
        "主题标题：产品名称、公司名称、章节主标题——标题本身携带主题信息，"
        "其下方的子标题都属于该主题，直到出现下一个主题标题。\n"
        "子标题：产品参数、技术特点、产品简介等——对主题某方面的描述，"
        "可能在不同主题下重复出现。\n\n"
        "关键规则：\n"
        "- 大多数文档的标题只有少数几个是真正的主题标题，其余都是子标题。\n"
        "- 带层级编号的标题（如 3.1、3.2、5.1）通常是子标题，其上级（如 三、）才是主题标题。\n"
        "- 产品名称（如 E101一体式电涡流传感器）是主题标题，其下的\"产品参数\"\"技术特点\"是子标题。\n"
        "- 如果一个标题下方紧跟的内容是对该标题某方面的描述，那它是子标题。\n"
        "- 不要把所有标题都判定为主题标题。如果所有标题都是主题标题，说明分析失败。\n\n"
        "请将每个主题标题及其下属的子标题组织成映射关系。"
        "如果一个标题是主题标题但下方没有子标题，subheadings 为空数组。\n\n"
        "返回JSON：\n"
        '{"heading_groups": [\n'
        '  {"topic": "主题标题1", "subheadings": ["子标题1", "子标题2"]},\n'
        '  {"topic": "主题标题2", "subheadings": ["子标题1"]}\n'
        "]}\n"
        "只返回JSON，不要其他文字。"
    )

    user = f"文档标题列表：\n{heading_list}"

    try:
        resp = llm.chat(
            system, user,
            temperature=0.0,
            max_tokens=4096,
            reasoning_effort="none",
        )
        text = resp.content.strip()
        start = text.find("{")
        end = text.rfind("}") + 1
        if start >= 0 and end > start:
            data = json.loads(text[start:end])
            raw_groups = data.get("heading_groups", [])
            if not isinstance(raw_groups, list):
                return None
            result: list[dict] = []
            for grp in raw_groups:
                topic = str(grp.get("topic", "")).strip()
                if not topic:
                    continue
                subs = [
                    str(s).strip()
                    for s in grp.get("subheadings", [])
                    if str(s).strip()
                ]
                result.append({"topic": topic, "subheadings": subs})
            if result:
                _heading_analysis_cache[cache_key] = result
                topics_str = ", ".join(g["topic"] for g in result)
                print(f"  [标题分析] LLM识别 {len(result)} 个主题标题: {topics_str}")
                return result
    except Exception as e:
        print(f"  [标题分析] LLM分析失败({e})，回退到规则模式")

    return None


def _analyze_heading_structure(
    secs: list[dict],
    llm: "LLMClient | None" = None,
    source_file: str = "",
) -> list[tuple[str | None, list[dict]]]:
    """先整体扫描全文标题，按逻辑分组。

    返回 [(topic, [sections]), ...]，每个 group 共享同一个主题。

    优先使用 LLM 返回的归属映射进行分组；LLM 不可用时回退到规则：
    1. 出现>=2次的 heading 是子标题（如"产品参数"），不作为主题边界
    2. 没有内容的非子标题 heading 是主题边界（如"E202通用型电涡流传感器"）
    3. 有内容的 heading 即使只出现一次也不作为主题边界——它是子章节
    4. 过滤非标题文本（如 \\*单位:mm）
    """
    recurring = _detect_recurring_headings(secs)
    llm_groups = _llm_classify_topic_headings(secs, source_file, llm)

    if llm_groups is not None:
        return _group_by_llm_mapping(secs, llm_groups)

    # 规则回退
    groups: list[tuple[str | None, list[dict]]] = []
    current_topic: str | None = None
    current_group: list[dict] = []

    for sec in secs:
        heading = (sec.get("heading", "") or "").strip()
        has_content = _has_content(sec)
        is_topic = (
            heading
            and _is_real_heading(heading)
            and heading not in recurring
            and not has_content
        )

        if is_topic:
            if current_group:
                groups.append((current_topic, current_group))
            current_topic = heading
            current_group = [sec]
        else:
            current_group.append(sec)

    if current_group:
        groups.append((current_topic, current_group))

    return groups


def _group_by_llm_mapping(
    secs: list[dict],
    llm_groups: list[dict],
) -> list[tuple[str | None, list[dict]]]:
    """根据 LLM 返回的主题→子标题归属映射对 sections 分组。

    核心策略：以主题标题为锚点顺序分组。遇到主题标题时切换当前主题，
    其后的所有子标题（包括重复的"产品参数"等）都归入当前主题。
    这天然解决了不同产品下同名子标题的归属问题。

    sub_to_topic 映射仅用于一种边缘场景：子标题出现在任何主题标题之前
    （孤儿子标题），此时通过映射尝试归属到正确的主题。
    """
    topic_set: set[str] = set()
    sub_to_topic: dict[str, str] = {}
    for grp in llm_groups:
        topic = grp["topic"]
        topic_set.add(topic)
        for sub in grp.get("subheadings", []):
            if sub not in sub_to_topic:
                sub_to_topic[sub] = topic

    groups: list[tuple[str | None, list[dict]]] = []
    current_topic: str | None = None
    current_group: list[dict] = []

    for sec in secs:
        heading = (sec.get("heading", "") or "").strip()

        if heading in topic_set:
            if current_group:
                groups.append((current_topic, current_group))
            current_topic = heading
            current_group = [sec]
        elif current_topic is None and heading in sub_to_topic:
            current_topic = sub_to_topic[heading]
            current_group.append(sec)
        else:
            current_group.append(sec)

    if current_group:
        groups.append((current_topic, current_group))

    return groups


def _build_doc_chunks(
    secs: list[dict],
    max_chars: int,
    overlap_chars: int = 80,
    llm: "LLMClient | None" = None,
    source_file: str = "",
) -> list[str]:
    """先解析全文标题结构，再按分组构建 chunk。

    两阶段：
    1. _analyze_heading_structure: 整体扫描标题，按主题分组（LLM 或规则）
    2. 按 group 渲染：子标题带上 [上下文: {主题}]，按段落累积
    """
    groups = _analyze_heading_structure(secs, llm, source_file)
    chunks: list[str] = []
    current = ""

    for topic, group_secs in groups:
        for sec in group_secs:
            if not _has_content(sec):
                continue

            rendered = _render_section(sec).strip()
            if not rendered:
                continue

            heading = (sec.get("heading", "") or "").strip()
            if topic and heading != topic:
                rendered = f"[上下文: {topic}]\n{rendered}"

            if len(rendered) <= max_chars:
                pieces = [rendered]
            else:
                pieces = _section_chunks(sec, max_chars, overlap_chars)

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


def _section_paragraphs(sec: dict) -> list[str]:
    return section_body_blocks(sec)


def _render_section(sec: dict) -> str:
    body = "\n".join(section_body_blocks(sec))
    if not body:
        return ""
    return f"{_section_heading_line(sec)}\n{body}"


def _section_heading_line(sec: dict) -> str:
    return section_heading_line(sec)


def _with_heading(sec: dict, body: str) -> str:
    body = body.strip()
    if not body:
        return ""
    return f"{_section_heading_line(sec)}\n{body}"


def _section_chunks(sec: dict, max_chars: int, overlap_chars: int = 80) -> list[str]:
    section_text = _render_section(sec).strip()
    if not section_text:
        return []
    if len(section_text) <= max_chars:
        return [section_text]

    body_chunks = []
    current = ""
    for paragraph in _section_paragraphs(sec):
        candidate = f"{current}\n{paragraph}".strip() if current else paragraph
        if current and len(_with_heading(sec, candidate)) > max_chars:
            body_chunks.append(current)
            current = ""

        if len(_with_heading(sec, paragraph)) <= max_chars:
            current = f"{current}\n{paragraph}".strip() if current else paragraph
            continue

        budget = max_chars - len(_section_heading_line(sec)) - 1
        for sentence_chunk in _split_text(paragraph, budget):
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
        for sentence in re.split(r'(?<=[。！？；.!?;•])\s*', line):
            sentence = sentence.strip()
            if not sentence:
                continue
            if len(sentence) <= max_chars:
                units.append(sentence)
            else:
                for i in range(0, len(sentence), max_chars):
                    units.append(sentence[i:i + max_chars])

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


def _matching_entities_for_chunk(entities: list[GraphEntity], doc_text: str) -> list[GraphEntity]:
    text_key = normalize_entity_key(doc_text)
    matches = []
    seen = set()
    for entity in entities:
        if entity.type == "event":
            continue
        names = [entity.name.strip(), *aliases_from_observations(entity.observations)]
        if not any(
            (name_key := normalize_entity_key(name)) and name_key in text_key
            for name in names
        ):
            continue
        if entity.id in seen:
            continue
        seen.add(entity.id)
        matches.append(entity)
    return matches


def _entities_text(entities: list[GraphEntity]) -> str:
    lines = []
    for entity in entities:
        obs = (entity.observations[0][:100] if entity.observations else "")
        aliases = aliases_from_observations(entity.observations)
        alias_text = f" aliases={','.join(sorted(aliases))}" if aliases else ""
        lines.append(f"  - {entity.name} — [{entity.type}]{alias_text} {obs}")
    return "\n".join(lines)


def _make_user_prompt(source_file: str, entities_text: str, doc_text: str) -> str:
    return (
        f"Document: {source_file}\n\n"
        "Known glossary terms (extract relations ONLY between these):\n"
        f"{entities_text}\n\n"
        f"---BEGIN DOCUMENT---\n{doc_text}\n---END DOCUMENT---\n\n"
        "Extract concept relations. Return ONLY valid JSON per the schema."
    )


def _relation_retry_prompt(prompt: str, reason: str) -> str:
    return (
        f"{prompt}\n\n"
        "The previous response was unusable because: "
        f"{reason}.\n"
        "Retry with stricter formatting:\n"
        "- Return ONLY valid JSON.\n"
        "- Use only the listed glossary terms as subject and object.\n"
        "- Include only relations directly supported by the document text.\n"
        "- Never infer a relation from terms that only co-occur in a dated record or chronological list.\n"
        "- If no relation is supported, return {\"relations\": []}.\n"
        "- Do not include markdown, comments, or trailing commas.\n"
        'Schema: {"relations":[{"subject":"...","relation":"uses","object":"...",'
        '"confidence":"high","context":"..."}]}\n'
    )


def _safe_name(source_file: str) -> str:
    return (source_file.replace(" ", "_").replace("/", "_")
            .replace(".", "_").replace("[", "").replace("]", ""))


def _call_relation_llm(llm: LLMClient, job: dict, entities: list[GraphEntity]) -> tuple[list[GraphEdge], dict]:
    attempts = [
        ("initial", job["prompt_text"]),
        ("format retry", _relation_retry_prompt(job["prompt_text"], "empty or invalid JSON response")),
    ]
    last_error: Exception | None = None
    last_resp = None

    for label, prompt in attempts:
        resp = llm.chat(
            system=SYSTEM_PROMPT,
            user=prompt,
            max_tokens=8192,
            reasoning_effort=get_reasoning_effort("RELATION", "none"),
        )
        last_resp = resp
        if not resp.content.strip():
            last_error = ValueError(f"{label} returned empty content")
            time.sleep(2)
            continue
        try:
            edges = parse_concept_relations(
                resp.content,
                source_file=job["source_file"],
                entities=entities,
            )
            usage = {
                "input_tokens": resp.input_tokens,
                "output_tokens": resp.output_tokens,
                "total_tokens": resp.total_tokens,
                "model": resp.model,
                "latency_ms": resp.latency_ms,
                "finish_reason": resp.finish_reason,
            }
            return edges, usage
        except Exception as error:
            last_error = error
            time.sleep(2)

    if last_resp is not None:
        raise RuntimeError(
            f"LLM returned unusable relation JSON after {len(attempts)} attempts: {last_error}; "
            f"last_content_len={len(last_resp.content or '')}; "
            f"last_total_tokens={last_resp.total_tokens}; "
            f"last_latency_ms={last_resp.latency_ms}"
        )
    raise RuntimeError(f"LLM relation extraction failed before response: {last_error}")


def _execute_relation_job(
    llm: LLMClient,
    job: dict,
    entities: list[GraphEntity],
    prompts_dir: Path,
    resume: bool,
    force: bool,
    depth: int = 0,
) -> tuple[list[GraphEdge], dict]:
    sf = _safe_name(job["source_file"])
    cached = prompts_dir / f"{sf}.relation.response.json"
    prompt_path = prompts_dir / f"{sf}.relation.prompt.md"
    prompt_path.write_text(f"{SYSTEM_PROMPT}\n\n---\n\n{job['prompt_text']}", encoding="utf-8")

    if resume and not force and cached.exists():
        wrapper = json.loads(cached.read_text(encoding="utf-8"))
        edges = [GraphEdge(**e) for e in wrapper.get("edges", [])]
        return edges, wrapper.get("_usage", {})

    try:
        edges, usage = _call_relation_llm(llm, job, entities)
        cached.write_text(json.dumps({
            "edges": [e.to_dict() for e in edges],
            "_usage": usage,
        }, ensure_ascii=False, indent=2), encoding="utf-8")
        return edges, usage
    except Exception as error:
        doc_text = job.get("doc_text", "")
        if depth < 3 and len(doc_text) > 80:
            sub_max = max(80, len(doc_text) // 2)
            subchunks = _split_text(doc_text, sub_max)
            subjobs = []
            for idx, chunk in enumerate(subchunks, start=1):
                matched = _matching_entities_for_chunk(entities, chunk)
                if len(matched) < 2:
                    continue
                sub_source = f"{job['source_file']} [subpart {idx}]"
                subjobs.append({
                    "source_file": sub_source,
                    "prompt_text": _make_user_prompt(sub_source, _entities_text(matched), chunk),
                    "doc_text": chunk,
                    "char_count": len(chunk),
                    "entity_count": len(matched),
                })
            if subjobs:
                print(f"(split retry {len(subjobs)}) ", end="", flush=True)
                all_edges: list[GraphEdge] = []
                usage_total = {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0, "latency_ms": 0}
                for subjob in subjobs:
                    sub_edges, sub_usage = _execute_relation_job(
                        llm, subjob, entities, prompts_dir, resume, force, depth + 1
                    )
                    all_edges.extend(sub_edges)
                    for key in ("input_tokens", "output_tokens", "total_tokens", "latency_ms"):
                        usage_total[key] += int(sub_usage.get(key, 0) or 0)
                return all_edges, usage_total

        (prompts_dir / f"{sf}.relation.raw_error.txt").write_text(
            f"Error: {error}", encoding="utf-8"
        )
        raise


def process_relations(
    client_dir: str,
    execute: bool = False,
    max_chars: int | None = None,
    model: str | None = None,
    resume: bool = False,
    force: bool = False,
    derive_only: bool = False,
    max_docs: int | None = None,
) -> dict:
    """Phase 2c pipeline: Concept Relation Extraction."""
    t0 = time.time()
    client_path = Path(client_dir)
    chunks_dir = client_path / "knowledge" / "chunks"
    prompts_dir = chunks_dir / "relations"
    text_sections_path = extraction_sections_path(client_path)

    if not text_sections_path.exists():
        raise FileNotFoundError(f"extraction sections not found: {text_sections_path}")

    print("=" * 60)
    print(f"Relation Extraction — {client_path.name}")
    print("=" * 60)
    print(f"  Extraction input: {text_sections_path.name}")

    graph = load_graph(client_dir)
    if not graph or not graph.entities:
        print("\n[0] ERROR: No entities found in knowledge graph. Run Phase 2b first.")
        return {"error": "No entities in knowledge graph"}

    print(f"\n[0] Loaded graph: {len(graph.entities)} entities, {len(graph.edges)} edges")

    if derive_only:
        save_graph(graph, client_dir)
        print("Graph saved. term_glossary.json was preserved as the terms-stage entity pool.")
        return {"derived": True}

    print("\n[1/4] Building prompts...")
    if max_chars is None:
        max_chars = int(os.environ.get("DOC2GEO_RELATION_MAX_CHARS", "4000"))
    overlap_chars = int(os.environ.get("DOC2GEO_RELATION_OVERLAP_CHARS", "80"))
    llm = LLMClient(model=model)
    jobs = build_relation_prompts(
        str(text_sections_path), graph.entities,
        max_chars=max_chars, overlap_chars=overlap_chars, llm=llm,
    )
    if max_docs:
        jobs = jobs[:max_docs]

    prompts_dir.mkdir(parents=True, exist_ok=True)
    for job in jobs:
        path = prompts_dir / f"{_safe_name(job['source_file'])}.relation.prompt.md"
        path.write_text(f"{SYSTEM_PROMPT}\n\n---\n\n{job['prompt_text']}", encoding="utf-8")

    print(f"  {len(jobs)} prompt(s)")
    for j in jobs:
        print(f"    {j['char_count']:>6,} chars | {j.get('entity_count', 0):>3} entities | {j['source_file']}")

    if not execute:
        print("\n[2/4] Skipped (use --execute)")
        return {"client": client_path.name, "prompts": len(jobs), "executed": False}

    print(f"\n[2/4] Executing via API (model: {model or 'default'})...")
    all_edges: list[GraphEdge] = []
    failed_jobs: list[str] = []
    tok_in, tok_out = 0, 0

    for i, job in enumerate(jobs):
        print(f"  [{i+1}/{len(jobs)}] {job['source_file']} ...", end=" ", flush=True)
        try:
            edges, usage = _execute_relation_job(llm, job, graph.entities, prompts_dir, resume, force)
            all_edges.extend(edges)
            tok_in += int(usage.get("input_tokens", 0) or 0)
            tok_out += int(usage.get("output_tokens", 0) or 0)
            total_tokens = int(usage.get("total_tokens", 0) or 0)
            latency_ms = int(usage.get("latency_ms", 0) or 0)
            cached_label = " cached" if total_tokens == 0 else ""
            print(f"{len(edges)} relations{cached_label} ({total_tokens} tok, {latency_ms}ms)")
        except Exception as e:
            print(f"FAILED: {e}")
            failed_jobs.append(f"{job['source_file']}: {e}")

    if failed_jobs:
        raise RuntimeError(
            f"{len(failed_jobs)} relation-extraction LLM task(s) failed; "
            "relation extraction is incomplete.\n"
            + "\n".join(failed_jobs)
        )

    print(f"\n  Raw relations: {len(all_edges)}")
    print("\n[3/4] Deduplicating...")
    deduped = dedup_edges(all_edges)
    print(f"  {len(all_edges)} -> {len(deduped)}")
    temporal_filtered = [
        edge for edge in deduped
        if not _is_temporal_cooccurrence_relation(edge)
    ]
    if len(temporal_filtered) != len(deduped):
        print(f"  [INFO] dropped {len(deduped) - len(temporal_filtered)} dated co-occurrence relation(s)")
    deduped = temporal_filtered
    print("\n[4/4] Merging into graph...")
    for e in deduped:
        graph.add_edge(e)
    sources = set(graph.source_docs)
    sources.update(j["source_file"].split(" [")[0] for j in jobs)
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

    print(f"\n  Graph: {len(graph.entities)} entities, {len(graph.edges)} edges (+{len(deduped)} new)")
    print(f"\n--- Token / Cost ---")
    print(f"  Input:  {tok_in:>8,}")
    print(f"  Output: {tok_out:>8,}")
    print(f"  Total:  {tok_in + tok_out:>8,}")
    print(f"  Cost:   {cost_cny:.2f} (DeepSeek Flash 1/4 per M)")
    print(f"  Time:   {elapsed:.0f}s")
    print("Done. -> knowledge_graph.json")

    return {
        "client": client_path.name,
        "prompts": len(jobs),
        "new_edges": len(deduped),
        "total_edges": len(graph.edges),
        "total_entities": len(graph.entities),
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "cost_cny": cost_cny,
    }


def main():
    import argparse
    p = argparse.ArgumentParser(description="Concept relation extraction orchestrator")
    p.add_argument("--client-dir", required=True)
    p.add_argument("--execute", action="store_true")
    p.add_argument("--resume", action="store_true")
    p.add_argument("--force", action="store_true", help="Ignore cached LLM responses")
    p.add_argument("--derive", action="store_true", help="Regenerate derived views only")
    p.add_argument(
        "--max-chars",
        type=int,
        default=int(os.environ.get("DOC2GEO_RELATION_MAX_CHARS", "1000")),
        help="Max document characters per relation-extraction prompt",
    )
    p.add_argument("--model", default=None)
    p.add_argument("--max-docs", type=int, default=None, help="Limit for testing")
    args = p.parse_args()

    result = process_relations(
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

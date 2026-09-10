"""Conservative entity normalization shared by terms, facts, and export."""

from __future__ import annotations

import json
import os
import re
import unicodedata
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path
from typing import TYPE_CHECKING, Any

from ingest.llm.client import LLMClient, get_reasoning_effort
from ingest.section_text import section_to_text

if TYPE_CHECKING:
    from ingest.term_extraction.models import Term


_ALIAS_OBSERVATION_RE = re.compile(
    r"^(?:变体|别名|variants?|aliases?)"
    r"(?:\([^)]*\))?\s*[:：]\s*(.+)$",
    re.IGNORECASE,
)
_CONTACT_VALUE_RE = re.compile(
    r"(?:[A-Z0-9._%+\-]+@[A-Z0-9.\-]+\.[A-Z]{2,}"
    r"|(?:https?://|www\.)[^\s,;]+"
    r"|\+?\d(?:[\s().\-]*\d){5,})$",
    re.IGNORECASE,
)
_CONTACT_ENDPOINT_RE = re.compile(r"^(.{1,48}?):\s*(.+)$")
_GENERIC_SUFFIX_RE = re.compile(
    r"(?:平台|系统|产品|服务|模块|组件|协议|标准|认证|证书|"
    r"模型|算法|方法|框架|资源|通道|机制)$",
    re.IGNORECASE,
)


def normalize_entity_key(value: str) -> str:
    """Normalize harmless formatting differences without erasing meaning."""
    text = unicodedata.normalize("NFKC", str(value or "")).strip().lower()
    text = text.replace("：", ":")
    text = re.sub(r"\s*:\s*", ":", text)
    # Older fact extraction used a leading underscore when an object had a
    # space after the colon. Treat that underscore as formatting noise.
    text = re.sub(r":_+", ":", text)
    text = re.sub(r"\s+", "", text)
    text = re.sub(r"[()（）【】\[\]{}<>＜＞\"'`]", "", text)
    return text.strip("，,；;。.")


def normalize_entity_id(value: str) -> str:
    """Return a stable graph ID while keeping contact endpoints intact."""
    text = unicodedata.normalize("NFKC", str(value or "")).strip().lower()
    text = text.replace("：", ":")
    text = re.sub(r"\s*:\s*", ":", text)
    text = re.sub(r":_+", ":", text)
    text = re.sub(r"[()（）]", "_", text)
    text = re.sub(r"\s+", "_", text)
    text = re.sub(r"_+", "_", text)
    return text.strip("_") or str(value or "").strip()


def _contact_value_key(value: str) -> str:
    value = normalize_entity_key(value)
    value = value.lstrip("_")
    if "@" in value:
        return value
    if re.fullmatch(r"\+?\d(?:[\s().\-]*\d){5,}", value):
        return ("+" if value.startswith("+") else "") + re.sub(r"\D", "", value)
    return value


def _contact_identity(value: str, entity_type: str = "") -> str:
    raw = unicodedata.normalize("NFKC", str(value or "")).strip().replace("：", ":")
    match = _CONTACT_ENDPOINT_RE.fullmatch(raw)
    if not match:
        return ""
    endpoint = match.group(2).strip().rstrip("，,；;。")
    if not _CONTACT_VALUE_RE.fullmatch(endpoint):
        return ""
    return f"contact:{_contact_value_key(endpoint)}"


def _bare_contact_value_key(value: str) -> str:
    raw = unicodedata.normalize("NFKC", str(value or "")).strip()
    if "@" in raw:
        return f"contact:{_contact_value_key(raw)}"
    if re.fullmatch(r"\+?\d(?:[\s().\-]*\d){5,}", raw):
        return f"contact:{_contact_value_key(raw)}"
    if re.match(r"(?i)(?:https?://|www\.)", raw):
        return f"contact:{_contact_value_key(raw)}"
    return ""


def _endpoint_value(value: str) -> str:
    raw = unicodedata.normalize("NFKC", str(value or "")).strip().replace("：", ":")
    match = _CONTACT_ENDPOINT_RE.fullmatch(raw)
    if not match or not _CONTACT_VALUE_RE.fullmatch(match.group(2).strip()):
        return ""
    return match.group(2).strip().rstrip("，,；;。")


def _split_aliases(value: str) -> list[str]:
    return [
        item.strip()
        for item in re.split(r"[,，;；/|]+", str(value or ""))
        if item.strip()
    ]


def aliases_from_observations(observations: list[str] | None) -> set[str]:
    aliases: set[str] = set()
    for observation in observations or []:
        match = _ALIAS_OBSERVATION_RE.match(str(observation).strip())
        if match:
            aliases.update(_split_aliases(match.group(1)))
    return aliases


def build_entity_resolution_index(
    entities: list[Any],
) -> dict[str, str]:
    """Map entity names, IDs, and aliases to their canonical existing ID."""
    index: dict[str, str] = {}
    for entity in entities:
        if isinstance(entity, dict):
            entity_id = str(entity.get("id", ""))
            name = str(entity.get("name", ""))
            observations = entity.get("observations", []) or []
        else:
            entity_id = str(entity.id)
            name = str(entity.name)
            observations = entity.observations or []
        for candidate in (entity_id, name, *aliases_from_observations(observations)):
            key = normalize_entity_key(candidate)
            if key and key not in index:
                index[key] = entity_id
            endpoint_key = _contact_identity(candidate)
            if endpoint_key and endpoint_key not in index:
                index[endpoint_key] = entity_id
            bare_value_key = _bare_contact_value_key(candidate)
            if bare_value_key and bare_value_key not in index:
                index[bare_value_key] = entity_id

    return index


def resolve_entity_reference(
    value: str,
    entities: list[Any],
) -> str | None:
    index = build_entity_resolution_index(entities)
    normalized = normalize_entity_key(value)
    return (
        index.get(normalized)
        or index.get(_contact_identity(value))
        or index.get(_bare_contact_value_key(value))
    )


_OBS_SOURCE_RE = re.compile(r"；来源:\s*(.+)")
_OBS_RELATION_RE = re.compile(r"事实证据\((\w+)\):\s*(.+?)(?:；证据:|；来源:|$)")
_BASE_SOURCE_RE = re.compile(r"\s+\[(?:part|subpart)\s+\d+\]$")


def _normalize_source_file(source_file: str) -> str:
    return _BASE_SOURCE_RE.sub("", str(source_file or "")).strip()


def _source_files_from_observations(observations: list[str] | None) -> set[str]:
    """从 observations 中提取 ；来源: {文件名} 标注。"""
    files: set[str] = set()
    for obs in observations or []:
        m = _OBS_SOURCE_RE.search(str(obs))
        if m:
            files.add(_normalize_source_file(m.group(1)))
    return files


def _parse_obs_relation(obs: str) -> str | None:
    """从 observation 中提取 predicate 类型（如 has_attribute）。"""
    m = _OBS_RELATION_RE.search(str(obs))
    return m.group(1) if m else None


_OBS_CONFLICT_SYSTEM = """You are a knowledge graph observation conflict resolver.
You receive observations from old and new source files for a single merged entity.
Identify which old observations directly contradict a new observation (same attribute, different value).
Only mark an old observation as "conflict" if a new observation clearly overrides it with a different value
for the same attribute. Non-overlapping facts must be kept.
Return JSON only."""

_OBS_CONFLICT_USER = """Entity name: {name}
New files: {new_files}

Observations:
{obs_list}

Mark each old observation that conflicts with a new one.
output_schema:
{{
  "conflicts": [
    {{"index": 0, "reason": "brief reason"}}
  ]
}}"""


def _llm_resolve_observation_conflicts(
    entity_name: str,
    observations: list[str],
    new_files: set[str],
    client: LLMClient,
) -> set[int]:
    """用 LLM 判断旧 observations 中哪些与新 observations 矛盾。返回冲突的 index 集合。"""
    if not new_files or len(observations) < 2:
        return set()

    indexed: list[dict[str, Any]] = []
    for i, obs in enumerate(observations):
        src_match = _OBS_SOURCE_RE.search(obs)
        sf = _normalize_source_file(src_match.group(1)) if src_match else ""
        indexed.append({"index": i, "text": obs, "is_new": sf in new_files})

    has_new = any(item["is_new"] for item in indexed)
    has_old = any(not item["is_new"] for item in indexed)
    if not has_new or not has_old:
        return set()

    obs_list_text = "\n".join(
        f"[{i}] {'NEW' if item['is_new'] else 'OLD'}: {item['text']}"
        for i, item in enumerate(indexed)
    )
    prompt = _OBS_CONFLICT_USER.format(
        name=entity_name,
        new_files=", ".join(sorted(new_files)),
        obs_list=obs_list_text,
    )
    try:
        response = client.chat(
            system=_OBS_CONFLICT_SYSTEM,
            user=prompt,
            temperature=0.0,
            max_tokens=4096,
            reasoning_effort=get_reasoning_effort("ENTITY_RESOLUTION", "none"),
        )
        content = response.content.strip()
        start, end = content.find("{"), content.rfind("}")
        parsed = json.loads(content[start:end + 1] if start >= 0 and end > start else content)
        conflicts = parsed.get("conflicts", [])
        conflict_indices = {int(c["index"]) for c in conflicts if isinstance(c, dict) and "index" in c}
        if conflict_indices:
            print(f"  [冲突检测] 实体 '{entity_name}': 检测到 {len(conflict_indices)} 条旧 observation 与新数据矛盾，已移除:")
            for idx in sorted(conflict_indices):
                reason = ""
                for c in conflicts:
                    if isinstance(c, dict) and c.get("index") == idx:
                        reason = c.get("reason", "")
                        break
                print(f"    - 删除 [{idx}] {observations[idx][:80]}... 原因: {reason}")
        else:
            print(f"  [冲突检测] 实体 '{entity_name}': 新旧 observation 无矛盾")
        return conflict_indices
    except Exception as exc:
        print(f"  [冲突检测] 实体 '{entity_name}': LLM 判断失败({exc})，保留全部 observation")
        return set()


def _resolve_merged_observation_conflicts(
    members: list[dict[str, Any]],
    new_files: set[str] | None,
    entity_name: str = "",
    client: LLMClient | None = None,
) -> list[str]:
    """合并实体时检测跨成员的 observation 冲突。

    当两个来自不同文件的实体被判定为同一实体并合并时，
    旧实体的 observation 可能与新实体的矛盾（如旧说量程±0.2mm，新说±0.5mm）。

    优先使用 LLM 语义判断；LLM 不可用时退回到全部保留。
    """
    all_obs: list[str] = []
    for member in members:
        all_obs.extend(str(v) for v in member.get("observations", []) or [] if str(v).strip())
    all_obs = list(dict.fromkeys(all_obs))

    if not new_files or not client:
        return all_obs

    conflict_indices = _llm_resolve_observation_conflicts(entity_name, all_obs, new_files, client)
    if not conflict_indices:
        return all_obs

    return [obs for i, obs in enumerate(all_obs) if i not in conflict_indices]


@dataclass
class _Record:
    id: str
    name: str
    entity_type: str
    description: str
    aliases: set[str]
    evidence: list[str]
    source_files: set[str] = None  # type: ignore[assignment]

    def __post_init__(self):
        if self.source_files is None:
            self.source_files = set()


def _record_names(record: _Record) -> set[str]:
    return {record.name, *record.aliases}


def _type_compatible(a: str, b: str) -> bool:
    a = (a or "term").lower()
    b = (b or "term").lower()
    if "event" in {a, b}:
        # Event identity includes its evidence and time anchor; same labels in
        # different records must never be collapsed by name similarity.
        return False
    if a == b or "term" in {a, b}:
        return True
    if "contact" in {a, b}:
        return a == b
    return True


def _char_jaccard(left: str, right: str) -> float:
    chars_left = set(normalize_entity_key(left))
    chars_right = set(normalize_entity_key(right))
    if not chars_left or not chars_right:
        return 0.0
    return len(chars_left & chars_right) / len(chars_left | chars_right)


_MODEL_NUMBER_RE = re.compile(r"^[A-Za-z]{1,4}\d{2,}[A-Za-z]?$")


def _is_model_number(name: str) -> bool:
    """Check if a name looks like a product model number (e.g. E281, E302, PJ101)."""
    return bool(_MODEL_NUMBER_RE.match(name.strip()))


def _reason_contradicts_decision(reason: str, decision: str) -> bool:
    """Check if LLM's reason says entities are the same but decision says distinct/broader."""
    if decision == "same_entity":
        return False
    reason_lower = reason.lower()
    strong_signals = [
        "same product", "same entity", "same model", "same device",
        "refer to the same", "are the same", "both are the same",
        "both refer to the same",
    ]
    for signal in strong_signals:
        if signal in reason_lower:
            return True
    if "full name" in reason_lower and ("shorthand" in reason_lower or "abbreviation" in reason_lower):
        return True
    return False


def _candidate_pairs(records: list[_Record]) -> list[dict[str, Any]]:
    pairs: list[dict[str, Any]] = []
    for index, left in enumerate(records):
        left_forms = {normalize_entity_key(value) for value in _record_names(left)}
        left_forms.discard("")
        for right in records[index + 1:]:
            if not _type_compatible(left.entity_type, right.entity_type):
                continue
            right_forms = {normalize_entity_key(value) for value in _record_names(right)}
            right_forms.discard("")
            if not right_forms:
                continue
            shared = left_forms & right_forms
            contact_left = _contact_identity(left.name, left.entity_type)
            contact_right = _contact_identity(right.name, right.entity_type)
            exact_names = normalize_entity_key(left.name) == normalize_entity_key(right.name)
            if exact_names or (contact_left and contact_left == contact_right):
                pairs.append({
                    "a_id": left.id,
                    "b_id": right.id,
                    "reason": "exact-name-or-contact-value",
                    "auto": True,
                    "score": 1.0,
                })
                continue
            left_endpoint = _endpoint_value(left.name)
            right_endpoint = _endpoint_value(right.name)
            if (
                left_endpoint
                and _bare_contact_value_key(right.name) == f"contact:{_contact_value_key(left_endpoint)}"
            ) or (
                right_endpoint
                and _bare_contact_value_key(left.name) == f"contact:{_contact_value_key(right_endpoint)}"
            ):
                pairs.append({"a_id": left.id, "b_id": right.id, "reason": "contact-endpoint-value", "auto": True, "score": 1.0})
                continue
            if left.entity_type == "contact" or right.entity_type == "contact":
                continue
            if shared:
                pairs.append({
                    "a_id": left.id,
                    "b_id": right.id,
                    "reason": "explicit-alias",
                    "auto": False,
                    "score": 1.0,
                })
                continue

            name_left = normalize_entity_key(left.name)
            name_right = normalize_entity_key(right.name)
            if len(name_left) < 2 or len(name_right) < 2:
                continue
            ratio = SequenceMatcher(None, name_left, name_right).ratio()
            overlap = _char_jaccard(name_left, name_right)
            contains = name_left in name_right or name_right in name_left

            # 前缀匹配（如 "E281" 是 "E281多通道电涡流传感器" 的前缀）
            prefix_match = False
            if contains and min(len(name_left), len(name_right)) >= 2:
                shorter = name_left if len(name_left) <= len(name_right) else name_right
                longer = name_right if shorter == name_left else name_left
                if longer.startswith(shorter):
                    prefix_match = True

            shared_bigrams = {
                name_left[pos:pos + 2]
                for pos in range(len(name_left) - 1)
            } & {
                name_right[pos:pos + 2]
                for pos in range(len(name_right) - 1)
            }

            # 关键词重叠：提取有意义的词段（>=2字符）
            left_words = {name_left[i:i+3] for i in range(len(name_left) - 2)}
            right_words = {name_right[i:i+3] for i in range(len(name_right) - 2)}
            keyword_overlap = len(left_words & right_words) / max(len(left_words | right_words), 1)

            if (
                (contains and min(len(name_left), len(name_right)) >= 2)
                or prefix_match
                or ratio >= 0.60
                or (overlap >= 0.45 and len(shared_bigrams) >= 1)
                or (ratio >= 0.40 and len(shared_bigrams) >= 2)
                or keyword_overlap >= 0.40
            ):
                reason = "model-prefix" if (prefix_match and _is_model_number(
                    (left.name if len(name_left) <= len(name_right) else right.name).strip()
                )) else ("prefix-match" if prefix_match else "name-or-definition-similarity")
                pairs.append({
                    "a_id": left.id,
                    "b_id": right.id,
                    "reason": reason,
                    "auto": False,
                    "score": round(max(ratio, overlap, keyword_overlap), 4),
                })
    max_pairs = int(os.environ.get("DOC2GEO_ENTITY_RESOLUTION_MAX_CANDIDATES", "2000"))
    pairs.sort(key=lambda pair: (not pair["auto"], -pair["score"], pair["a_id"], pair["b_id"]))
    return pairs[:max(1, max_pairs)]


_REVIEW_SYSTEM = """You are a conservative entity identity reviewer for a knowledge graph.
For every pair choose exactly one decision:
- same_entity: both names refer to the same reusable entity; select one provided ID as canonical.
- broader_narrower: one is a parent/subtype, capability/resource distinction, standard/certification distinction, or otherwise related but not identical.
- distinct: different entities.

Guidelines:
- A product model shorthand (e.g. "E281") and its full name (e.g. "E281多通道电涡流传感器") are same_entity — they refer to the same product.
- A company short name and full name (e.g. "见行科技" and "安徽见行科技有限公司") are same_entity.
- A category and a specific product (e.g. "电涡流传感器" and "E281") are broader_narrower, NOT same_entity.
- A capability description and a product are distinct.
Use the descriptions and source evidence, not only string similarity. Never merge a metric/value phrase with a reusable concept.
Return JSON only."""


def _review_pairs(records: dict[str, _Record], pairs: list[dict[str, Any]], model: str | None) -> list[dict[str, Any]]:
    semantic_pairs = [pair for pair in pairs if not pair["auto"]]
    decisions = [
        {
            **pair,
            "decision": "same_entity",
            "canonical_id": _prefer_record(records[pair["a_id"]], records[pair["b_id"]]).id,
            "confidence": "high",
            "reason": "exact normalized name, endpoint, or explicit alias",
            "source": "deterministic",
        }
        for pair in pairs
        if pair["auto"]
    ]
    if not semantic_pairs:
        return decisions

    api_key = (
        os.environ.get("LLM_API_KEY")
        or os.environ.get("DEEPSEEK_API_KEY")
        or os.environ.get("ANTHROPIC_API_KEY")
        or ""
    ).strip()
    if not api_key:
        return decisions + [
            {
                **pair,
                "decision": "distinct",
                "canonical_id": "",
                "confidence": "low",
                "reason": "semantic review skipped: LLM API key is not configured",
                "source": "not_configured",
            }
            for pair in semantic_pairs
        ]
    client = LLMClient(model=model, api_key=api_key)

    batch_size = 8
    for offset in range(0, len(semantic_pairs), batch_size):
        batch = semantic_pairs[offset: offset + batch_size]
        payload = {
            "pairs": [
                {
                    "pair_id": offset + pos,
                    "a": _record_payload(records[pair["a_id"]]),
                    "b": _record_payload(records[pair["b_id"]]),
                    "candidate_signal": pair["reason"],
                }
                for pos, pair in enumerate(batch, start=1)
            ],
            "output_schema": {
                "reviews": [{
                    "pair_id": 1,
                    "decision": "same_entity|broader_narrower|distinct",
                    "canonical_id": "a or b id only when same_entity",
                    "confidence": "high|medium|low",
                    "reason": "short evidence-based reason",
                }]
            },
        }
        try:
            response = client.chat(
                system=_REVIEW_SYSTEM,
                user=json.dumps(payload, ensure_ascii=False),
                temperature=0.0,
                max_tokens=4096,
                reasoning_effort=get_reasoning_effort("ENTITY_RESOLUTION", "none"),
            )
            content = response.content.strip()
            start, end = content.find("{"), content.rfind("}")
            parsed = json.loads(content[start:end + 1] if start >= 0 and end > start else content)
            reviewed = {int(item.get("pair_id")): item for item in parsed.get("reviews", []) if isinstance(item, dict)}
            error = ""
        except Exception as exc:
            reviewed = {}
            error = str(exc)

        for pos, pair in enumerate(batch, start=1):
            pair_id = offset + pos
            item = reviewed.get(pair_id, {})
            decision = str(item.get("decision", "distinct")).strip().lower()
            canonical_id = str(item.get("canonical_id", "")).strip()
            confidence = str(item.get("confidence", "low")).strip().lower()
            if decision not in {"same_entity", "broader_narrower", "distinct"}:
                decision = "distinct"
            if canonical_id not in {pair["a_id"], pair["b_id"]}:
                canonical_id = ""
            reason_text = str(item.get("reason", "")).strip()

            corrected = False
            if decision != "same_entity" and _reason_contradicts_decision(reason_text, decision):
                print(f"  [决策纠正] LLM reason 与 decision 矛盾: '{pair['a_id']}' vs '{pair['b_id']}' reason={reason_text[:80]} → same_entity")
                decision = "same_entity"
                corrected = True
                if not canonical_id:
                    canonical_id = _prefer_record(records[pair["a_id"]], records[pair["b_id"]]).id

            # Corrected decisions bypass confidence gate — the LLM's own reason
            # already confirms same-entity, so low confidence is a contradiction itself.
            approved = corrected or (decision == "same_entity" and confidence in {"high", "medium"} and canonical_id)
            decisions.append({
                **pair,
                "decision": decision if approved or decision != "same_entity" else "distinct",
                "canonical_id": canonical_id if approved else "",
                "confidence": "corrected" if corrected else (confidence if confidence in {"high", "medium", "low"} else "low"),
                "reason": reason_text or (f"llm_error: {error}" if not reviewed else "insufficient evidence"),
                "source": "llm" if reviewed else "llm_error",
            })
    return decisions


def _record_payload(record: _Record) -> dict[str, Any]:
    return {
        "id": record.id,
        "name": record.name,
        "type": record.entity_type,
        "aliases": sorted(record.aliases),
        "description": record.description[:240],
        "source_evidence": record.evidence[:2],
    }


def _prefer_record(left: _Record, right: _Record, new_files: set[str] | None = None) -> _Record:
    rank = {"product": 0, "jargon": 1, "acronym": 2, "concept": 3, "contact": 4, "term": 5}
    def score(record: _Record) -> tuple[int, int, int, int]:
        generic = 1 if _GENERIC_SUFFIX_RE.fullmatch(record.name) else 0
        from_new = 0 if (new_files and record.source_files & new_files) else 1
        return (from_new, rank.get(record.entity_type, 6), generic, -len(normalize_entity_key(record.name)))
    return min((left, right), key=score)


def _mapping_from_decisions(
    records: dict[str, _Record],
    decisions: list[dict[str, Any]],
    new_files: set[str] | None = None,
) -> dict[str, str]:
    mapping = {record_id: record_id for record_id in records}

    def root(record_id: str) -> str:
        while mapping[record_id] != record_id:
            mapping[record_id] = mapping[mapping[record_id]]
            record_id = mapping[record_id]
        return record_id

    for decision in decisions:
        if decision.get("decision") != "same_entity":
            continue
        left, right = root(decision["a_id"]), root(decision["b_id"])
        if left == right:
            continue
        canonical = decision.get("canonical_id")
        if canonical:
            canonical = root(canonical)
        if canonical not in {left, right}:
            canonical = _prefer_record(records[left], records[right], new_files).id
        mapping[right if canonical == left else left] = canonical
    return {record_id: root(record_id) for record_id in records}


def _source_evidence(terms: list[Term], text_sections_path: str) -> dict[str, list[str]]:
    if not text_sections_path or not Path(text_sections_path).exists():
        return {}
    try:
        sections = json.loads(Path(text_sections_path).read_text(encoding="utf-8"))
    except Exception:
        return {}
    by_source: dict[str, str] = defaultdict(str)
    for section in sections:
        source = str(section.get("source_file", ""))
        by_source[source] += section_to_text(section) + "\n"
    evidence: dict[str, list[str]] = {}
    for index, term in enumerate(terms):
        snippets: list[str] = []
        for source in str(term.source or "").split(","):
            text = by_source.get(source.strip(), "")
            needles = [term.term, *term.variants]
            at = -1
            matched = ""
            for candidate in needles:
                at = text.lower().find(str(candidate).lower())
                if at >= 0:
                    matched = str(candidate)
                    break
            if at >= 0:
                snippets.append(text[max(0, at - 90): at + len(matched) + 150].strip())
            if len(snippets) >= 2:
                break
        evidence[f"term:{index}"] = snippets
    return evidence


def resolve_terms(
    terms: list[Term],
    text_sections_path: str = "",
    model: str | None = None,
) -> tuple[list[Term], dict[str, Any]]:
    """Resolve only confirmed same-entity terms; retain broader/narrower terms."""
    from ingest.term_extraction.models import Term

    evidence = _source_evidence(terms, text_sections_path)
    records = {
        f"term:{index}": _Record(
            id=f"term:{index}",
            name=term.term,
            entity_type=term.category,
            description=term.plain,
            aliases=set(term.variants),
            evidence=evidence.get(f"term:{index}", []),
        )
        for index, term in enumerate(terms)
    }
    decisions = _review_pairs(records, _candidate_pairs(list(records.values())), model)
    mapping = _mapping_from_decisions(records, decisions)
    groups: dict[str, list[int]] = defaultdict(list)
    for index in range(len(terms)):
        groups[mapping[f"term:{index}"]].append(index)

    resolved: list[Term] = []
    for canonical_id, members in groups.items():
        canonical_index = int(canonical_id.split(":", 1)[1])
        canonical = terms[canonical_index]
        aliases = set(canonical.variants)
        sources = [part.strip() for part in canonical.source.split(",") if part.strip()]
        plain = canonical.plain
        for index in members:
            incoming = terms[index]
            if index != canonical_index:
                aliases.add(incoming.term)
            aliases.update(incoming.variants)
            if len(incoming.plain) > len(plain):
                plain = incoming.plain
            for source in incoming.source.split(","):
                if source.strip() and source.strip() not in sources:
                    sources.append(source.strip())
        aliases.discard(canonical.term)
        resolved.append(Term(
            term=canonical.term,
            plain=plain,
            category=canonical.category,
            source=", ".join(sources),
            variants=sorted(aliases),
        ))
    return resolved, _resolution_report("terms", records, decisions, mapping)


def resolve_graph(
    kg: dict[str, Any],
    model: str | None = None,
    new_files: set[str] | None = None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Rewrite a graph so aliases and confirmed duplicates share one node."""
    entities = kg.get("entities", []) or []
    edges = kg.get("edges", []) or []
    alias_index = build_entity_resolution_index(entities)
    records = {
        str(entity.get("id", "")): _Record(
            id=str(entity.get("id", "")),
            name=str(entity.get("name", "")),
            entity_type=str(entity.get("type", "term")),
            description="\n".join(
                str(value) for value in (entity.get("observations", []) or [])[:2]
            ),
            aliases=aliases_from_observations(entity.get("observations", [])),
            evidence=[],
            source_files=_source_files_from_observations(entity.get("observations", [])),
        )
        for entity in entities
        if entity.get("id")
    }
    edge_evidence: dict[str, list[str]] = defaultdict(list)
    for edge in edges:
        context = str(edge.get("context", "")).strip()
        if not context:
            continue
        for endpoint in (str(edge.get("source", "")), str(edge.get("target", ""))):
            if endpoint in records and context not in edge_evidence[endpoint]:
                edge_evidence[endpoint].append(context)
    for entity_id, record in records.items():
        record.evidence = edge_evidence.get(entity_id, [])[:3]
    candidates = _candidate_pairs(list(records.values()))
    for edge in edges:
        if edge.get("relation") != "has_variant":
            continue
        source = str(edge.get("source", ""))
        target = str(edge.get("target", ""))
        if source in records and target in records and source != target:
            candidates.append({
                "a_id": source,
                "b_id": target,
                "reason": "legacy-has-variant",
                "auto": False,
                "score": 1.0,
            })
    for key, canonical in alias_index.items():
        if canonical not in records:
            continue
        if records[canonical].entity_type == "event":
            continue
        for entity_id, record in records.items():
            if entity_id == canonical:
                continue
            if record.entity_type == "event":
                continue
            if key == normalize_entity_key(record.name):
                candidates.append({"a_id": canonical, "b_id": entity_id, "reason": "explicit-alias", "auto": False, "score": 1.0})
    unique_candidates: dict[tuple[str, str], dict[str, Any]] = {}
    for pair in candidates:
        if pair["a_id"] not in records or pair["b_id"] not in records:
            continue
        key = tuple(sorted((pair["a_id"], pair["b_id"])))
        unique_candidates.setdefault(key, pair)
    decisions = _review_pairs(records, list(unique_candidates.values()), model)
    mapping = _mapping_from_decisions(records, decisions, new_files)

    conflict_client: LLMClient | None = None
    if new_files:
        api_key = (
            os.environ.get("LLM_API_KEY")
            or os.environ.get("DEEPSEEK_API_KEY")
            or os.environ.get("ANTHROPIC_API_KEY")
            or ""
        ).strip()
        if api_key:
            conflict_client = LLMClient(model=model, api_key=api_key)

    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for entity in entities:
        entity_id = str(entity.get("id", ""))
        grouped[mapping.get(entity_id, entity_id)].append(entity)

    merge_log: list[str] = []
    for canonical_id, members in grouped.items():
        if len(members) > 1:
            member_names = [str(m.get("name", "")) for m in members]
            canonical_name = str(next((m for m in members if m.get("id") == canonical_id), members[0]).get("name", ""))
            member_sources = []
            for m in members:
                sfs = _source_files_from_observations(m.get("observations", []))
                member_sources.append(f"{m.get('name','')}({','.join(sorted(sfs)) if sfs else '?'})")
            merge_log.append(
                f"  [实体合并] '{canonical_name}' (canonical={canonical_id}) "
                f"<- 合并 {len(members)} 个实体: {', '.join(member_sources)}"
            )

    merged_entities: list[dict[str, Any]] = []
    for canonical_id, members in grouped.items():
        canonical = next((item for item in members if item.get("id") == canonical_id), members[0])
        merged = dict(canonical)
        aliases: set[str] = set()
        for member in members:
            aliases.update(aliases_from_observations(member.get("observations", [])))
            if member.get("id") != canonical_id:
                aliases.add(str(member.get("name", "")))
        aliases.discard(str(canonical.get("name", "")))
        entity_name = str(canonical.get("name", ""))
        observations = _resolve_merged_observation_conflicts(
            members, new_files, entity_name, conflict_client,
        )
        if aliases:
            observations.append(f"变体: {', '.join(sorted(aliases))}")
        merged["observations"] = observations
        merged_entities.append(merged)

    if merge_log:
        print(f"[实体合并] 共合并 {len(merge_log)} 组歧义实体:")
        for line in merge_log:
            print(line)

    merged_edges: dict[tuple[str, str, str], dict[str, Any]] = {}
    edge_redirect_log: list[str] = []
    edge_merge_log: list[str] = []
    for edge in edges:
        if edge.get("relation") == "has_variant":
            continue
        source = str(edge.get("source", ""))
        target = str(edge.get("target", ""))
        new_source = mapping.get(
            source,
            alias_index.get(normalize_entity_key(source), source),
        )
        new_target = (
            target
            if target == "__text__"
            else mapping.get(
                target,
                alias_index.get(normalize_entity_key(target), target),
            )
        )
        if not new_source or not new_target or new_source == new_target:
            continue
        if new_source != source:
            edge_redirect_log.append(
                f"  [边重定向] {source} -> {new_source} ({edge.get('relation', '')} -> {new_target})"
            )
        if new_target != target and target != "__text__":
            edge_redirect_log.append(
                f"  [边重定向] {target} -> {new_target} ({new_source} {edge.get('relation', '')} -> ?)"
            )
        key = (new_source, str(edge.get("relation", "")).lower(), new_target)
        rewritten = dict(edge)
        rewritten["source"], rewritten["target"] = new_source, new_target
        rewritten["id"] = f"{new_source}:{rewritten['relation']}:{new_target}"
        existing = merged_edges.get(key)
        if not existing:
            merged_edges[key] = rewritten
        else:
            old_sf = existing.get("source_file", "")
            new_sf = rewritten.get("source_file", "")
            if len(str(rewritten.get("context", ""))) > len(str(existing.get("context", ""))):
                existing["context"] = rewritten.get("context", "")
            existing["source_file"] = _merge_csv_text(old_sf, new_sf)
            edge_merge_log.append(
                f"  [边合并] {new_source} -{edge.get('relation', '')}-> {new_target} "
                f"(合并来源: {old_sf} + {new_sf})"
            )

    if edge_redirect_log:
        print(f"[边重定向] 共 {len(edge_redirect_log)} 条边因实体合并重定向:")
        for line in edge_redirect_log[:20]:
            print(line)
        if len(edge_redirect_log) > 20:
            print(f"  ... 还有 {len(edge_redirect_log) - 20} 条")
    if edge_merge_log:
        print(f"[边合并] 共 {len(edge_merge_log)} 条重复边合并:")
        for line in edge_merge_log[:20]:
            print(line)
        if len(edge_merge_log) > 20:
            print(f"  ... 还有 {len(edge_merge_log) - 20} 条")

    resolved = dict(kg)
    resolved["entities"] = merged_entities
    resolved["edges"] = list(merged_edges.values())
    resolved.setdefault("meta", {})
    resolved["meta"]["entity_count"] = len(merged_entities)
    resolved["meta"]["edge_count"] = len(merged_edges)
    return resolved, _resolution_report("export", records, decisions, mapping)


def _merge_csv_text(left: str, right: str) -> str:
    values = list(dict.fromkeys(
        item.strip()
        for raw in (left, right)
        for item in str(raw or "").split(",")
        if item.strip()
    ))
    return ", ".join(values)


def _resolution_report(
    stage: str,
    records: dict[str, _Record],
    decisions: list[dict[str, Any]],
    mapping: dict[str, str],
) -> dict[str, Any]:
    return {
        "stage": stage,
        "generated_at": str(date.today()),
        "entity_count_before": len(records),
        "entity_count_after": len(set(mapping.values())),
        "merged_entity_count": sum(1 for source, target in mapping.items() if source != target),
        "decisions": decisions,
        "canonical_map": mapping,
    }


def append_resolution_report(client_dir: str, report: dict[str, Any]) -> str:
    path = Path(client_dir) / "knowledge" / "entity_resolution_report.json"
    current: dict[str, Any] = {}
    if path.exists():
        try:
            current = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            current = {}
    stages = [item for item in current.get("stages", []) if item.get("stage") != report.get("stage")]
    stages.append(report)
    payload = {"meta": {"generated_at": str(date.today())}, "stages": stages}
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return str(path)

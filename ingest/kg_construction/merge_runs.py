"""Merge knowledge graphs produced by separate extraction runs.

The merge is deliberately conservative:
  1. Exact names and explicit aliases are merged automatically.
  2. Very strong fuzzy matches are merged automatically.
 3. Borderline fuzzy matches are sent through an LLM confirmation step.
 4. Only unresolved pairs are written to the review report.
 5. Edges are remapped to canonical entity IDs and deduplicated by triple.

This module does not mutate either input graph. It writes a new graph artifact.
"""

from __future__ import annotations

import argparse
import json
import re
import unicodedata
from collections import Counter
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

from ingest.llm.client import LLMClient
from ingest.pipeline import env_value, load_dotenv
from ingest.fact_extraction.service import _edge_id, _normalize_entity_id


GENERIC_PREFIX_RE = re.compile(
    r"^(?:提供|支持|用于|通过|实现|面向|构建|采用|具备|包含|包括|"
    r"覆盖|提升|提高|降低|增加|减少)\s*"
)

GENERIC_SUFFIXES = (
    "平台",
    "系统",
    "产品",
    "服务",
    "模块",
    "组件",
    "协议",
    "标准",
    "认证",
    "证书",
    "模型",
    "算法",
    "方法",
    "框架",
    "数据库",
    "工具",
    "项目",
    "计划",
    "指标",
    "范围",
    "地区",
    "资源",
)

VALUE_EXPRESSION_RE = re.compile(
    r"(?:\d+(?:\.\d+)?\s*[+＋-]?\s*(?:%|％|万|亿|元|美元|欧元|"
    r"人|家|个|户|名|件|项|台|套|部|条|次|年|月|日|天|小时|分钟|秒|毫秒|"
    r"国家|地区|客户|用户|企业|机构|员工|资源|数量|范围|规模)"
    r"|\d+(?:\.\d+)?\s*(?:以上|以下|以内|左右|至|到)"
    r"|\d+\s*[xX×]\s*\d+(?:\s*[xX×]\s*\d+)*)"
)

CONFIDENCE_RANK = {
    "low": 0,
    "ai_generated": 1,
    "ai_repaired": 1,
    "medium": 2,
    "high": 3,
}

VERDICT_RANK = {
    "": 0,
    "pass": 1,
    "pending": 2,
    "reject": 3,
}


def _normalize_name(value: str, strip_wrapper: bool = False) -> str:
    text = unicodedata.normalize("NFKC", str(value or "")).strip().lower()
    text = text.replace("×", "x").replace("*", "x")
    if strip_wrapper:
        text = GENERIC_PREFIX_RE.sub("", text)
    text = re.sub(r"\s+", "", text)
    text = re.sub(r"[_()（）【】\[\]{}<>＜＞\"'`]", "", text)
    return text.strip()


def _name_forms(value: str) -> set[str]:
    forms = set()
    for strip_wrapper in (False, True):
        normalized = _normalize_name(value, strip_wrapper=strip_wrapper)
        if normalized:
            forms.add(normalized)
    return forms


def _split_observation_values(value: str) -> list[str]:
    return [
        item.strip()
        for item in re.split(r"[,，;；/|]+", str(value or ""))
        if item.strip()
    ]


def _extract_aliases(
    kg: dict[str, Any],
    entity_by_id: dict[str, dict[str, Any]],
) -> dict[str, set[str]]:
    aliases: dict[str, set[str]] = {
        entity_id: set() for entity_id in entity_by_id
    }

    for entity_id, entity in entity_by_id.items():
        for observation in entity.get("observations", []) or []:
            match = re.match(
                r"^(?:变体|别名|variants?|aliases?)"
                r"(?:\([^)]*\))?\s*[:：]\s*(.+)$",
                str(observation).strip(),
                re.IGNORECASE,
            )
            if not match:
                continue
            aliases[entity_id].update(_split_observation_values(match.group(1)))

    for edge in kg.get("edges", []) or []:
        if edge.get("relation") != "has_variant":
            continue
        source = str(edge.get("source", ""))
        target = str(edge.get("target", ""))
        if source not in aliases:
            continue
        target_name = entity_by_id.get(target, {}).get("name", target)
        if target_name:
            aliases[source].add(str(target_name))

    return aliases


def _type_compatible(type_a: str, type_b: str) -> bool:
    a = (type_a or "term").lower()
    b = (type_b or "term").lower()
    if a == b or a == "term" or b == "term":
        return True
    protected = {"person", "organization", "location", "place"}
    if a in protected or b in protected:
        return a == b
    return True


def _similarity(
    entity_a: dict[str, Any],
    entity_b: dict[str, Any],
    aliases_a: set[str],
    aliases_b: set[str],
) -> tuple[float, str]:
    names_a = {str(entity_a.get("name", "")), *aliases_a}
    names_b = {str(entity_b.get("name", "")), *aliases_b}
    best = 0.0
    reason = "fuzzy"

    for raw_a in names_a:
        for raw_b in names_b:
            forms_a = _name_forms(raw_a)
            forms_b = _name_forms(raw_b)
            for name_a in forms_a:
                for name_b in forms_b:
                    if name_a == name_b:
                        return 1.0, "exact-name-or-alias"
                    score = SequenceMatcher(None, name_a, name_b).ratio()
                    if name_a in name_b or name_b in name_a:
                        shorter = min(len(name_a), len(name_b))
                        longer = max(len(name_a), len(name_b))
                        score = max(score, shorter / longer if longer else 0.0)
                    if score > best:
                        best = score
                        reason = "fuzzy"

    return best, reason


def _wrapper_or_suffix_equivalent(name_a: str, name_b: str) -> bool:
    stripped_a = _normalize_name(name_a, strip_wrapper=True)
    stripped_b = _normalize_name(name_b, strip_wrapper=True)
    if stripped_a == stripped_b:
        return True

    for longer, shorter in ((stripped_a, stripped_b), (stripped_b, stripped_a)):
        for suffix in GENERIC_SUFFIXES:
            suffix_key = _normalize_name(suffix)
            if longer.endswith(suffix_key) and longer[:-len(suffix_key)] == shorter:
                return True
    return False


def _name_preference(name: str) -> tuple[int, int, int, int]:
    normalized = _normalize_name(name)
    wrapper = 1 if GENERIC_PREFIX_RE.match(str(name or "").strip()) else 0
    value_like = 1 if VALUE_EXPRESSION_RE.search(str(name or "")) else 0
    list_like = 1 if re.search(r"[/、，,；;|]", str(name or "")) else 0
    return wrapper, value_like, list_like, len(normalized)


def _choose_canonical_name(names: list[str]) -> str:
    usable = [name.strip() for name in names if str(name or "").strip()]
    if not usable:
        return ""
    return min(usable, key=_name_preference)


def _merge_unique_text(existing: str, incoming: str, separator: str = ", ") -> str:
    values: list[str] = []
    seen: set[str] = set()
    for raw in (existing, incoming):
        for value in str(raw or "").split(","):
            value = value.strip()
            if value and value not in seen:
                values.append(value)
                seen.add(value)
    return separator.join(values)


def _merge_observations(entities: list[dict[str, Any]], aliases: set[str]) -> list[str]:
    observations: list[str] = []
    seen: set[str] = set()
    for entity in entities:
        for observation in entity.get("observations", []) or []:
            value = str(observation).strip()
            if value and value not in seen:
                observations.append(value)
                seen.add(value)

    existing_aliases = {
        _normalize_name(value)
        for observation in observations
        for value in _split_observation_values(
            re.sub(r"^(?:变体|别名)\s*[:：]\s*", "", observation)
        )
        if observation.startswith(("变体:", "变体：", "别名:", "别名："))
    }
    new_aliases = [
        alias.strip()
        for alias in sorted(aliases)
        if alias.strip() and _normalize_name(alias) not in existing_aliases
    ]
    if new_aliases:
        observations.append(f"变体: {', '.join(new_aliases)}")
    return observations


def _choose_type(entities: list[dict[str, Any]], canonical_name: str) -> str:
    for entity in entities:
        if entity.get("name") == canonical_name and entity.get("type"):
            return str(entity["type"])
    counts = Counter(
        str(entity.get("type", "term"))
        for entity in entities
    )
    return counts.most_common(1)[0][0] if counts else "term"


def _unique_id(base: str, used: set[str]) -> str:
    candidate = _normalize_entity_id(base) or "entity"
    if candidate not in used:
        used.add(candidate)
        return candidate
    index = 2
    while f"{candidate}__{index}" in used:
        index += 1
    result = f"{candidate}__{index}"
    used.add(result)
    return result


def _merge_entity_cluster(
    members: list[dict[str, Any]],
    aliases_by_member: dict[tuple[str, str], set[str]],
    used_ids: set[str],
) -> tuple[dict[str, Any], dict[tuple[str, str], str]]:
    names = [str(member["entity"].get("name", "")) for member in members]
    canonical_name = _choose_canonical_name(names)
    canonical_id = _unique_id(canonical_name, used_ids)
    entity_values = [member["entity"] for member in members]
    aliases: set[str] = set()
    for member in members:
        aliases.update(aliases_by_member.get((member["side"], member["id"]), set()))
    aliases.update(name for name in names if _normalize_name(name) != _normalize_name(canonical_name))
    aliases = {
        alias for alias in aliases
        if _normalize_name(alias) != _normalize_name(canonical_name)
    }

    merged = {
        "id": canonical_id,
        "name": canonical_name,
        "type": _choose_type(entity_values, canonical_name),
        "observations": _merge_observations(entity_values, aliases),
    }
    labels = sorted({
        str(label)
        for entity in entity_values
        for label in entity.get("labels", []) or []
        if str(label).strip()
    })
    if labels:
        merged["labels"] = labels
    merged = {key: value for key, value in merged.items() if value}

    mapping = {
        (member["side"], member["id"]): canonical_id
        for member in members
    }
    return merged, mapping


def _cluster_canonical_key(cluster: list[dict[str, Any]]) -> str:
    names = [
        str(member["entity"].get("name", ""))
        for member in cluster
        if str(member["entity"].get("name", "")).strip()
    ]
    if not names:
        return ""
    return _normalize_name(_choose_canonical_name(names))


def _cluster_summary(cluster: list[dict[str, Any]]) -> tuple[str, str, list[str]]:
    names = [
        str(member["entity"].get("name", "")).strip()
        for member in cluster
        if str(member["entity"].get("name", "")).strip()
    ]
    canonical_name = _choose_canonical_name(names)
    cluster_type = _choose_type([member["entity"] for member in cluster], canonical_name)
    return canonical_name, cluster_type, names


def _merge_clusters_by_canonical_name(
    clusters: list[list[dict[str, Any]]],
) -> tuple[list[list[dict[str, Any]]], list[dict[str, Any]]]:
    merged_clusters: list[list[dict[str, Any]]] = []
    cluster_indexes_by_key: dict[str, list[int]] = {}
    merge_records: list[dict[str, Any]] = []

    for cluster in clusters:
        if not cluster:
            continue
        canonical_key = _cluster_canonical_key(cluster)
        if not canonical_key:
            merged_clusters.append(cluster)
            continue

        canonical_name, current_type, current_names = _cluster_summary(cluster)
        existing_indexes = cluster_indexes_by_key.get(canonical_key, [])
        merged_index = None
        for existing_index in existing_indexes:
            existing_cluster = merged_clusters[existing_index]
            _, existing_type, _ = _cluster_summary(existing_cluster)
            if _type_compatible(existing_type, current_type):
                merged_index = existing_index
                break

        if merged_index is None:
            cluster_indexes_by_key.setdefault(canonical_key, []).append(len(merged_clusters))
            merged_clusters.append(cluster)
            continue

        existing_cluster = merged_clusters[merged_index]
        existing_cluster.extend(cluster)
        merge_records.append(
            {
                "method": "post-canonical",
                "canonical_name": _cluster_summary(existing_cluster)[0],
                "canonical_key": canonical_key,
                "merged_names": current_names,
            }
        )

    return merged_clusters, merge_records


def _build_side_index(
    kg: dict[str, Any],
) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]], dict[str, set[str]]]:
    entities = kg.get("entities", []) or []
    by_id = {
        str(entity.get("id", "")): entity
        for entity in entities
        if entity.get("id")
    }
    aliases = _extract_aliases(kg, by_id)
    records = [
        {"side": "", "id": entity_id, "entity": entity}
        for entity_id, entity in by_id.items()
    ]
    return records, by_id, aliases


def _select_entity_matches(
    records_a: list[dict[str, Any]],
    records_b: list[dict[str, Any]],
    aliases_a: dict[str, set[str]],
    aliases_b: dict[str, set[str]],
    auto_threshold: float,
    review_threshold: float,
) -> tuple[dict[str, str], list[dict[str, Any]], set[str], set[str]]:
    lookup_a: dict[str, set[str]] = {}
    for record in records_a:
        entity_id = record["id"]
        names = {record["entity"].get("name", ""), *aliases_a.get(entity_id, set())}
        for name in names:
            for form in _name_forms(str(name)):
                lookup_a.setdefault(form, set()).add(entity_id)

    b_to_a: dict[str, str] = {}
    unmatched_b = set(record["id"] for record in records_b)
    unmatched_a = set(record["id"] for record in records_a)

    for record in records_b:
        entity_id = record["id"]
        names = {record["entity"].get("name", ""), *aliases_b.get(entity_id, set())}
        exact_candidates = {
            candidate
            for name in names
            for form in _name_forms(str(name))
            for candidate in lookup_a.get(form, set())
        }
        if len(exact_candidates) != 1:
            continue
        candidate = next(iter(exact_candidates))
        a_entity = next(r["entity"] for r in records_a if r["id"] == candidate)
        if _type_compatible(a_entity.get("type", ""), record["entity"].get("type", "")):
            b_to_a[entity_id] = candidate
            unmatched_a.discard(candidate)
            unmatched_b.discard(entity_id)

    candidates: list[tuple[float, str, str, str]] = []
    a_by_id = {record["id"]: record for record in records_a}
    b_by_id = {record["id"]: record for record in records_b}
    for a_id in unmatched_a:
        for b_id in unmatched_b:
            a_entity = a_by_id[a_id]["entity"]
            b_entity = b_by_id[b_id]["entity"]
            if not _type_compatible(a_entity.get("type", ""), b_entity.get("type", "")):
                continue
            score, reason = _similarity(
                a_entity,
                b_entity,
                aliases_a.get(a_id, set()),
                aliases_b.get(b_id, set()),
            )
            if score >= review_threshold:
                candidates.append((score, a_id, b_id, reason))

    candidates.sort(reverse=True)
    used_a = set(b_to_a.values())
    used_b = set(b_to_a)
    review_pairs: list[dict[str, Any]] = []
    for score, a_id, b_id, reason in candidates:
        if a_id in used_a or b_id in used_b:
            continue
        a_name = str(a_by_id[a_id]["entity"].get("name", ""))
        b_name = str(b_by_id[b_id]["entity"].get("name", ""))
        auto = (
            score >= auto_threshold
            or _wrapper_or_suffix_equivalent(a_name, b_name)
        )
        item = {
            "a_id": a_id,
            "a_name": a_name,
            "b_id": b_id,
            "b_name": b_name,
            "similarity": round(score, 4),
            "reason": "wrapper-or-generic-suffix" if auto else reason,
            "action": "auto_merge" if auto else "review",
        }
        if auto:
            b_to_a[b_id] = a_id
            used_a.add(a_id)
            used_b.add(b_id)
        else:
            review_pairs.append(item)

    return b_to_a, review_pairs, unmatched_a - used_a, unmatched_b - used_b


def _merge_status(existing: str, incoming: str) -> str:
    values = [value for value in (existing, incoming) if value]
    if not values:
        return ""
    return max(values, key=lambda value: VERDICT_RANK.get(value, 0))


def _merge_confidence(existing: str, incoming: str) -> str:
    values = [value for value in (existing, incoming) if value]
    if not values:
        return "medium"
    return max(values, key=lambda value: CONFIDENCE_RANK.get(value, 1))


def _merge_edge_fields(existing: dict[str, Any], incoming: dict[str, Any]) -> None:
    existing["source_file"] = _merge_unique_text(
        existing.get("source_file", ""),
        incoming.get("source_file", ""),
    )
    existing["context"] = _merge_unique_text(
        existing.get("context", ""),
        incoming.get("context", ""),
        separator="\n---\n",
    )
    existing["confidence"] = _merge_confidence(
        existing.get("confidence", ""),
        incoming.get("confidence", ""),
    )
    existing["audit_verdict"] = _merge_status(
        existing.get("audit_verdict", ""),
        incoming.get("audit_verdict", ""),
    )

    for field in (
        "category",
        "audit_reason",
        "audit_model",
        "repair_status",
        "repair_edge_id",
        "repair_of",
        "repair_reason",
        "repair_model",
    ):
        if not existing.get(field) and incoming.get(field):
            existing[field] = incoming[field]


def _merge_edges(
    graphs: list[tuple[str, dict[str, Any]]],
    endpoint_maps: dict[str, dict[str, str]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    merged: dict[tuple[str, str, str], dict[str, Any]] = {}
    unresolved: list[dict[str, Any]] = []

    for side, kg in graphs:
        for raw_edge in kg.get("edges", []) or []:
            relation = str(raw_edge.get("relation", "")).strip()
            if not relation:
                continue
            source_raw = str(raw_edge.get("source", ""))
            target_raw = str(raw_edge.get("target", ""))
            source = source_raw if source_raw == "__text__" else endpoint_maps[side].get(source_raw)
            target = target_raw if target_raw == "__text__" else endpoint_maps[side].get(target_raw)
            if not source or not target:
                unresolved.append({
                    "side": side,
                    "edge": raw_edge,
                    "unresolved_source": not bool(source),
                    "unresolved_target": not bool(target),
                })
                continue

            if relation == "has_variant" or source == target:
                continue

            key = (source, relation.lower(), target)
            edge = dict(raw_edge)
            edge["id"] = _edge_id(source, relation, target)
            edge["source"] = source
            edge["target"] = target
            if key not in merged:
                merged[key] = edge
            else:
                _merge_edge_fields(merged[key], edge)

    return list(merged.values()), unresolved


LLM_REVIEW_SYSTEM_PROMPT = """You are a conservative knowledge-graph entity equivalence auditor.
Decide whether two candidate entities from two extraction runs refer to the same real-world entity.
Use only the provided names, types, aliases, observations, and evidence edges.
Merge only when the match is clear. If the evidence is incomplete, conflicting, or only loosely related, choose separate.
Return JSON only.
"""


def _truncate_text(text: str, limit: int = 180) -> str:
    value = re.sub(r"\s+", " ", str(text or "")).strip()
    if len(value) <= limit:
        return value
    return value[: max(0, limit - 1)].rstrip() + "…"


def _dedupe_preserve_order(values: list[str]) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for value in values:
        item = str(value or "").strip()
        if item and item not in seen:
            out.append(item)
            seen.add(item)
    return out


def _relation_priority(relation: str) -> int:
    order = {
        "has_definition": 0,
        "synonym_of": 1,
        "has_variant": 2,
        "is_a": 3,
        "part_of": 4,
        "provides": 5,
        "supports": 6,
        "depends_on": 7,
        "uses": 8,
    }
    return order.get(str(relation or "").strip().lower(), 50)


def _entity_review_profile(
    kg: dict[str, Any],
    entity_by_id: dict[str, dict[str, Any]],
    entity_id: str,
    aliases: set[str],
    edge_limit: int = 3,
    obs_limit: int = 4,
) -> dict[str, Any]:
    entity = entity_by_id.get(entity_id, {})
    observations = _dedupe_preserve_order([
        _truncate_text(obs, 180)
        for obs in (entity.get("observations", []) or [])
    ])[:obs_limit]

    edges: list[tuple[int, dict[str, Any]]] = []
    for edge in kg.get("edges", []) or []:
        if edge.get("source") != entity_id and edge.get("target") != entity_id:
            continue
        relation = str(edge.get("relation", ""))
        other_id = edge.get("target") if edge.get("source") == entity_id else edge.get("source")
        other_name = entity_by_id.get(str(other_id), {}).get("name", str(other_id))
        entry = {
            "relation": relation,
            "other": other_name,
        }
        context = _truncate_text(edge.get("context", ""), 180)
        if context:
            entry["context"] = context
        source_file = str(edge.get("source_file", "")).strip()
        if source_file:
            entry["source_file"] = source_file
        edges.append((_relation_priority(relation), entry))

    edges.sort(key=lambda item: (item[0], len(item[1].get("context", ""))))
    evidence_edges = [entry for _, entry in edges[:edge_limit]]

    return {
        "id": entity_id,
        "name": entity.get("name", ""),
        "type": entity.get("type", ""),
        "aliases": _dedupe_preserve_order(sorted(alias for alias in aliases if alias.strip())),
        "observations": observations,
        "evidence_edges": evidence_edges,
    }


def _extract_json_payload(text: str) -> str:
    stripped = str(text or "").strip()
    if not stripped:
        return stripped
    if stripped.startswith("{") or stripped.startswith("["):
        return stripped
    if "```" in stripped:
        parts = stripped.split("```")
        for part in parts:
            candidate = part.strip()
            if candidate.startswith("json"):
                candidate = candidate[4:].strip()
            if candidate.startswith("{") or candidate.startswith("["):
                return candidate
    start_candidates = [idx for idx in (stripped.find("{"), stripped.find("[")) if idx >= 0]
    end_candidates = [idx for idx in (stripped.rfind("}"), stripped.rfind("]")) if idx >= 0]
    if start_candidates and end_candidates:
        start = min(start_candidates)
        end = max(end_candidates)
        if end > start:
            return stripped[start:end + 1]
    return stripped


def _parse_llm_review_response(text: str) -> list[dict[str, Any]]:
    payload = json.loads(_extract_json_payload(text))
    if isinstance(payload, dict) and "reviews" in payload:
        items = payload["reviews"]
    elif isinstance(payload, list):
        items = payload
    else:
        raise ValueError(f"Unexpected review JSON structure: {type(payload)}")
    if not isinstance(items, list):
        raise ValueError("Review JSON does not contain a list")
    return [item for item in items if isinstance(item, dict)]


def _format_review_prompt(
    batch: list[dict[str, Any]],
) -> str:
    payload = {
        "task": "Decide whether each pair refers to the same entity.",
        "rules": [
            "Merge only when the match is clear.",
            "If the entities are broader/narrower variants, related concepts, or the evidence is ambiguous, choose separate.",
            "Use the observations and evidence edges, not only the surface names.",
            "Return only JSON.",
        ],
        "pairs": batch,
        "output_schema": {
            "reviews": [
                {
                    "pair_id": 1,
                    "a_id": "string",
                    "b_id": "string",
                    "decision": "merge|separate",
                    "confidence": "high|medium|low",
                    "reason": "short reason",
                }
            ]
        },
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)


def _review_pairs_with_llm(
    review_pairs: list[dict[str, Any]],
    graph_a: dict[str, Any],
    graph_b: dict[str, Any],
    by_id_a: dict[str, dict[str, Any]],
    by_id_b: dict[str, dict[str, Any]],
    aliases_a: dict[str, set[str]],
    aliases_b: dict[str, set[str]],
    *,
    model: str | None = None,
    base_url: str | None = None,
    api_key: str | None = None,
    batch_size: int = 8,
) -> tuple[dict[str, str], list[dict[str, Any]], list[dict[str, Any]]]:
    if not review_pairs:
        return {}, [], []

    client = LLMClient(model=model, base_url=base_url, api_key=api_key, timeout_s=120)
    approved: dict[str, str] = {}
    decisions: list[dict[str, Any]] = []
    failed: list[dict[str, Any]] = []

    for offset in range(0, len(review_pairs), max(1, batch_size)):
        batch = review_pairs[offset: offset + max(1, batch_size)]
        payload_batch = []
        batch_records: list[dict[str, Any]] = []
        for i, pair in enumerate(batch, start=offset + 1):
            a_id = pair["a_id"]
            b_id = pair["b_id"]
            batch_records.append({
                "pair_id": i,
                "a_id": a_id,
                "b_id": b_id,
                "a_name": pair["a_name"],
                "b_name": pair["b_name"],
                "similarity": pair.get("similarity", 0.0),
                "candidate_reason": pair.get("reason", ""),
            })
            payload_batch.append({
                "pair_id": i,
                "a_id": a_id,
                "b_id": b_id,
                "similarity": pair.get("similarity", 0.0),
                "reason": pair.get("reason", ""),
                "a": _entity_review_profile(graph_a, by_id_a, a_id, aliases_a.get(a_id, set())),
                "b": _entity_review_profile(graph_b, by_id_b, b_id, aliases_b.get(b_id, set())),
            })

        prompt = _format_review_prompt(payload_batch)
        try:
            response = client.chat(
                system=LLM_REVIEW_SYSTEM_PROMPT,
                user=prompt,
                temperature=0.0,
                max_tokens=4096,
                reasoning_effort="none",
            )
            parsed = _parse_llm_review_response(response.content)
        except Exception as exc:
            retry_prompt = prompt + (
                "\n\nReturn only valid JSON matching the schema. "
                "Do not add markdown, comments, or prose."
            )
            try:
                response = client.chat(
                    system=LLM_REVIEW_SYSTEM_PROMPT,
                    user=retry_prompt,
                    temperature=0.0,
                    max_tokens=4096,
                    reasoning_effort="none",
                )
                parsed = _parse_llm_review_response(response.content)
            except Exception as retry_exc:
                for pair in batch_records:
                    failed.append({
                        "pair_id": pair["pair_id"],
                        "a_id": pair["a_id"],
                        "b_id": pair["b_id"],
                        "decision": "separate",
                        "confidence": "low",
                        "reason": f"llm_error: {retry_exc}",
                        "approved": False,
                    })
                continue

        parsed_by_id: dict[int, dict[str, Any]] = {}
        for item in parsed:
            try:
                pair_id = int(item.get("pair_id"))
            except Exception:
                continue
            parsed_by_id[pair_id] = item

        for pair in batch_records:
            pair_id = pair["pair_id"]
            item = parsed_by_id.get(pair_id, {})
            decision = str(item.get("decision", "separate")).strip().lower()
            confidence = str(item.get("confidence", "medium")).strip().lower()
            reason = str(item.get("reason", "")).strip()
            approved_flag = decision == "merge" and confidence in {"high", "medium"}
            record = {
                "pair_id": pair_id,
                "a_id": pair["a_id"],
                "b_id": pair["b_id"],
                "a_name": pair["a_name"],
                "b_name": pair["b_name"],
                "similarity": pair.get("similarity", 0.0),
                "candidate_reason": pair.get("candidate_reason", ""),
                "reason": reason or pair.get("candidate_reason", ""),
                "decision": decision if decision in {"merge", "separate"} else "separate",
                "confidence": confidence if confidence in {"high", "medium", "low"} else "medium",
                "approved": approved_flag,
                "source": "llm",
            }
            decisions.append(record)
            if approved_flag:
                approved[pair["b_id"]] = pair["a_id"]
            else:
                failed.append(record)

    return approved, decisions, failed


def merge_graphs(
    graph_a: dict[str, Any],
    graph_b: dict[str, Any],
    source_a: str = "graph_a",
    source_b: str = "graph_b",
    auto_threshold: float = 0.90,
    review_threshold: float = 0.72,
    llm_review: bool = True,
    llm_model: str | None = None,
    llm_base_url: str | None = None,
    llm_api_key: str | None = None,
    llm_batch_size: int = 8,
) -> tuple[dict[str, Any], dict[str, Any]]:
    records_a, by_id_a, aliases_a = _build_side_index(graph_a)
    records_b, by_id_b, aliases_b = _build_side_index(graph_b)
    for record in records_a:
        record["side"] = "a"
    for record in records_b:
        record["side"] = "b"

    b_to_a, review_pairs, unmatched_a, unmatched_b = _select_entity_matches(
        records_a,
        records_b,
        aliases_a,
        aliases_b,
        auto_threshold,
        review_threshold,
    )

    merge_records = [
        {
            "a_id": a_id,
            "b_id": b_id,
            "a_name": by_id_a.get(a_id, {}).get("name", ""),
            "b_name": by_id_b.get(b_id, {}).get("name", ""),
            "method": "heuristic",
        }
        for b_id, a_id in sorted(b_to_a.items())
    ]

    llm_reviewed_pairs: list[dict[str, Any]] = []
    if llm_review and review_pairs:
        llm_approved, llm_reviewed_pairs, llm_pending = _review_pairs_with_llm(
            review_pairs,
            graph_a,
            graph_b,
            by_id_a,
            by_id_b,
            aliases_a,
            aliases_b,
            model=llm_model,
            base_url=llm_base_url,
            api_key=llm_api_key,
            batch_size=llm_batch_size,
        )
        if llm_approved:
            b_to_a.update(llm_approved)
            merge_records.extend(
                {
                    "a_id": a_id,
                    "b_id": b_id,
                    "a_name": by_id_a.get(a_id, {}).get("name", ""),
                    "b_name": by_id_b.get(b_id, {}).get("name", ""),
                    "method": "llm",
                }
                for b_id, a_id in sorted(llm_approved.items())
            )
        review_pairs = llm_pending
        approved_a = set(llm_approved.values())
        approved_b = set(llm_approved.keys())
        unmatched_a = sorted(unmatched_a - approved_a)
        unmatched_b = sorted(unmatched_b - approved_b)
    else:
        review_pairs = review_pairs
        unmatched_a = sorted(unmatched_a)
        unmatched_b = sorted(unmatched_b)

    clusters: list[list[dict[str, Any]]] = []
    cluster_by_a = {}
    for record in records_a:
        cluster = [record]
        clusters.append(cluster)
        cluster_by_a[record["id"]] = cluster

    assigned_b: set[str] = set()
    for record in records_b:
        a_id = b_to_a.get(record["id"])
        if not a_id:
            continue
        cluster_by_a[a_id].append(record)
        assigned_b.add(record["id"])

    for record in records_b:
        if record["id"] not in assigned_b:
            clusters.append([record])

    clusters, canonical_merge_records = _merge_clusters_by_canonical_name(clusters)
    merge_records.extend(canonical_merge_records)

    aliases_by_member = {
        **{("a", entity_id): aliases for entity_id, aliases in aliases_a.items()},
        **{("b", entity_id): aliases for entity_id, aliases in aliases_b.items()},
    }
    used_ids: set[str] = set()
    merged_entities: list[dict[str, Any]] = []
    endpoint_maps: dict[str, dict[str, str]] = {"a": {}, "b": {}}

    for cluster in clusters:
        merged_entity, member_map = _merge_entity_cluster(
            cluster,
            aliases_by_member,
            used_ids,
        )
        merged_entities.append(merged_entity)
        for member, canonical_id in member_map.items():
            endpoint_maps[member[0]][member[1]] = canonical_id
        for member in cluster:
            entity = member["entity"]
            endpoint_maps[member["side"]][_normalize_name(entity.get("name", ""))] = merged_entity["id"]
            for alias in aliases_by_member.get((member["side"], member["id"]), set()):
                endpoint_maps[member["side"]][_normalize_name(alias)] = merged_entity["id"]

    for side, graph, by_id in (
        ("a", graph_a, by_id_a),
        ("b", graph_b, by_id_b),
    ):
        for entity_id, entity in by_id.items():
            endpoint_maps[side].setdefault(
                _normalize_entity_id(entity_id),
                endpoint_maps[side].get(entity_id, ""),
            )

    merged_edges, unresolved_edges = _merge_edges(
        [("a", graph_a), ("b", graph_b)],
        {
            "a": endpoint_maps["a"],
            "b": endpoint_maps["b"],
        },
    )

    source_docs = sorted({
        str(doc).strip()
        for graph in (graph_a, graph_b)
        for doc in graph.get("meta", {}).get("source_docs", []) or []
        if str(doc).strip()
    })
    merged_graph = {
        "meta": {
            "format_version": "1.0",
            "generated_at": str(date.today()),
            "source_docs": source_docs,
            "entity_count": len(merged_entities),
            "edge_count": len(merged_edges),
            "merged_from": [source_a, source_b],
            "auto_entity_merges": len(merge_records),
            "canonical_cluster_merges": len(canonical_merge_records),
            "llm_reviewed_pairs": len(llm_reviewed_pairs),
            "review_entity_pairs": len(review_pairs),
        },
        "entities": merged_entities,
        "edges": merged_edges,
    }
    review = {
        "source_a": source_a,
        "source_b": source_b,
        "auto_entity_merges": merge_records,
        "llm_reviewed_pairs": llm_reviewed_pairs,
        "review_entity_pairs": review_pairs,
        "unmatched_a": unmatched_a,
        "unmatched_b": unmatched_b,
        "unresolved_edges": unresolved_edges,
        "stats": {
            "input_entities_a": len(records_a),
            "input_entities_b": len(records_b),
            "output_entities": len(merged_entities),
            "input_edges_a": len(graph_a.get("edges", []) or []),
            "input_edges_b": len(graph_b.get("edges", []) or []),
            "output_edges": len(merged_edges),
            "deduplicated_edges": (
                len(graph_a.get("edges", []) or [])
                + len(graph_b.get("edges", []) or [])
                - len(merged_edges)
            ),
            "heuristic_merges": len([item for item in merge_records if item.get("method") == "heuristic"]),
            "llm_merges": len([item for item in merge_records if item.get("method") == "llm"]),
            "post_canonical_merges": len(canonical_merge_records),
            "llm_reviewed_pairs": len(llm_reviewed_pairs),
            "pending_review_pairs": len(review_pairs),
        },
    }
    return merged_graph, review


def _resolve_graph_path(value: str, enhanced: bool) -> Path:
    path = Path(value)
    if path.is_file():
        return path
    if path.is_dir():
        preferred = path / "knowledge" / (
            "knowledge_graph_enhanced.json" if enhanced else "knowledge_graph.json"
        )
        fallback = path / "knowledge" / "knowledge_graph.json"
        if preferred.exists():
            return preferred
        if fallback.exists():
            return fallback
    raise FileNotFoundError(f"Knowledge graph not found: {value}")


def _load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError(f"Graph must be a JSON object: {path}")
    return data


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Merge two knowledge graphs with conservative entity reconciliation",
    )
    parser.add_argument("--graph-a", required=True, help="Graph JSON path or client directory")
    parser.add_argument("--graph-b", required=True, help="Graph JSON path or client directory")
    parser.add_argument("--output", required=True, help="Output merged graph JSON path")
    parser.add_argument("--review-output", default="", help="Optional entity merge review JSON path")
    parser.add_argument("--env-file", default=".env", help="Config file path, default: .env")
    parser.add_argument("--enhanced", action="store_true", help="Prefer knowledge_graph_enhanced.json")
    parser.add_argument("--auto-threshold", type=float, default=0.90)
    parser.add_argument("--review-threshold", type=float, default=0.72)
    parser.add_argument("--no-llm-review", action="store_true", help="Disable LLM confirmation for borderline entity pairs")
    parser.add_argument("--llm-model", "--model", dest="llm_model", default="", help="LLM model for borderline entity review")
    parser.add_argument("--llm-base-url", "--base-url", dest="llm_base_url", default="", help="LLM base URL for borderline entity review")
    parser.add_argument("--llm-api-key", "--api-key", dest="llm_api_key", default="", help="LLM API key for borderline entity review")
    parser.add_argument("--llm-batch-size", type=int, default=8, help="Borderline pair batch size for LLM review")
    args = parser.parse_args()

    load_dotenv(Path(args.env_file).resolve())
    args.llm_base_url = args.llm_base_url or env_value("DOC2GEO_API_URL", env_value("LLM_BASE_URL"))
    args.llm_api_key = args.llm_api_key or env_value("DOC2GEO_API_KEY", env_value("LLM_API_KEY"))
    args.llm_model = args.llm_model or env_value("DOC2GEO_MODEL", env_value("LLM_MODEL"))

    path_a = _resolve_graph_path(args.graph_a, args.enhanced)
    path_b = _resolve_graph_path(args.graph_b, args.enhanced)
    graph_a = _load_json(path_a)
    graph_b = _load_json(path_b)
    merged, review = merge_graphs(
        graph_a,
        graph_b,
        source_a=str(path_a),
        source_b=str(path_b),
        auto_threshold=args.auto_threshold,
        review_threshold=args.review_threshold,
        llm_review=not args.no_llm_review,
        llm_model=args.llm_model or None,
        llm_base_url=args.llm_base_url or None,
        llm_api_key=args.llm_api_key or None,
        llm_batch_size=args.llm_batch_size,
    )

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(merged, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    if args.review_output:
        review_path = Path(args.review_output)
    else:
        review_path = output.with_name(output.stem + "_review.json")
    review_path.write_text(
        json.dumps(review, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    stats = review["stats"]
    print(f"Merge complete: {output}")
    print(f"  entities: {stats['input_entities_a']} + {stats['input_entities_b']} -> {stats['output_entities']}")
    print(f"  edges: {stats['input_edges_a']} + {stats['input_edges_b']} -> {stats['output_edges']}")
    print(f"  auto entity merges: {len(review['auto_entity_merges'])}")
    print(f"  llm reviewed pairs: {len(review.get('llm_reviewed_pairs', []))}")
    print(f"  review pairs: {len(review['review_entity_pairs'])}")
    print(f"  unresolved edges: {len(review['unresolved_edges'])}")
    print(f"  review file: {review_path}")


if __name__ == "__main__":
    main()

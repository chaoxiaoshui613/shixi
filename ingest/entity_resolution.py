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


@dataclass
class _Record:
    id: str
    name: str
    entity_type: str
    description: str
    aliases: set[str]
    evidence: list[str]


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
            if len(name_left) < 3 or len(name_right) < 3:
                continue
            ratio = SequenceMatcher(None, name_left, name_right).ratio()
            overlap = _char_jaccard(name_left, name_right)
            contains = name_left in name_right or name_right in name_left
            shared_bigrams = {
                name_left[pos:pos + 2]
                for pos in range(len(name_left) - 1)
            } & {
                name_right[pos:pos + 2]
                for pos in range(len(name_right) - 1)
            }
            if (
                (contains and min(len(name_left), len(name_right)) >= 4)
                or ratio >= 0.80
                or (overlap >= 0.52 and len(shared_bigrams) >= 1)
                or (ratio >= 0.55 and len(shared_bigrams) >= 1)
            ):
                pairs.append({
                    "a_id": left.id,
                    "b_id": right.id,
                    "reason": "name-or-definition-similarity",
                    "auto": False,
                    "score": round(max(ratio, overlap), 4),
                })
    max_pairs = int(os.environ.get("DOC2GEO_ENTITY_RESOLUTION_MAX_CANDIDATES", "80"))
    pairs.sort(key=lambda pair: (not pair["auto"], -pair["score"], pair["a_id"], pair["b_id"]))
    return pairs[:max(1, max_pairs)]


_REVIEW_SYSTEM = """You are a conservative entity identity reviewer for a knowledge graph.
For every pair choose exactly one decision:
- same_entity: both names refer to the same reusable entity; select one provided ID as canonical.
- broader_narrower: one is a parent/subtype, capability/resource distinction, standard/certification distinction, or otherwise related but not identical.
- distinct: different entities.
Use the descriptions and source evidence, not only string similarity. Never merge a metric/value phrase with a reusable concept. Never merge a standard with a certification just because their names overlap.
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
            approved = decision == "same_entity" and confidence in {"high", "medium"} and canonical_id
            decisions.append({
                **pair,
                "decision": decision if approved or decision != "same_entity" else "distinct",
                "canonical_id": canonical_id if approved else "",
                "confidence": confidence if confidence in {"high", "medium", "low"} else "low",
                "reason": str(item.get("reason", "")).strip() or (f"llm_error: {error}" if not reviewed else "insufficient evidence"),
                "source": "llm",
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


def _prefer_record(left: _Record, right: _Record) -> _Record:
    rank = {"product": 0, "jargon": 1, "acronym": 2, "concept": 3, "contact": 4, "term": 5}
    def score(record: _Record) -> tuple[int, int, int]:
        generic = 1 if _GENERIC_SUFFIX_RE.fullmatch(record.name) else 0
        return (rank.get(record.entity_type, 6), generic, -len(normalize_entity_key(record.name)))
    return min((left, right), key=score)


def _mapping_from_decisions(records: dict[str, _Record], decisions: list[dict[str, Any]]) -> dict[str, str]:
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
            canonical = _prefer_record(records[left], records[right]).id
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
    mapping = _mapping_from_decisions(records, decisions)

    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for entity in entities:
        entity_id = str(entity.get("id", ""))
        grouped[mapping.get(entity_id, entity_id)].append(entity)
    merged_entities: list[dict[str, Any]] = []
    for canonical_id, members in grouped.items():
        canonical = next((item for item in members if item.get("id") == canonical_id), members[0])
        merged = dict(canonical)
        observations: list[str] = []
        aliases: set[str] = set()
        for member in members:
            observations.extend(str(value) for value in member.get("observations", []) or [] if str(value).strip())
            aliases.update(aliases_from_observations(member.get("observations", [])))
            if member.get("id") != canonical_id:
                aliases.add(str(member.get("name", "")))
        aliases.discard(str(canonical.get("name", "")))
        if aliases:
            observations.append(f"变体: {', '.join(sorted(aliases))}")
        merged["observations"] = list(dict.fromkeys(observations))
        merged_entities.append(merged)

    merged_edges: dict[tuple[str, str, str], dict[str, Any]] = {}
    for edge in edges:
        if edge.get("relation") == "has_variant":
            continue
        source = str(edge.get("source", ""))
        target = str(edge.get("target", ""))
        source = mapping.get(
            source,
            alias_index.get(normalize_entity_key(source), source),
        )
        target = (
            target
            if target == "__text__"
            else mapping.get(
                target,
                alias_index.get(normalize_entity_key(target), target),
            )
        )
        if not source or not target or source == target:
            continue
        key = (source, str(edge.get("relation", "")).lower(), target)
        rewritten = dict(edge)
        rewritten["source"], rewritten["target"] = source, target
        rewritten["id"] = f"{source}:{rewritten['relation']}:{target}"
        existing = merged_edges.get(key)
        if not existing:
            merged_edges[key] = rewritten
        else:
            if len(str(rewritten.get("context", ""))) > len(str(existing.get("context", ""))):
                existing["context"] = rewritten.get("context", "")
            existing["source_file"] = _merge_csv_text(existing.get("source_file", ""), rewritten.get("source_file", ""))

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

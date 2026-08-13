"""Create conservative repair candidates for rejected AI-generated relations.

Rejected edges are never overwritten.  This stage may only reverse the two
original endpoints and/or change the relation type, then marks the candidate
as ``pending`` for a second independent audit.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

from ingest.llm.client import LLMClient, get_reasoning_effort


VALID_RELATIONS = {
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "certifies", "requires", "synonym_of",
    "deployed_in", "competes_with", "has_variant", "has_definition",
}


def _extract_json(text: str) -> dict[str, Any]:
    text = text.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        text = "\n".join(lines[1:-1]).strip()
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start < 0 or end <= start:
            print(f"  [WARN] _extract_json: JSON 解析失败 (first 200 chars: {text[:200]})")
            return {}
        try:
            data = json.loads(text[start:end + 1])
        except json.JSONDecodeError:
            print(f"  [WARN] _extract_json: JSON 恢复失败 (first 200 chars: {text[:200]})")
            return {}
    return data if isinstance(data, dict) else {}


def _entity_summary(entity: dict[str, Any]) -> str:
    observations = "; ".join(entity.get("observations", [])[:3])
    return f"id={entity.get('id', '')}; name={entity.get('name', '')}; type={entity.get('type', '')}; evidence={observations[:500]}"


def _candidate_id(original_id: str, source: str, relation: str, target: str) -> str:
    raw = f"{original_id}|{source}|{relation}|{target}".encode("utf-8")
    return f"repair_{hashlib.sha1(raw).hexdigest()[:16]}"


def _shorten(text: str, limit: int = 180) -> str:
    value = " ".join(str(text or "").split())
    if len(value) <= limit:
        return value
    return value[: max(0, limit - 1)] + "…"


def _entity_context_block(
    kg: dict[str, Any],
    entity_map: dict[str, dict[str, Any]],
    entity_id: str,
    max_observations: int = 4,
    max_relations: int = 4,
) -> str:
    entity = entity_map.get(entity_id, {})
    if not entity:
        return f"id={entity_id}; name=; type="

    name = entity.get("name", "")
    entity_type = entity.get("type", "")
    lines = [f"id={entity.get('id', '')}; name={name}; type={entity_type}"]

    observations = [str(obs).strip() for obs in (entity.get("observations", []) or []) if str(obs).strip()]
    if observations:
        lines.append("observations:")
        for obs in observations[:max_observations]:
            lines.append(f"  - {_shorten(obs)}")

    relations: list[str] = []
    for edge in kg.get("edges", []):
        if edge.get("source") == entity_id and edge.get("target") != "__text__":
            other = entity_map.get(edge.get("target", ""), {})
            other_name = other.get("name", "") or other.get("id", "")
            relations.append(
                f"  - out {edge.get('relation', '')} -> {other_name}; context={_shorten(edge.get('context', ''), 140)}"
            )
        elif edge.get("target") == entity_id and edge.get("source") != "__text__":
            other = entity_map.get(edge.get("source", ""), {})
            other_name = other.get("name", "") or other.get("id", "")
            relations.append(
                f"  - in {edge.get('relation', '')} <- {other_name}; context={_shorten(edge.get('context', ''), 140)}"
            )
    if relations:
        lines.append("local_relations:")
        lines.extend(relations[:max_relations])

    return "\n".join(lines)


def repair_rejected_relations(
    client_dir: str,
    model: str | None = None,
    base_url: str | None = None,
    api_key: str | None = None,
    limit: int = 0,
) -> dict[str, int]:
    """Generate bounded repair candidates and write them to the enhanced KG."""
    enhanced_path = Path(client_dir) / "knowledge" / "knowledge_graph_enhanced.json"
    report_path = Path(client_dir) / "knowledge" / "knowledge_graph_repair_report.json"
    with enhanced_path.open("r", encoding="utf-8") as fp:
        kg = json.load(fp)

    entity_map = {}
    for entity in kg.get("entities", []):
        entity_map[entity.get("id", "")] = entity
        entity_map.setdefault(entity.get("name", ""), entity)

    rejected = [
        edge for edge in kg.get("edges", [])
        if edge.get("audit_verdict") == "reject" and not edge.get("repair_status")
    ]
    if limit:
        rejected = rejected[:limit]

    print(f"Repair candidates: {len(rejected)} rejected edge(s)")
    llm = LLMClient(model=model, base_url=base_url, api_key=api_key)
    reasoning_effort = get_reasoning_effort("REPAIR_RELATIONS", "none")
    existing = {
        (edge.get("source"), edge.get("relation"), edge.get("target"))
        for edge in kg.get("edges", [])
        if edge.get("audit_verdict") != "reject"
    }
    repaired = 0
    dropped = 0
    report_items: list[dict[str, Any]] = []

    system = """You repair rejected knowledge-graph relations conservatively.
Use only the two existing endpoint IDs supplied by the user. You may reverse
their direction and/or choose a different allowed relation. Base your decision
only on the evidence blocks in the prompt: source entity evidence, target entity
evidence, original rejected context, and audit reason. If the evidence does not
directly support a corrected relation, choose drop. Never infer a relation from
general domain knowledge, product category, or loose co-occurrence.
Return only JSON."""

    for index, edge in enumerate(rejected, start=1):
        source = edge.get("source", "")
        target = edge.get("target", "")
        source_entity = entity_map.get(source, {})
        target_entity = entity_map.get(target, {})
        original_id = edge.get("id") or _candidate_id("", source, edge.get("relation", ""), target)
        prompt = f"""Rejected edge:
source={source}
relation={edge.get("relation", "")}
target={target}
audit_reason={_shorten(edge.get("audit_reason", ""), 240)}
original_context={_shorten(edge.get("context", ""), 240)}

Source entity evidence:
{_entity_context_block(kg, entity_map, source)}

Target entity evidence:
{_entity_context_block(kg, entity_map, target)}

Allowed relations: {", ".join(sorted(VALID_RELATIONS))}

Return exactly one JSON object:
{{"action":"replace"|"drop","source":"<endpoint id>","relation":"<allowed relation>","target":"<endpoint id>","reason":"<brief evidence-based reason>"}}

For action=replace, source and target must be the two supplied endpoint IDs,
each used once. For action=drop, omit the other fields."""
        print(f"  [{index}/{len(rejected)}] {source} --[{edge.get('relation', '')}]--> {target} ...", end=" ", flush=True)
        try:
            llm_resp = llm.chat(
                system=system,
                user=prompt,
                max_tokens=512,
                reasoning_effort=reasoning_effort,
            )
            response = llm_resp.content
            if not response.strip():
                print("(empty, retry 2K) ", end="", flush=True)
                llm_resp = llm.chat(
                    system=system,
                    user=prompt,
                    max_tokens=2048,
                    reasoning_effort=reasoning_effort,
                )
                response = llm_resp.content
            decision = _extract_json(response)
        except Exception as exc:
            edge["repair_status"] = "failed"
            edge["repair_error"] = str(exc)
            report_items.append({"edge_id": original_id, "action": "failed", "reason": str(exc)})
            print(f"failed: {exc}")
            continue

        if decision.get("action") != "replace":
            edge["repair_status"] = "dropped"
            edge["repair_reason"] = decision.get("reason", "No safe repair candidate")
            report_items.append({"edge_id": original_id, "action": "drop", "reason": edge["repair_reason"]})
            dropped += 1
            print("drop")
            continue

        new_source = str(decision.get("source", ""))
        new_target = str(decision.get("target", ""))
        new_relation = str(decision.get("relation", ""))
        valid_endpoints = {source, target}
        signature = (new_source, new_relation, new_target)
        if (
            {new_source, new_target} != valid_endpoints
            or new_source == new_target
            or new_relation not in VALID_RELATIONS
            or signature in existing
        ):
            edge["repair_status"] = "dropped"
            edge["repair_reason"] = "Repair candidate failed endpoint, relation, or duplicate validation"
            report_items.append({"edge_id": original_id, "action": "drop", "reason": edge["repair_reason"]})
            dropped += 1
            print("drop (invalid candidate)")
            continue

        candidate = {
            "id": _candidate_id(original_id, new_source, new_relation, new_target),
            "source": new_source,
            "relation": new_relation,
            "target": new_target,
            "confidence": "ai_repaired",
            "source_file": "audit_repair",
            "context": edge.get("context", ""),
            "repair_of": original_id,
            "repair_reason": decision.get("reason", ""),
            "repair_model": llm.model,
            "audit_verdict": "pending",
        }
        kg["edges"].append(candidate)
        existing.add(signature)
        edge["repair_status"] = "candidate_created"
        edge["repair_edge_id"] = candidate["id"]
        report_items.append({"edge_id": original_id, "action": "replace", "candidate": candidate})
        repaired += 1
        print(f"candidate: {new_source} --[{new_relation}]--> {new_target}")

    meta = kg.setdefault("meta", {})
    meta["repair_candidates_created"] = repaired
    meta["repair_candidates_dropped"] = dropped
    with enhanced_path.open("w", encoding="utf-8") as fp:
        json.dump(kg, fp, ensure_ascii=False, indent=2)
    with report_path.open("w", encoding="utf-8") as fp:
        json.dump({"items": report_items, "created": repaired, "dropped": dropped}, fp, ensure_ascii=False, indent=2)

    print(f"Repair complete: {repaired} candidate(s), {dropped} dropped")
    return {"created": repaired, "dropped": dropped}


def main() -> None:
    parser = argparse.ArgumentParser(description="Create repair candidates for rejected relation edges")
    parser.add_argument("--client-dir", required=True)
    parser.add_argument("--model", default=None)
    parser.add_argument("--base-url", default=None, help="OpenAI-compatible API base URL")
    parser.add_argument("--api-key", default=None, help="API key for the repair model")
    parser.add_argument("--limit", type=int, default=0)
    args = parser.parse_args()
    repair_rejected_relations(
        args.client_dir,
        model=args.model,
        base_url=args.base_url,
        api_key=args.api_key,
        limit=args.limit,
    )


if __name__ == "__main__":
    main()

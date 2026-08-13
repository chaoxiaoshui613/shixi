"""Merge two knowledge graphs into one unified graph.

Usage:
    python merge_kg.py --client-a clients/songliangtest_8_10_newprompt \
                       --client-b clients/songliangtest_8_10_newprompt_compare \
                       --output-dir clients/songliangtest_8_10_merged

    # Use enhanced graphs (with gap-fill edges)
    python merge_kg.py --client-a clients/A --client-b clients/B --enhanced \
                       --output-dir clients/merged

    # Adjust fuzzy matching threshold
    python merge_kg.py --client-a clients/A --client-b clients/B --threshold 0.6 \
                       --output-dir clients/merged
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from difflib import SequenceMatcher
from pathlib import Path
from datetime import datetime


# ── Data loading ──────────────────────────────────────────────

def load_kg(client_dir: str, enhanced: bool = False) -> dict:
    kd = Path(client_dir) / "knowledge"
    fname = "knowledge_graph_enhanced.json" if enhanced else "knowledge_graph.json"
    path = kd / fname
    if not path.exists():
        print(f"[ERROR] {path} not found")
        sys.exit(1)
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ── Fuzzy matching (reused from compare_kg.py) ────────────────

def _string_similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a, b).ratio()


def _containment_similarity(a: str, b: str) -> float:
    if a == b:
        return 1.0
    if a in b or b in a:
        shorter = min(len(a), len(b))
        longer = max(len(a), len(b))
        return shorter / longer if longer > 0 else 0.0
    return 0.0


def _best_similarity(a: str, b: str) -> float:
    return max(_string_similarity(a, b), _containment_similarity(a, b))


def fuzzy_pair_entities(only_a: list[str], only_b: list[str],
                        threshold: float = 0.5) -> list[tuple[str, str, float]]:
    """Greedy best-matching pairs. Returns [(name_a, name_b, sim)] sorted by sim desc."""
    candidates = []
    for a in only_a:
        for b in only_b:
            sim = _best_similarity(a, b)
            if sim >= threshold:
                candidates.append((sim, a, b))
    candidates.sort(reverse=True)
    used_a: set[str] = set()
    used_b: set[str] = set()
    pairs = []
    for sim, a, b in candidates:
        if a in used_a or b in used_b:
            continue
        pairs.append((a, b, sim))
        used_a.add(a)
        used_b.add(b)
    return pairs


# ── Confidence priority ───────────────────────────────────────

CONFIDENCE_RANK = {
    "high": 5,
    "medium": 4,
    "ai_generated": 3,
    "ai_repaired": 2,
    "low": 1,
}


def confidence_rank(conf: str) -> int:
    return CONFIDENCE_RANK.get(conf, 0)


# ── Entity merge ──────────────────────────────────────────────

def merge_entities(kg_a: dict, kg_b: dict, threshold: float) -> tuple[list[dict], dict, dict]:
    """Merge entities from two graphs.

    Returns:
        merged_entities: list of merged entity dicts
        id_map_a: {original_id_a -> merged_id}
        id_map_b: {original_id_b -> merged_id}
    """
    ents_a = kg_a.get("entities", [])
    ents_b = kg_b.get("entities", [])

    # Build name -> entity maps (case-insensitive)
    name_map_a: dict[str, dict] = {}
    for e in ents_a:
        key = e["name"].strip().lower()
        if key not in name_map_a:
            name_map_a[key] = e

    name_map_b: dict[str, dict] = {}
    for e in ents_b:
        key = e["name"].strip().lower()
        if key not in name_map_b:
            name_map_b[key] = e

    names_a = set(name_map_a.keys())
    names_b = set(name_map_b.keys())
    shared = names_a & names_b
    only_a = names_a - names_b
    only_b = names_b - names_a

    # Fuzzy pair the non-shared entities
    fuzzy_pairs = fuzzy_pair_entities(sorted(only_a), sorted(only_b), threshold)

    # Build ID maps
    id_map_a: dict[str, str] = {}
    id_map_b: dict[str, str] = {}
    merged_entities: list[dict] = []

    # 1) Exact matches — use A's entity as base, merge B's observations
    for name in sorted(shared):
        ea = name_map_a[name]
        eb = name_map_b[name]
        merged_id = ea["id"]
        merged_obs = _dedup_observations(ea.get("observations", []), eb.get("observations", []))
        merged_type = ea.get("type", eb.get("type", "term"))
        merged_entities.append({
            "id": merged_id,
            "name": ea["name"],
            "type": merged_type,
            "observations": merged_obs,
        })
        id_map_a[ea["id"]] = merged_id
        id_map_b[eb["id"]] = merged_id

    # 2) Fuzzy matches — use shorter name as canonical, merge observations
    for name_a, name_b, sim in fuzzy_pairs:
        ea = name_map_a[name_a]
        eb = name_map_b[name_b]
        # Use shorter name as canonical
        if len(ea["name"]) <= len(eb["name"]):
            canonical_name = ea["name"]
            merged_id = ea["id"]
            merged_type = ea.get("type", eb.get("type", "term"))
        else:
            canonical_name = eb["name"]
            merged_id = eb["id"]
            merged_type = eb.get("type", ea.get("type", "term"))

        merged_obs = _dedup_observations(ea.get("observations", []), eb.get("observations", []))
        merged_entities.append({
            "id": merged_id,
            "name": canonical_name,
            "type": merged_type,
            "observations": merged_obs,
            "_merged_from": f"{ea['name']} + {eb['name']} (sim={sim:.2f})",
        })
        id_map_a[ea["id"]] = merged_id
        id_map_b[eb["id"]] = merged_id

    # 3) Remaining A-only entities
    paired_a = {p[0] for p in fuzzy_pairs}
    for name in sorted(only_a - paired_a):
        ea = name_map_a[name]
        merged_id = ea["id"]
        merged_entities.append(dict(ea))
        id_map_a[ea["id"]] = merged_id

    # 4) Remaining B-only entities (prefix ID if collision)
    paired_b = {p[1] for p in fuzzy_pairs}
    existing_ids = {e["id"] for e in merged_entities}
    for name in sorted(only_b - paired_b):
        eb = name_map_b[name]
        merged_id = eb["id"]
        if merged_id in existing_ids:
            merged_id = f"b_{merged_id}"
            existing_ids.add(merged_id)
        else:
            existing_ids.add(merged_id)
        entity_copy = dict(eb)
        entity_copy["id"] = merged_id
        merged_entities.append(entity_copy)
        id_map_b[eb["id"]] = merged_id

    return merged_entities, id_map_a, id_map_b


def _dedup_observations(obs_a: list[str], obs_b: list[str]) -> list[str]:
    """Merge two observation lists, deduplicating by exact match (case-insensitive)."""
    seen: set[str] = set()
    result: list[str] = []
    for obs in obs_a + obs_b:
        key = obs.strip().lower()
        if key not in seen:
            seen.add(key)
            result.append(obs)
    return result


# ── Edge merge ────────────────────────────────────────────────

def merge_edges(kg_a: dict, kg_b: dict,
                id_map_a: dict[str, str],
                id_map_b: dict[str, str]) -> list[dict]:
    """Merge edges from two graphs, deduplicating by (source, relation, target)."""
    edge_index: dict[tuple[str, str, str], dict] = {}

    def _add_edge(edge: dict, src_map: dict[str, str], source_label: str):
        src_id = edge.get("source", "")
        tgt_id = edge.get("target", "")
        rel = edge.get("relation", "").strip().lower()

        mapped_src = src_map.get(src_id, src_id)
        mapped_tgt = src_map.get(tgt_id, tgt_id)

        # Skip edges to unmapped __text__ — keep as-is
        if tgt_id == "__text__":
            mapped_tgt = "__text__"

        triple = (mapped_src, rel, mapped_tgt)

        if triple in edge_index:
            # Merge: keep higher confidence, combine context
            existing = edge_index[triple]
            if confidence_rank(edge.get("confidence", "")) > confidence_rank(existing.get("confidence", "")):
                # Replace with higher confidence edge
                base = dict(edge)
                base["source"] = mapped_src
                base["target"] = mapped_tgt
                base["_sources"] = existing.get("_sources", "") + "," + source_label
                # Merge context
                ctx_existing = existing.get("context", "")
                ctx_new = edge.get("context", "")
                if ctx_existing and ctx_new and ctx_existing != ctx_new:
                    base["context"] = ctx_existing + " | " + ctx_new
                elif ctx_new:
                    base["context"] = ctx_new
                else:
                    base["context"] = ctx_existing
                edge_index[triple] = base
            else:
                # Keep existing, but merge context
                ctx_existing = existing.get("context", "")
                ctx_new = edge.get("context", "")
                if ctx_existing and ctx_new and ctx_existing != ctx_new:
                    existing["context"] = ctx_existing + " | " + ctx_new
                existing["_sources"] = existing.get("_sources", source_label) + "," + source_label
        else:
            new_edge = dict(edge)
            new_edge["source"] = mapped_src
            new_edge["target"] = mapped_tgt
            new_edge["id"] = _edge_id(mapped_src, rel, mapped_tgt)
            new_edge["_sources"] = source_label
            edge_index[triple] = new_edge

    for edge in kg_a.get("edges", []):
        _add_edge(edge, id_map_a, "A")

    for edge in kg_b.get("edges", []):
        _add_edge(edge, id_map_b, "B")

    # Clean up: remove _sources field, keep audit_verdict if present
    result = []
    for edge in edge_index.values():
        edge.pop("_sources", None)
        result.append(edge)

    return result


def _edge_id(source: str, relation: str, target: str) -> str:
    raw = f"{source}|{relation}|{target}".encode("utf-8")
    return f"merged_{hashlib.sha1(raw).hexdigest()[:12]}"


# ── Main ──────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Merge two knowledge graphs into one")
    parser.add_argument("--client-a", required=True, help="Client directory A (primary)")
    parser.add_argument("--client-b", required=True, help="Client directory B (secondary)")
    parser.add_argument("--enhanced", action="store_true",
                        help="Use enhanced graphs (with gap-fill edges)")
    parser.add_argument("--threshold", type=float, default=0.5,
                        help="Fuzzy matching threshold for entity names (default: 0.5)")
    parser.add_argument("--output-dir", required=True,
                        help="Output client directory for merged graph")
    args = parser.parse_args()

    name_a = Path(args.client_a).name
    name_b = Path(args.client_b).name

    print(f"加载知识图谱 A: {name_a}")
    kg_a = load_kg(args.client_a, enhanced=args.enhanced)
    print(f"  实体: {len(kg_a.get('entities', []))}  边: {len(kg_a.get('edges', []))}")

    print(f"加载知识图谱 B: {name_b}")
    kg_b = load_kg(args.client_b, enhanced=args.enhanced)
    print(f"  实体: {len(kg_b.get('entities', []))}  边: {len(kg_b.get('edges', []))}")

    # Merge entities
    print(f"\n合并实体 (模糊匹配阈值: {args.threshold})...")
    merged_entities, id_map_a, id_map_b = merge_entities(kg_a, kg_b, args.threshold)

    # Count merge stats
    exact_count = len(set(id_map_a.keys()) & set(id_map_a.values()))  # entities that kept their A id
    fuzzy_merged = sum(1 for e in merged_entities if "_merged_from" in e)
    a_only = len([e for e in merged_entities if "_merged_from" not in e and e["id"] in id_map_a.values() and e["id"] not in id_map_b.values()])
    b_only = len([e for e in merged_entities if e["id"].startswith("b_")])

    # Clean up _merged_from field
    for e in merged_entities:
        e.pop("_merged_from", None)

    print(f"  合并后实体: {len(merged_entities)}")
    print(f"    精确匹配合并: {exact_count - fuzzy_merged}")
    print(f"    模糊匹配合并: {fuzzy_merged}")
    print(f"    仅A独有: {a_only}")
    print(f"    仅B独有: {b_only}")

    # Merge edges
    print(f"\n合并边...")
    merged_edges = merge_edges(kg_a, kg_b, id_map_a, id_map_b)
    print(f"  合并后边: {len(merged_edges)}")
    print(f"    A原始边: {len(kg_a.get('edges', []))}")
    print(f"    B原始边: {len(kg_b.get('edges', []))}")
    print(f"    去重消除: {len(kg_a.get('edges', [])) + len(kg_b.get('edges', [])) - len(merged_edges)}")

    # Build merged graph
    merged_kg = {
        "meta": {
            "format_version": "1.0",
            "merged_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "source_a": name_a,
            "source_b": name_b,
            "enhanced": args.enhanced,
            "fuzzy_threshold": args.threshold,
            "entity_count": len(merged_entities),
            "edge_count": len(merged_edges),
            "entity_count_a": len(kg_a.get("entities", [])),
            "entity_count_b": len(kg_b.get("entities", [])),
            "edge_count_a": len(kg_a.get("edges", [])),
            "edge_count_b": len(kg_b.get("edges", [])),
            "fuzzy_merged_entities": fuzzy_merged,
        },
        "entities": merged_entities,
        "edges": merged_edges,
    }

    # Save
    output_kd = Path(args.output_dir) / "knowledge"
    output_kd.mkdir(parents=True, exist_ok=True)
    output_path = output_kd / "knowledge_graph_merged.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(merged_kg, f, ensure_ascii=False, indent=2)

    print(f"\n✅ 合并完成!")
    print(f"  输出: {output_path}")
    print(f"  实体: {len(merged_entities)}  边: {len(merged_edges)}")

    # Also save as enhanced for pipeline compatibility
    enhanced_path = output_kd / "knowledge_graph_enhanced.json"
    with open(enhanced_path, "w", encoding="utf-8") as f:
        json.dump(merged_kg, f, ensure_ascii=False, indent=2)
    print(f"  副本: {enhanced_path} (用于pipeline兼容)")


if __name__ == "__main__":
    main()

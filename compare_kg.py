"""Quantitative comparison of two knowledge graphs.

Usage:
    python compare_kg.py --client-a clients/songliangtest_8_10_prompt1 \
                         --client-b clients/songliangtest_8_10_prompt1_compare

    # Compare enhanced graphs (with gap-fill edges)
    python compare_kg.py --client-a clients/A --client-b clients/B --enhanced

    # Show detailed diff lists (unique entities/edges)
    python compare_kg.py --client-a clients/A --client-b clients/B --verbose
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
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
        kg = json.load(f)
    _validate_kg_schema(kg, path)
    return kg


def load_kg_file(file_path: str) -> dict:
    """Load a knowledge graph from a direct file path."""
    path = Path(file_path)
    if not path.exists():
        print(f"[ERROR] {path} not found")
        sys.exit(1)
    with open(path, encoding="utf-8") as f:
        kg = json.load(f)
    _validate_kg_schema(kg, path)
    return kg


def _validate_kg_schema(kg: dict, path: Path) -> None:
    if not isinstance(kg, dict):
        print(f"[ERROR] {path} is not a JSON object")
        sys.exit(1)
    missing = [key for key in ("entities", "edges") if key not in kg]
    if missing:
        print(
            f"[ERROR] {path} is not a knowledge graph file; missing keys: {', '.join(missing)}"
        )
        sys.exit(1)


# ── Entity helpers ────────────────────────────────────────────

def entity_name_set(kg: dict) -> set[str]:
    return {e["name"].strip().lower() for e in kg.get("entities", [])}


def entity_map(kg: dict) -> dict[str, dict]:
    return {e["name"].strip().lower(): e for e in kg.get("entities", [])}


def entity_type_dist(kg: dict) -> Counter:
    return Counter(e.get("type", "unknown") for e in kg.get("entities", []))


# ── Edge helpers ──────────────────────────────────────────────

def edge_triple_set(kg: dict, name_map: dict[str, str] | None = None) -> set[tuple[str, str, str]]:
    """Return set of (source_name, relation, target_name) triples.

    If name_map is provided, entity names are normalized through the map
    before creating triples. This allows fuzzy-matched entity pairs
    (e.g. "cpaas" ↔ "cpaas平台") to produce matching edge triples.

    Self-loop edges (source == target after normalization) and __text__
    pseudo-entity edges (has_definition target) are excluded — they are
    not meaningful entity-to-entity relationships.
    """
    name_by_id = {e["id"]: e["name"].strip().lower() for e in kg.get("entities", [])}
    triples = set()
    for edge in kg.get("edges", []):
        src = name_by_id.get(edge.get("source", ""), edge.get("source", "").lower())
        tgt = name_by_id.get(edge.get("target", ""), edge.get("target", "").lower())
        rel = edge.get("relation", "").strip().lower()
        if name_map:
            src = name_map.get(src, src)
            tgt = name_map.get(tgt, tgt)
        # Filter self-loops (including those created by name normalization)
        if src == tgt:
            continue
        # Filter __text__ pseudo-entity edges (definition text placeholders)
        if src == "__text__" or tgt == "__text__":
            continue
        triples.add((src, rel, tgt))
    return triples


def _is_meaningful_edge(src: str, tgt: str) -> bool:
    """Check if an edge is a meaningful entity-to-entity relationship.

    Excludes self-loops and __text__ pseudo-entity edges.
    """
    if src == tgt:
        return False
    if src == "__text__" or tgt == "__text__":
        return False
    return True


def _edge_names(kg: dict, edge: dict) -> tuple[str, str]:
    """Resolve (source_name, target_name) from an edge via entity id map."""
    name_by_id = {e["id"]: e["name"].strip().lower() for e in kg.get("entities", [])}
    src = name_by_id.get(edge.get("source", ""), edge.get("source", "").lower())
    tgt = name_by_id.get(edge.get("target", ""), edge.get("target", "").lower())
    return src, tgt


def edge_relation_dist(kg: dict) -> Counter:
    dist = Counter()
    for edge in kg.get("edges", []):
        src, tgt = _edge_names(kg, edge)
        if not _is_meaningful_edge(src, tgt):
            continue
        dist[edge.get("relation", "unknown")] += 1
    return dist


def edge_confidence_dist(kg: dict) -> Counter:
    dist = Counter()
    for edge in kg.get("edges", []):
        src, tgt = _edge_names(kg, edge)
        if not _is_meaningful_edge(src, tgt):
            continue
        dist[edge.get("confidence", "unknown")] += 1
    return dist


# ── Structural metrics ────────────────────────────────────────

def degree_map(kg: dict) -> dict[str, int]:
    """Compute degree (in + out) for each entity name."""
    degrees = defaultdict(int)
    for edge in kg.get("edges", []):
        src, tgt = _edge_names(kg, edge)
        if not _is_meaningful_edge(src, tgt):
            continue
        degrees[src] += 1
        degrees[tgt] += 1
    return dict(degrees)


def graph_density(num_entities: int, num_edges: int) -> float:
    if num_entities <= 1:
        return 0.0
    max_edges = num_entities * (num_entities - 1)
    return num_edges / max_edges if max_edges > 0 else 0.0


def connected_components(kg: dict) -> list[set[str]]:
    """Find connected components using union-find."""
    parent = {}

    def find(x):
        if x not in parent:
            parent[x] = x
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[rx] = ry

    for e in kg.get("entities", []):
        name = e["name"].strip().lower()
        if name == "__text__":
            continue
        find(name)

    for edge in kg.get("edges", []):
        src, tgt = _edge_names(kg, edge)
        if not _is_meaningful_edge(src, tgt):
            continue
        union(src, tgt)

    components = defaultdict(set)
    for name in parent:
        components[find(name)].add(name)
    return list(components.values())


def orphan_rate(kg: dict) -> float:
    entities = {e for e in entity_name_set(kg) if e != "__text__"}
    if not entities:
        return 0.0
    connected = set()
    for edge in kg.get("edges", []):
        src, tgt = _edge_names(kg, edge)
        if not _is_meaningful_edge(src, tgt):
            continue
        connected.add(src)
        connected.add(tgt)
    orphans = entities - connected
    return len(orphans) / len(entities)


# ── Similarity helpers ───────────────────────────────────────

def jaccard(a: set, b: set) -> float:
    if not a and not b:
        return 1.0
    union = a | b
    if not union:
        return 0.0
    return len(a & b) / len(union)


def distribution_similarity(dist_a: Counter, dist_b: Counter) -> float:
    """Bhattacharyya coefficient for distribution overlap (0-1, higher = more similar)."""
    all_keys = set(dist_a.keys()) | set(dist_b.keys())
    total_a = sum(dist_a.values()) or 1
    total_b = sum(dist_b.values()) or 1
    bc = 0.0
    for k in all_keys:
        p = dist_a.get(k, 0) / total_a
        q = dist_b.get(k, 0) / total_b
        bc += (p * q) ** 0.5
    return bc


def top_k_overlap(deg_a: dict[str, int], deg_b: dict[str, int], k: int = 20) -> float:
    top_a = set(sorted(deg_a, key=deg_a.get, reverse=True)[:k])
    top_b = set(sorted(deg_b, key=deg_b.get, reverse=True)[:k])
    return len(top_a & top_b) / k


# ── Semantic comparison ──────────────────────────────────────

def observation_overlap(map_a: dict, map_b: dict, shared_names: set[str]) -> dict:
    """Compare observations for shared entities."""
    total = len(shared_names)
    if total == 0:
        return {"avg_overlap": 0.0, "full_match": 0, "partial": 0, "no_match": 0}
    overlaps = []
    full = 0
    partial = 0
    none = 0
    for name in shared_names:
        obs_a = set(o.strip().lower() for o in map_a[name].get("observations", []))
        obs_b = set(o.strip().lower() for o in map_b[name].get("observations", []))
        if not obs_a and not obs_b:
            overlaps.append(1.0)
            full += 1
            continue
        ov = jaccard(obs_a, obs_b)
        overlaps.append(ov)
        if ov == 1.0:
            full += 1
        elif ov > 0:
            partial += 1
        else:
            none += 1
    return {
        "avg_overlap": sum(overlaps) / len(overlaps),
        "full_match": full,
        "partial": partial,
        "no_match": none,
    }


# ── Fuzzy pairing ─────────────────────────────────────────────

def _string_similarity(a: str, b: str) -> float:
    """Similarity ratio between two strings (0-1)."""
    return SequenceMatcher(None, a, b).ratio()


def _containment_similarity(a: str, b: str) -> float:
    """Check if one string is contained in the other (handles abbreviation cases)."""
    if a == b:
        return 1.0
    if a in b or b in a:
        shorter = min(len(a), len(b))
        longer = max(len(a), len(b))
        return shorter / longer if longer > 0 else 0.0
    return 0.0


def _best_similarity(a: str, b: str) -> float:
    """Take the max of sequence similarity and containment similarity."""
    return max(_string_similarity(a, b), _containment_similarity(a, b))


def fuzzy_pair_entities(only_a: set[str], only_b: set[str],
                        threshold: float = 0.5) -> list[tuple[str, str, float]]:
    """Find best-matching pairs between two entity name sets.

    Returns list of (name_a, name_b, similarity) sorted by similarity descending.
    Uses greedy matching: each entity is paired at most once.
    """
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


def _classify_diff(a: str, b: str, sim: float) -> str:
    """Classify the type of difference between two entity names."""
    if a in b or b in a:
        if len(a) > len(b):
            return "A是细化/B是泛化"
        else:
            return "A是泛化/B是细化"
    if sim > 0.9:
        return "仅差标点/空格"
    if sim > 0.3:
        return "表述差异"
    return "可能不同概念"


def build_name_map(
    fuzzy_pairs: list[tuple[str, str, float]],
    cross_pairs_a: list[tuple[str, str, float]],
    cross_pairs_b: list[tuple[str, str, float]],
) -> dict[str, str]:
    """Build entity name normalization map from fuzzy matching results.

    Maps both A and B entity names to a canonical (shortest) form so that
    fuzzy-matched entities produce identical names in edge triples.

    Args:
        fuzzy_pairs: (a_from_A, b_from_B, sim)
        cross_pairs_a: (a_from_A, b_from_B, sim)
        cross_pairs_b: (b_from_B, a_from_A, sim) — first element is from B

    Returns: {original_name -> canonical_name}
    """
    name_map: dict[str, str] = {}
    all_pairs = list(fuzzy_pairs) + list(cross_pairs_a) + list(cross_pairs_b)
    for a, b, _ in all_pairs:
        canonical = min(a, b, key=len)
        if a not in name_map:
            name_map[a] = canonical
        if b not in name_map:
            name_map[b] = canonical
    return name_map


# ── Main report ───────────────────────────────────────────────

def compare(kg_a: dict, kg_b: dict, verbose: bool = False,
            label_a: str = "Graph A", label_b: str = "Graph B") -> None:

    print("=" * 72)
    print(f"  知识图谱量化对比报告  {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 72)

    # ── Level 1: Entity ──────────────────────────────────────
    print("\n" + "─" * 72)
    print("  第一层：实体层评估")
    print("─" * 72)

    names_a = entity_name_set(kg_a)
    names_b = entity_name_set(kg_b)
    shared_names = names_a & names_b
    only_a = names_a - names_b
    only_b = names_b - names_a
    ent_jaccard = jaccard(names_a, names_b)

    type_a = entity_type_dist(kg_a)
    type_b = entity_type_dist(kg_b)
    type_sim = distribution_similarity(type_a, type_b)

    # Fuzzy pairing: first between only_a and only_b, then cross-match
    # remaining entities against the OTHER graph's full set (including shared)
    # to catch cases like "提供cpaas平台" matching "cpaas平台"
    fuzzy_pairs = fuzzy_pair_entities(only_a, only_b, threshold=0.5)

    # Cross-match A: remaining unpaired only_a vs full B set
    paired_a = {p[0] for p in fuzzy_pairs}
    remaining_a = only_a - paired_a
    cross_pairs_a = []
    if remaining_a:
        cross_pairs_a = fuzzy_pair_entities(remaining_a, names_b, threshold=0.5)
        cross_pairs_a = [(a, b, s) for a, b, s in cross_pairs_a if a != b]

    # Cross-match B: remaining unpaired only_b vs A entities NOT already paired
    # (exclude A entities already matched in fuzzy_pairs or cross_pairs_a to avoid double-matching)
    paired_b = {p[1] for p in fuzzy_pairs}
    remaining_b = only_b - paired_b
    used_a_entities = paired_a | {p[0] for p in cross_pairs_a}
    available_a = names_a - used_a_entities
    cross_pairs_b = []
    if remaining_b:
        cross_pairs_b = fuzzy_pair_entities(remaining_b, available_a, threshold=0.5)
        cross_pairs_b = [(a, b, s) for a, b, s in cross_pairs_b if a != b]

    # Adjusted Jaccard calculation:
    # - fuzzy_pairs (only_a ↔ only_b): each adds +1 shared, -1 union
    # - cross_pairs_a/cross_pairs_b where matched entity is in shared: -1 union only (duplicate variant)
    # - cross_pairs_a/cross_pairs_b where matched entity is in only_b/only_a: +1 shared, -1 union
    cross_a_shared = sum(1 for _, b, _ in cross_pairs_a if b in shared_names)
    cross_a_genuine = len(cross_pairs_a) - cross_a_shared
    cross_b_shared = sum(1 for _, b, _ in cross_pairs_b if b in shared_names)
    cross_b_genuine = len(cross_pairs_b) - cross_b_shared

    genuine_pairs = len(fuzzy_pairs) + cross_a_genuine + cross_b_genuine
    duplicate_pairs = cross_a_shared + cross_b_shared

    adjusted_shared = len(shared_names) + genuine_pairs
    adjusted_union = len(names_a | names_b) - genuine_pairs - duplicate_pairs
    ent_adjusted_jaccard = adjusted_shared / adjusted_union if adjusted_union > 0 else 0.0

    print(f"\n  {'指标':<28s} {label_a:<16s} {label_b:<16s} {'判定':<8s}")
    print(f"  {'─'*68}")
    print(f"  {'实体总数':<28s} {len(names_a):<16d} {len(names_b):<16d}")
    print(f"  {'共同实体(精确匹配)':<28s} {len(shared_names):<16d}")
    print(f"  {'模糊配对(仅A vs 仅B)':<28s} {len(fuzzy_pairs):<16d}")
    print(f"  {'交叉配对(A剩余 vs B全量)':<28s} {len(cross_pairs_a):<16d}")
    print(f"  {'交叉配对(B剩余 vs A全量)':<28s} {len(cross_pairs_b):<16d}")
    print(f"  {'仅A有(未配对)':<28s} {len(only_a) - len(cross_pairs_a) - len(fuzzy_pairs):<16d}")
    print(f"  {'仅B有(未配对)':<28s} {len(only_b) - len(cross_pairs_b) - len(fuzzy_pairs):<16d}")
    print(f"  {'实体名称 Jaccard':<28s} {ent_jaccard:<16.4f} {'':16s} {'PASS' if ent_jaccard > 0.70 else 'FAIL' if ent_jaccard < 0.50 else '~ WARN'}")
    print(f"  {'调整后 Jaccard(含模糊)':<28s} {ent_adjusted_jaccard:<16.4f} {'':16s} {'PASS' if ent_adjusted_jaccard > 0.70 else 'FAIL' if ent_adjusted_jaccard < 0.50 else '~ WARN'}")
    print(f"  {'类型分布相似度':<28s} {type_sim:<16.4f} {'':16s} {'PASS' if type_sim > 0.85 else 'FAIL' if type_sim < 0.70 else '~ WARN'}")

    print(f"\n  实体类型分布:")
    all_types = sorted(set(type_a.keys()) | set(type_b.keys()))
    print(f"  {'类型':<16s} {label_a:<12s} {label_b:<12s} {'A%':<8s} {'B%':<8s}")
    for t in all_types:
        ca = type_a.get(t, 0)
        cb = type_b.get(t, 0)
        pa = ca / len(names_a) * 100 if names_a else 0
        pb = cb / len(names_b) * 100 if names_b else 0
        print(f"  {t:<16s} {ca:<12d} {cb:<12d} {pa:<8.1f} {pb:<8.1f}")

    if verbose and (only_a or only_b):
        paired_a_all = {p[0] for p in fuzzy_pairs} | {p[0] for p in cross_pairs_a}
        paired_b_all = {p[1] for p in fuzzy_pairs} | {p[0] for p in cross_pairs_b}
        unpaired_a = only_a - paired_a_all
        unpaired_b = only_b - paired_b_all

        print(f"\n  ── 实体模糊配对分析 ──")
        print(f"  模糊配对: {len(fuzzy_pairs)} 对 | 交叉A→B: {len(cross_pairs_a)} 对 (其中重复变体: {cross_a_shared}) | 交叉B→A: {len(cross_pairs_b)} 对 (其中重复变体: {cross_b_shared})")
        print(f"  A端未配对: {len(unpaired_a)} | B端未配对: {len(unpaired_b)}")

        if fuzzy_pairs:
            print(f"\n  [模糊配对] {'A实体':<28s} ↔ {'B实体':<28s} {'相似度':<8s} {'差异类型'}")
            print(f"  {'─'*84}")
            for a, b, sim in fuzzy_pairs:
                diff_type = _classify_diff(a, b, sim)
                print(f"  {a:<28s} ↔ {b:<28s} {sim:<8.2f} {diff_type}")

        if cross_pairs_a:
            print(f"\n  [交叉A→B] {'A实体':<28s} ↔ {'B端已有实体':<28s} {'相似度':<8s} {'差异类型'}")
            print(f"  {'─'*84}")
            for a, b, sim in cross_pairs_a:
                diff_type = _classify_diff(a, b, sim)
                tag = " (重复变体)" if b in shared_names else ""
                print(f"  {a:<28s} ↔ {b:<28s} {sim:<8.2f} {diff_type}{tag}")

        if cross_pairs_b:
            print(f"\n  [交叉B→A] {'B实体':<28s} ↔ {'A端已有实体':<28s} {'相似度':<8s} {'差异类型'}")
            print(f"  {'─'*84}")
            for a, b, sim in cross_pairs_b:
                # a is from B, b is from A — swap for classification
                diff_type = _classify_diff(b, a, sim)
                tag = " (重复变体)" if b in shared_names else ""
                print(f"  {a:<28s} ↔ {b:<28s} {sim:<8.2f} {diff_type}{tag}")

        if unpaired_a:
            print(f"\n  A端未配对实体 ({len(unpaired_a)}):")
            for n in sorted(unpaired_a)[:30]:
                print(f"    → {n}")
            if len(unpaired_a) > 30:
                print(f"    ... 还有 {len(unpaired_a) - 30} 个")
        if unpaired_b:
            print(f"\n  B端未配对实体 ({len(unpaired_b)}):")
            for n in sorted(unpaired_b)[:30]:
                print(f"    ← {n}")
            if len(unpaired_b) > 30:
                print(f"    ... 还有 {len(unpaired_b) - 30} 个")

    # ── Level 2: Edge ────────────────────────────────────────
    print("\n" + "─" * 72)
    print("  第二层：关系层评估")
    print("─" * 72)

    edges_a = kg_a.get("edges", [])
    edges_b = kg_b.get("edges", [])

    # Build name normalization map from entity fuzzy matching
    name_map = build_name_map(fuzzy_pairs, cross_pairs_a, cross_pairs_b)

    # Raw triples (exact entity name matching)
    triples_a = edge_triple_set(kg_a)
    triples_b = edge_triple_set(kg_b)
    shared_triples = triples_a & triples_b
    only_triples_a = triples_a - triples_b
    only_triples_b = triples_b - triples_a
    edge_jaccard = jaccard(triples_a, triples_b)

    # Normalized triples (fuzzy-matched entity names unified)
    norm_triples_a = edge_triple_set(kg_a, name_map=name_map)
    norm_triples_b = edge_triple_set(kg_b, name_map=name_map)
    norm_shared = norm_triples_a & norm_triples_b
    norm_only_a = norm_triples_a - norm_triples_b
    norm_only_b = norm_triples_b - norm_triples_a
    edge_jaccard_adj = jaccard(norm_triples_a, norm_triples_b)

    rel_a = edge_relation_dist(kg_a)
    rel_b = edge_relation_dist(kg_b)
    rel_sim = distribution_similarity(rel_a, rel_b)

    conf_a = edge_confidence_dist(kg_a)
    conf_b = edge_confidence_dist(kg_b)
    conf_sim = distribution_similarity(conf_a, conf_b)

    print(f"\n  {'指标':<28s} {label_a:<16s} {label_b:<16s} {'判定':<8s}")
    print(f"  {'─'*68}")
    print(f"  {'边总数':<28s} {len(edges_a):<16d} {len(edges_b):<16d}")
    print(f"  {'共同边(三元组)':<28s} {len(shared_triples):<16d}")
    print(f"  {'共同边(归一化后)':<28s} {len(norm_shared):<16d}")
    print(f"  {'仅A有(归一化后)':<28s} {len(norm_only_a):<16d}")
    print(f"  {'仅B有(归一化后)':<28s} {len(norm_only_b):<16d}")
    print(f"  {'边三元组 Jaccard':<28s} {edge_jaccard:<16.4f} {'':16s} {'PASS' if edge_jaccard > 0.60 else 'FAIL' if edge_jaccard < 0.40 else '~ WARN'}")
    print(f"  {'调整后边Jaccard(含模糊)':<28s} {edge_jaccard_adj:<16.4f} {'':16s} {'PASS' if edge_jaccard_adj > 0.60 else 'FAIL' if edge_jaccard_adj < 0.40 else '~ WARN'}")
    print(f"  {'关系类型分布相似度':<28s} {rel_sim:<16.4f} {'':16s} {'PASS' if rel_sim > 0.85 else 'FAIL' if rel_sim < 0.70 else '~ WARN'}")
    print(f"  {'置信度分布相似度':<28s} {conf_sim:<16.4f} {'':16s} {'PASS' if conf_sim > 0.85 else 'FAIL' if conf_sim < 0.70 else '~ WARN'}")

    print(f"\n  关系类型分布:")
    all_rels = sorted(set(rel_a.keys()) | set(rel_b.keys()))
    print(f"  {'关系':<20s} {label_a:<10s} {label_b:<10s} {'A%':<8s} {'B%':<8s}")
    for r in all_rels:
        ca = rel_a.get(r, 0)
        cb = rel_b.get(r, 0)
        pa = ca / len(edges_a) * 100 if edges_a else 0
        pb = cb / len(edges_b) * 100 if edges_b else 0
        print(f"  {r:<20s} {ca:<10d} {cb:<10d} {pa:<8.1f} {pb:<8.1f}")

    print(f"\n  置信度分布:")
    all_confs = sorted(set(conf_a.keys()) | set(conf_b.keys()))
    for c in all_confs:
        ca = conf_a.get(c, 0)
        cb = conf_b.get(c, 0)
        pa = ca / len(edges_a) * 100 if edges_a else 0
        pb = cb / len(edges_b) * 100 if edges_b else 0
        print(f"  {c:<20s} {ca:<10d} {cb:<10d} {pa:<8.1f} {pb:<8.1f}")

    if verbose and norm_only_a:
        print(f"\n  仅A有的边 ({len(norm_only_a)}):")
        for t in sorted(norm_only_a)[:20]:
            print(f"    → {t[0]} --[{t[1]}]--> {t[2]}")
        if len(norm_only_a) > 20:
            print(f"    ... 还有 {len(norm_only_a) - 20} 条")
    if verbose and norm_only_b:
        print(f"\n  仅B有的边 ({len(norm_only_b)}):")
        for t in sorted(norm_only_b)[:20]:
            print(f"    ← {t[0]} --[{t[1]}]--> {t[2]}")
        if len(norm_only_b) > 20:
            print(f"    ... 还有 {len(norm_only_b) - 20} 条")

    # ── Level 3: Topology ────────────────────────────────────
    print("\n" + "─" * 72)
    print("  第三层：拓扑结构评估")
    print("─" * 72)

    deg_a = degree_map(kg_a)
    deg_b = degree_map(kg_b)
    density_a = graph_density(len(names_a), len(edges_a))
    density_b = graph_density(len(names_b), len(edges_b))
    avg_deg_a = 2 * len(edges_a) / len(names_a) if names_a else 0
    avg_deg_b = 2 * len(edges_b) / len(names_b) if names_b else 0
    orphan_a = orphan_rate(kg_a)
    orphan_b = orphan_rate(kg_b)

    comps_a = connected_components(kg_a)
    comps_b = connected_components(kg_b)
    largest_a = max(len(c) for c in comps_a) if comps_a else 0
    largest_b = max(len(c) for c in comps_b) if comps_b else 0

    hub_overlap = top_k_overlap(deg_a, deg_b, k=20)

    print(f"\n  {'指标':<28s} {label_a:<16s} {label_b:<16s} {'判定':<8s}")
    print(f"  {'─'*68}")
    print(f"  {'图密度':<28s} {density_a:<16.6f} {density_b:<16.6f}")
    print(f"  {'平均度数':<28s} {avg_deg_a:<16.2f} {avg_deg_b:<16.2f}")
    print(f"  {'孤立节点比例':<28s} {orphan_a:<16.4f} {orphan_b:<16.4f}")
    print(f"  {'连通分量数':<28s} {len(comps_a):<16d} {len(comps_b):<16d}")
    print(f"  {'最大分量大小':<28s} {largest_a:<16d} {largest_b:<16d}")
    print(f"  {'Top-20核心实体重合率':<28s} {hub_overlap:<16.4f} {'':16s} {'PASS' if hub_overlap > 0.70 else 'FAIL' if hub_overlap < 0.50 else '~ WARN'}")

    # Degree ratio check
    deg_ratio = min(avg_deg_a, avg_deg_b) / max(avg_deg_a, avg_deg_b) if max(avg_deg_a, avg_deg_b) > 0 else 0
    print(f"  {'平均度数比值':<28s} {deg_ratio:<16.4f} {'':16s} {'PASS' if deg_ratio > 0.80 else 'FAIL' if deg_ratio < 0.60 else '~ WARN'}")

    if verbose:
        print(f"\n  Top-20 核心实体对比:")
        top20_a = sorted(deg_a, key=deg_a.get, reverse=True)[:20]
        top20_b = sorted(deg_b, key=deg_b.get, reverse=True)[:20]
        print(f"  {'A排名':<6s} {'实体名':<24s} {'度数':<6s}  {'B排名':<6s} {'实体名':<24s} {'度数':<6s} {'匹配':<4s}")
        for i in range(20):
            na = top20_a[i] if i < len(top20_a) else ""
            nb = top20_b[i] if i < len(top20_b) else ""
            da = deg_a.get(na, 0)
            db = deg_b.get(nb, 0)
            match = "SAME" if na == nb else ("~" if na in top20_b else "DIFF")
            print(f"  {i+1:<6d} {na:<24s} {da:<6d}  {i+1:<6d} {nb:<24s} {db:<6d} {match:<4s}")

    # ── Level 4: Semantic ────────────────────────────────────
    print("\n" + "─" * 72)
    print("  第四层：语义质量评估")
    print("─" * 72)

    map_a = entity_map(kg_a)
    map_b = entity_map(kg_b)
    obs_result = observation_overlap(map_a, map_b, shared_names)

    print(f"\n  {'指标':<28s} {'数值':<16s} {'判定':<8s}")
    print(f"  {'─'*44}")
    print(f"  {'共同实体 observation 平均相似度':<28s} {obs_result['avg_overlap']:<16.4f} {'PASS' if obs_result['avg_overlap'] > 0.60 else 'FAIL' if obs_result['avg_overlap'] < 0.30 else '~ WARN'}")
    print(f"  {'  完全匹配':<28s} {obs_result['full_match']:<16d}")
    print(f"  {'  部分匹配':<28s} {obs_result['partial']:<16d}")
    print(f"  {'  无匹配':<28s} {obs_result['no_match']:<16d}")

    # ── Summary ──────────────────────────────────────────────
    print("\n" + "=" * 72)
    print("  综合判定")
    print("=" * 72)

    checks = [
        ("实体名称 Jaccard > 0.70", ent_jaccard > 0.70, f"{ent_jaccard:.4f}"),
        ("调整后 Jaccard(含模糊) > 0.70", ent_adjusted_jaccard > 0.70, f"{ent_adjusted_jaccard:.4f}"),
        ("类型分布相似度 > 0.85", type_sim > 0.85, f"{type_sim:.4f}"),
        ("边三元组 Jaccard > 0.60", edge_jaccard > 0.60, f"{edge_jaccard:.4f}"),
        ("调整后边Jaccard(含模糊) > 0.60", edge_jaccard_adj > 0.60, f"{edge_jaccard_adj:.4f}"),
        ("关系类型分布相似度 > 0.85", rel_sim > 0.85, f"{rel_sim:.4f}"),
        ("置信度分布相似度 > 0.85", conf_sim > 0.85, f"{conf_sim:.4f}"),
        ("Top-20核心实体重合率 > 0.70", hub_overlap > 0.70, f"{hub_overlap:.4f}"),
        ("平均度数比值 > 0.80", deg_ratio > 0.80, f"{deg_ratio:.4f}"),
        ("共同实体语义相似度 > 0.60", obs_result["avg_overlap"] > 0.60, f"{obs_result['avg_overlap']:.4f}"),
    ]

    pass_count = sum(1 for _, ok, _ in checks if ok)
    warn_count = sum(1 for _, ok, _ in checks if not ok)

    print(f"\n  {'检查项':<36s} {'值':<10s} {'结果':<6s}")
    print(f"  {'─'*56}")
    for name, ok, val in checks:
        status = "PASS" if ok else "FAIL"
        print(f"  {name:<36s} {val:<10s} {status:<6s}")

    print(f"\n  通过: {pass_count}/{len(checks)}")

    if pass_count == len(checks):
        verdict = "两个知识图谱结构高度一致，差异在可接受范围内"
    elif pass_count >= len(checks) * 0.75:
        verdict = "两个知识图谱基本一致，存在少量差异，建议检查未通过项"
    elif pass_count >= len(checks) * 0.50:
        verdict = "两个知识图谱存在明显差异，需重点排查差异较大的指标"
    else:
        verdict = "两个知识图谱差异过大，可能存在提取逻辑或输入数据问题"

    print(f"\n  结论: {verdict}")
    print()


def main():
    parser = argparse.ArgumentParser(description="Quantitative comparison of two knowledge graphs")
    parser.add_argument("--client-a", default="", help="Client directory A")
    parser.add_argument("--client-b", default="", help="Client directory B")
    parser.add_argument("--file-a", default="", help="Direct file path for graph A (overrides --client-a)")
    parser.add_argument("--file-b", default="", help="Direct file path for graph B (overrides --client-b)")
    parser.add_argument("--enhanced", action="store_true", help="Compare enhanced graphs (with gap-fill edges)")
    parser.add_argument("--verbose", action="store_true", help="Show detailed diff lists")
    parser.add_argument("--output", default="", help="Save report to a text file (e.g. report.txt)")
    args = parser.parse_args()

    # Load graph A
    if args.file_a:
        kg_a = load_kg_file(args.file_a)
        name_a = Path(args.file_a).stem
    elif args.client_a:
        kg_a = load_kg(args.client_a, enhanced=args.enhanced)
        name_a = Path(args.client_a).name
    else:
        print("[ERROR] Need either --client-a or --file-a")
        sys.exit(1)

    # Load graph B
    if args.file_b:
        kg_b = load_kg_file(args.file_b)
        name_b = Path(args.file_b).stem
    elif args.client_b:
        kg_b = load_kg(args.client_b, enhanced=args.enhanced)
        name_b = Path(args.client_b).name
    else:
        print("[ERROR] Need either --client-b or --file-b")
        sys.exit(1)

    if args.output:
        import io
        from contextlib import redirect_stdout
        buf = io.StringIO()
        with redirect_stdout(buf):
            compare(kg_a, kg_b, verbose=args.verbose, label_a=name_a, label_b=name_b)
        report = buf.getvalue()
        Path(args.output).write_text(report, encoding="utf-8")
        print(report)
        print(f"\n报告已保存至: {args.output}")
    else:
        compare(kg_a, kg_b, verbose=args.verbose, label_a=name_a, label_b=name_b)


if __name__ == "__main__":
    main()

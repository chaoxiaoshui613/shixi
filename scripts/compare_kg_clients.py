from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from neo4j import GraphDatabase

from ingest.pipeline import load_dotenv


def _norm(value: str | None) -> str:
    return (value or "").strip()


def _canon_name(value: str | None) -> str:
    text = unicodedata.normalize("NFKC", _norm(value)).lower()
    text = re.sub(r"[^\w\u4e00-\u9fff]+", "", text)
    return text


def _entity_key(entity: dict, mode: str) -> str:
    if mode == "id":
        return _norm(entity.get("id"))
    return _canon_name(entity.get("name"))


def _edge_key(edge: dict, mode: str) -> tuple[str, str, str]:
    if mode == "id":
        return (_norm(edge["source_id"]), _norm(edge["relation"]), _norm(edge["target_id"]))
    return (
        _canon_name(edge["source_name"]),
        _norm(edge["relation"]),
        _canon_name(edge["target_name"]),
    )


def _fetch_graph(driver, client_id: str):
    with driver.session() as session:
        entities = session.run(
            "MATCH (n:Entity {client_id: $client_id}) "
            "RETURN n.id AS id, n.name AS name, n.type AS type, n.observations AS observations",
            client_id=client_id,
        ).data()
        edges = session.run(
            "MATCH (s:Entity {client_id: $client_id})-[r:RELATION {client_id: $client_id}]->"
            "(t:Entity {client_id: $client_id}) "
            "RETURN s.id AS source_id, s.name AS source_name, s.type AS source_type, "
            "r.relation_type AS relation, t.id AS target_id, t.name AS target_name, "
            "t.type AS target_type, r.audit_verdict AS verdict, r.confidence AS confidence",
            client_id=client_id,
        ).data()
    return entities, edges


def _counter(items) -> Counter:
    return Counter(x for x in items if x)


def _print_top_diff(counter_a: Counter, counter_b: Counter, label: str, top_n: int = 10) -> None:
    print(f"\n{label}")
    keys = set(counter_a) | set(counter_b)
    rows = []
    for key in keys:
        a = counter_a.get(key, 0)
        b = counter_b.get(key, 0)
        rows.append((abs(a - b), key, a, b))
    for _, key, a, b in sorted(rows, reverse=True)[:top_n]:
        print(f"  {key}: A={a}, B={b}, Δ={a - b:+d}")


def _incident_map(edges: list[dict], mode: str) -> dict[str, Counter]:
    buckets: dict[str, Counter] = {}
    for edge in edges:
        src = _canon_name(edge["source_name"]) if mode == "name" else _norm(edge["source_id"])
        tgt = _canon_name(edge["target_name"]) if mode == "name" else _norm(edge["target_id"])
        rel = _norm(edge["relation"])
        buckets.setdefault(src, Counter()).update([f"out:{rel}"])
        buckets.setdefault(tgt, Counter()).update([f"in:{rel}"])
    return buckets


def _neighbor_signature(edge: dict, mode: str) -> tuple[str, str, str]:
    src = _canon_name(edge["source_name"]) if mode == "name" else _norm(edge["source_id"])
    tgt = _canon_name(edge["target_name"]) if mode == "name" else _norm(edge["target_id"])
    return src, _norm(edge["relation"]), tgt


def _incident_edges(edges: list[dict], mode: str) -> dict[str, set[tuple[str, str, str]]]:
    buckets: dict[str, set[tuple[str, str, str]]] = {}
    for edge in edges:
        sig = _neighbor_signature(edge, mode)
        src = sig[0]
        tgt = sig[2]
        buckets.setdefault(src, set()).add(("out", sig[1], sig[2]))
        buckets.setdefault(tgt, set()).add(("in", sig[1], sig[0]))
    return buckets


def compare(
    client_a: str,
    client_b: str,
    uri: str,
    user: str,
    password: str,
    mode: str,
    show: int,
    limit: int,
    focus: int,
):
    driver = GraphDatabase.driver(uri, auth=(user, password))
    try:
        entities_a, edges_a = _fetch_graph(driver, client_a)
        entities_b, edges_b = _fetch_graph(driver, client_b)
    finally:
        driver.close()

    ent_keys_a = {_entity_key(e, mode) for e in entities_a}
    ent_keys_b = {_entity_key(e, mode) for e in entities_b}
    edge_keys_a = {_edge_key(e, mode) for e in edges_a}
    edge_keys_b = {_edge_key(e, mode) for e in edges_b}

    entity_types_a = _counter(e.get("type") for e in entities_a)
    entity_types_b = _counter(e.get("type") for e in entities_b)
    relation_types_a = _counter(e.get("relation") for e in edges_a)
    relation_types_b = _counter(e.get("relation") for e in edges_b)
    verdicts_a = _counter(e.get("verdict") or "(empty)" for e in edges_a)
    verdicts_b = _counter(e.get("verdict") or "(empty)" for e in edges_b)

    only_ent_a = sorted(ent_keys_a - ent_keys_b)
    only_ent_b = sorted(ent_keys_b - ent_keys_a)
    only_edge_a = sorted(edge_keys_a - edge_keys_b)
    only_edge_b = sorted(edge_keys_b - edge_keys_a)

    shared_entities = sorted(ent_keys_a & ent_keys_b)
    incident_a = _incident_map(edges_a, mode)
    incident_b = _incident_map(edges_b, mode)
    exact_a = _incident_edges(edges_a, mode)
    exact_b = _incident_edges(edges_b, mode)

    shared_rows = []
    for key in shared_entities:
        da = sum(incident_a.get(key, Counter()).values())
        db = sum(incident_b.get(key, Counter()).values())
        sa = exact_a.get(key, set())
        sb = exact_b.get(key, set())
        union = len(sa | sb)
        overlap = len(sa & sb)
        jaccard = overlap / max(union, 1)
        shared_rows.append((1 - jaccard, abs(da - db), key, da, db, overlap, union))

    shared_rows.sort(reverse=True)
    total_ent = len(ent_keys_a | ent_keys_b)
    total_edge = len(edge_keys_a | edge_keys_b)

    print("=" * 80)
    print(f"KG compare: {client_a}  <->  {client_b}")
    print(f"mode: {mode}  ({'normalized name' if mode == 'name' else 'id'})")
    print("=" * 80)
    print(f"Entities: A={len(entities_a)}, B={len(entities_b)}, overlap={len(shared_entities)}")
    print(f"Edges:    A={len(edges_a)}, B={len(edges_b)}, overlap={len(edge_keys_a & edge_keys_b)}")
    print(f"Entity Jaccard: {len(shared_entities) / max(total_ent, 1):.3f}")
    print(f"Edge Jaccard:   {len(edge_keys_a & edge_keys_b) / max(total_edge, 1):.3f}")

    _print_top_diff(entity_types_a, entity_types_b, "\nEntity type diff")
    _print_top_diff(relation_types_a, relation_types_b, "\nRelation type diff")
    _print_top_diff(verdicts_a, verdicts_b, "\nAudit verdict diff")

    print("\nTop shared entities by neighborhood diff:")
    focus_rows = shared_rows[:focus or show]
    for _, degree_delta, key, da, db, overlap, union in focus_rows:
        print(f"  {key}: A={da}, B={db}, Δ={da - db:+d}, overlap={overlap}/{union}")
        if focus > 0:
            only_a = sorted(exact_a.get(key, set()) - exact_b.get(key, set()))
            only_b = sorted(exact_b.get(key, set()) - exact_a.get(key, set()))
            for direction, rel, other in only_a[:5]:
                arrow = "-->" if direction == "out" else "<--"
                print(f"    A-only {direction} {rel}: {arrow} {other}")
            for direction, rel, other in only_b[:5]:
                arrow = "-->" if direction == "out" else "<--"
                print(f"    B-only {direction} {rel}: {arrow} {other}")
            if len(only_a) > 5:
                print(f"    ... {len(only_a) - 5} more A-only neighbor edges")
            if len(only_b) > 5:
                print(f"    ... {len(only_b) - 5} more B-only neighbor edges")

    print("\nOnly in A entities:")
    for item in only_ent_a[:show]:
        print(f"  {item}")
    if len(only_ent_a) > show:
        print(f"  ... and {len(only_ent_a) - show} more")

    print("\nOnly in B entities:")
    for item in only_ent_b[:show]:
        print(f"  {item}")
    if len(only_ent_b) > show:
        print(f"  ... and {len(only_ent_b) - show} more")

    print("\nOnly in A edges:")
    for src, rel, tgt in only_edge_a[:show]:
        print(f"  {src} --[{rel}]--> {tgt}")
    if len(only_edge_a) > show:
        print(f"  ... and {len(only_edge_a) - show} more")

    print("\nOnly in B edges:")
    for src, rel, tgt in only_edge_b[:show]:
        print(f"  {src} --[{rel}]--> {tgt}")
    if len(only_edge_b) > show:
        print(f"  ... and {len(only_edge_b) - show} more")

    if limit > 0:
        print(f"\nSample A edges (first {limit}):")
        for e in edges_a[:limit]:
            print(f"  {e['source_name']} --[{e['relation']}]--> {e['target_name']} | verdict={e.get('verdict')}")
        print(f"\nSample B edges (first {limit}):")
        for e in edges_b[:limit]:
            print(f"  {e['source_name']} --[{e['relation']}]--> {e['target_name']} | verdict={e.get('verdict')}")

    return {
        "client_a": client_a,
        "client_b": client_b,
        "mode": mode,
        "entities": {"a": len(entities_a), "b": len(entities_b), "overlap": len(shared_entities)},
        "edges": {"a": len(edges_a), "b": len(edges_b), "overlap": len(edge_keys_a & edge_keys_b)},
        "entity_type_diff": dict((k, [entity_types_a.get(k, 0), entity_types_b.get(k, 0)]) for k in set(entity_types_a) | set(entity_types_b)),
        "relation_type_diff": dict((k, [relation_types_a.get(k, 0), relation_types_b.get(k, 0)]) for k in set(relation_types_a) | set(relation_types_b)),
        "only_in_a_entities": only_ent_a,
        "only_in_b_entities": only_ent_b,
        "only_in_a_edges": [list(x) for x in only_edge_a],
        "only_in_b_edges": [list(x) for x in only_edge_b],
        "focus_entities": [
            {
                "entity": key,
                "a_degree": da,
                "b_degree": db,
                "overlap": overlap,
                "union": union,
                "neighborhood_jaccard": overlap / max(union, 1),
            }
            for _, _, key, da, db, overlap, union in focus_rows
        ],
    }


def main():
    parser = argparse.ArgumentParser(description="Compare two Neo4j knowledge graphs by client_id")
    parser.add_argument("--env-file", default=".env", help="Path to .env file")
    parser.add_argument("--uri", default=None, help="Neo4j Bolt URI")
    parser.add_argument("--user", default=None, help="Neo4j username")
    parser.add_argument("--password", default=None, help="Neo4j password")
    parser.add_argument("--client-a", required=True, help="First client_id")
    parser.add_argument("--client-b", required=True, help="Second client_id")
    parser.add_argument("--mode", choices=["name", "id"], default="name", help="Compare by normalized entity name or id")
    parser.add_argument("--show", type=int, default=20, help="How many rows to show for each section")
    parser.add_argument("--limit", type=int, default=0, help="Print sample edges")
    parser.add_argument("--focus", type=int, default=10, help="How many shared entities to print detailed neighborhood diffs")
    parser.add_argument("--output", default="", help="Optional JSON output file")
    args = parser.parse_args()

    load_dotenv(Path(args.env_file).resolve())
    uri = args.uri or os.environ.get("DOC2GEO_NEO4J_URI", "bolt://192.168.77.187:7687")
    user = args.user or os.environ.get("DOC2GEO_NEO4J_USER", "neo4j")
    password = args.password or os.environ.get("DOC2GEO_NEO4J_PASSWORD")
    if not password:
        raise SystemExit("missing Neo4j password: set DOC2GEO_NEO4J_PASSWORD or pass --password")

    result = compare(args.client_a, args.client_b, uri, user, password, args.mode, args.show, args.limit, args.focus)
    if args.output:
        Path(args.output).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\nSaved: {args.output}")


if __name__ == "__main__":
    main()


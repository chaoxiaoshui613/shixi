"""
Import merged CSV data to Neo4j graph database.

Pipeline:
---------
read entities.csv + edges.csv (from merge_and_export.py output)
    ↓
drop existing index → clear all data → create new index
    ↓
CREATE (n:Entity ...)  for each row in entities.csv
    ↓
MATCH (s), (t) CREATE (s)-[r:RELATION ...]->(t)  for each row in edges.csv

Key design decisions:
---------------------
- **Full wipe on import**: MATCH (n) DETACH DELETE n ensures a clean state.
  No incremental update — import is always a fresh rebuild.
- **Neo4j 5.x index handling**: Neo4j 5.x does NOT support 'DROP INDEX FOR (n:Entity) ON (n.id)'.
  Instead, query index name via 'SHOW INDEXES', then DROP INDEX `name`.
  CREATE INDEX uses 'IF NOT EXISTS' to avoid errors on re-runs.
- **__text__ node filtering**: edges with target '__text__' are skipped.
  __text__ is a virtual placeholder for has_definition edges, not a real entity.
- **Batch progress logging**: prints every 100 entities / 500 edges to track large imports.
"""
from __future__ import annotations

import csv
import argparse
import json
import re
from pathlib import Path
from neo4j import GraphDatabase


def _aliases_from_observations(raw_observations: str) -> set[str]:
    """Extract explicitly labelled aliases without treating arbitrary prose as aliases."""
    try:
        observations = json.loads(raw_observations) if raw_observations else []
    except json.JSONDecodeError:
        observations = [raw_observations]
    if not isinstance(observations, list):
        observations = [str(observations)]

    aliases: set[str] = set()
    pattern = re.compile(r"^(?:变体|别名|variants?|aliases?)(?:\([^)]*\))?\s*[:：]\s*(.+)$", re.I)
    for observation in observations:
        match = pattern.match(str(observation).strip())
        if not match:
            continue
        aliases.update(
            item.strip()
            for item in re.split(r"[,，、;；\n]+", match.group(1))
            if item.strip()
        )
    return aliases


def import_to_neo4j(
    uri: str,
    user: str,
    password: str,
    client_dir: str,
    client_id: str | None = None,
) -> None:
    """Import CSV to Neo4j, rebuilding only the current client's subgraph."""
    driver = GraphDatabase.driver(uri, auth=(user, password))

    client_path = Path(client_dir)
    client_id = client_id or client_path.name
    import_dir = client_path / "knowledge" / "import"
    entities_csv = import_dir / "entities.csv"
    edges_csv = import_dir / "edges.csv"

    if not entities_csv.exists():
        raise FileNotFoundError(f"entities.csv not found at {entities_csv}")
    if not edges_csv.exists():
        raise FileNotFoundError(f"edges.csv not found at {edges_csv}")

    with driver.session() as session:
        # --- Step 1: Drop existing index ---
        # Neo4j 5.x index management: must query name first, then drop by name.
        # Old syntax 'DROP INDEX FOR (n:Entity) ON (n.id)' is invalid in Neo4j 5.x.
        print("1. 删除现有索引...")
        try:
            result = session.run(
                "SHOW INDEXES YIELD name, labelsOrTypes, properties "
                "WHERE 'Entity' IN labelsOrTypes AND properties = ['client_id', 'id'] "
                "RETURN name"
            )
            records = list(result)
            if records:
                for record in records:
                    session.run(f"DROP INDEX `{record['name']}`")
                print(f"   已删除 {len(records)} 个索引")
            else:
                print("   索引不存在，跳过")
        except Exception as e:
            print(f"   删除索引时出错: {e}")

        # --- Step 2: Wipe existing data ---
        print(f"2. 清空当前客户数据: {client_id} ...")
        session.run("MATCH (n:Entity {client_id: $client_id}) DETACH DELETE n", client_id=client_id)

        # --- Step 3: Create index ---
        # IF NOT EXISTS prevents errors when running import multiple times.
        print("3. 创建索引...")
        session.run("CREATE INDEX entity_client_id_index IF NOT EXISTS FOR (n:Entity) ON (n.client_id, n.id)")

        # --- Step 4: Import entities ---
        print("4. 导入实体...")
        entity_ids: set[str] = set()
        entity_ids_by_name: dict[str, str] = {}
        alias_candidates: dict[str, set[str]] = {}
        with open(entities_csv, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            count = 0
            for row in reader:
                entity_id = row["id"]
                entity_name = row.get("name", "")
                entity_ids.add(entity_id)
                if entity_name and entity_name not in entity_ids_by_name:
                    entity_ids_by_name[entity_name] = entity_id
                for alias in _aliases_from_observations(row.get("observations", "")):
                    alias_candidates.setdefault(alias, set()).add(entity_id)
                session.run(
                    "CREATE (n:Entity {id: $id, client_id: $client_id, name: $name, "
                    "type: $type, observations: $observations})",
                    {**row, "client_id": client_id},
                )
                count += 1
                if count % 100 == 0:
                    print(f"   已导入 {count} 个实体...")
            print(f"   共导入 {count} 个实体")

        # --- Step 5: Import relations ---
        # Skip __text__ edges: __text__ is a virtual target for has_definition edges.
        # It represents "the definition text itself", not a real entity node.
        print("5. 导入关系...")
        entity_ids_by_alias = {
            alias: next(iter(ids))
            for alias, ids in alias_candidates.items()
            if len(ids) == 1
        }
        with open(edges_csv, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            input_rows = 0
            created = 0
            skipped = 0
            skipped_variant = 0
            remapped = 0
            alias_mapped = 0
            unresolved: list[dict[str, str]] = []
            for row in reader:
                input_rows += 1
                if row["target"] == "__text__" or row["source"] == "__text__":
                    skipped += 1
                    continue
                # Variants are stored as entity observations, not nodes. Importing
                # them as alias -> canonical self-loops would corrupt the graph.
                if row.get("relation") == "has_variant":
                    skipped_variant += 1
                    continue

                source = row["source"] if row["source"] in entity_ids else entity_ids_by_name.get(row["source"])
                target = row["target"] if row["target"] in entity_ids else entity_ids_by_name.get(row["target"])
                if not source:
                    source = entity_ids_by_alias.get(row["source"])
                    alias_mapped += int(source is not None)
                if not target:
                    target = entity_ids_by_alias.get(row["target"])
                    alias_mapped += int(target is not None)
                if not source or not target:
                    unresolved.append({
                        "id": row.get("id", ""),
                        "source": row.get("source", ""),
                        "relation": row.get("relation", ""),
                        "target": row.get("target", ""),
                        "reason": "source_or_target_not_found_in_entities",
                    })
                    continue
                if source != row["source"] or target != row["target"]:
                    remapped += 1
                result = session.run(
                    "MATCH (s:Entity {client_id: $client_id, id: $source}), "
                    "(t:Entity {client_id: $client_id, id: $target}) "
                    "CREATE (s)-[r:RELATION {id: $id, relation_type: $relation, confidence: $confidence, "
                    "source_file: $source_file, context: $context, audit_verdict: $audit_verdict, "
                    "client_id: $client_id}]->(t) "
                    "RETURN count(r) AS created",
                    {**row, "source": source, "target": target, "client_id": client_id},
                )
                created += result.single()["created"]
                if created and created % 500 == 0:
                    print(f"   已导入 {created} 个关系...")
            unresolved_path = import_dir / "unresolved_edges.json"
            with open(unresolved_path, "w", encoding="utf-8") as fp:
                json.dump(unresolved, fp, ensure_ascii=False, indent=2)
            print(
                f"   CSV 关系行: {input_rows}; 实际导入: {created}; "
                f"名称映射: {remapped}; 别名映射: {alias_mapped}; "
                f"跳过 __text__: {skipped}; 跳过变体文本: {skipped_variant}; "
                f"无法匹配: {len(unresolved)}"
            )
            if unresolved:
                print(f"   无法匹配明细: {unresolved_path}")

        entity_count = session.run(
            "MATCH (n:Entity {client_id: $client_id}) RETURN count(n)",
            client_id=client_id,
        ).single()[0]
        relation_count = session.run(
            "MATCH (:Entity {client_id: $client_id})-[r:RELATION {client_id: $client_id}]->"
            "(:Entity {client_id: $client_id}) RETURN count(r)",
            client_id=client_id,
        ).single()[0]

        print(f"\n✅ 导入完成!")
        print(f"   - 客户ID: {client_id}")
        print(f"   - 实体数: {entity_count}")
        print(f"   - 关系数: {relation_count}")

    driver.close()


def main():
    parser = argparse.ArgumentParser(description="Import CSV data to Neo4j")
    parser.add_argument("--uri", default="bolt://192.168.77.187:7687", help="Neo4j Bolt URI")
    parser.add_argument("--user", default="neo4j", help="Neo4j username")
    parser.add_argument("--password", required=True, help="Neo4j password")
    parser.add_argument("--client-dir", default="clients/baishan", help="Path to client directory")
    parser.add_argument("--client-id", default=None, help="Client ID for logical isolation (default: client-dir name)")
    args = parser.parse_args()

    import_to_neo4j(args.uri, args.user, args.password, args.client_dir, args.client_id)


if __name__ == "__main__":
    main()

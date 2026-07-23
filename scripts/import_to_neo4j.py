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
from pathlib import Path
from neo4j import GraphDatabase


def import_to_neo4j(uri: str, user: str, password: str, client_dir: str) -> None:
    """Import CSV to Neo4j: full rebuild with index management."""
    driver = GraphDatabase.driver(uri, auth=(user, password))

    import_dir = Path(client_dir) / "knowledge" / "import"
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
                "WHERE 'Entity' IN labelsOrTypes AND 'id' IN properties "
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
        print("2. 清空现有数据...")
        session.run("MATCH (n) DETACH DELETE n")

        # --- Step 3: Create index ---
        # IF NOT EXISTS prevents errors when running import multiple times.
        print("3. 创建索引...")
        session.run("CREATE INDEX entity_id_index IF NOT EXISTS FOR (n:Entity) ON (n.id)")

        # --- Step 4: Import entities ---
        print("4. 导入实体...")
        with open(entities_csv, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            count = 0
            for row in reader:
                session.run(
                    "CREATE (n:Entity {id: $id, name: $name, type: $type, observations: $observations})",
                    row
                )
                count += 1
                if count % 100 == 0:
                    print(f"   已导入 {count} 个实体...")
            print(f"   共导入 {count} 个实体")

        # --- Step 5: Import relations ---
        # Skip __text__ edges: __text__ is a virtual target for has_definition edges.
        # It represents "the definition text itself", not a real entity node.
        print("5. 导入关系...")
        with open(edges_csv, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            count = 0
            skipped = 0
            for row in reader:
                if row["target"] == "__text__" or row["source"] == "__text__":
                    skipped += 1
                    continue
                session.run(
                    "MATCH (s:Entity {id: $source}), (t:Entity {id: $target}) "
                    "CREATE (s)-[r:RELATION {id: $id, relation_type: $relation, confidence: $confidence, "
                    "source_file: $source_file, context: $context}]->(t)",
                    row
                )
                count += 1
                if count % 500 == 0:
                    print(f"   已导入 {count} 个关系...")
            print(f"   共导入 {count} 个关系 (跳过 {skipped} 个 __text__ 关系)")

        entity_count = session.run("MATCH (n:Entity) RETURN count(n)").single()[0]
        relation_count = session.run("MATCH ()-[r]->() RETURN count(r)").single()[0]

        print(f"\n✅ 导入完成!")
        print(f"   - 实体数: {entity_count}")
        print(f"   - 关系数: {relation_count}")

    driver.close()


def main():
    parser = argparse.ArgumentParser(description="Import CSV data to Neo4j")
    parser.add_argument("--uri", default="bolt://192.168.77.187:7687", help="Neo4j Bolt URI")
    parser.add_argument("--user", default="neo4j", help="Neo4j username")
    parser.add_argument("--password", required=True, help="Neo4j password")
    parser.add_argument("--client-dir", default="clients/baishan", help="Path to client directory")
    args = parser.parse_args()

    import_to_neo4j(args.uri, args.user, args.password, args.client_dir)


if __name__ == "__main__":
    main()

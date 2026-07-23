"""Export knowledge_graph.json to Neo4j-compatible CSV files.

Usage:
  .venv/bin/python -m ingest.export_neo4j clients/baishan/knowledge/knowledge_graph.json

Output:
  neo4j_nodes.csv  — for LOAD CSV + CREATE (:Entity)
  neo4j_edges.csv  — for LOAD CSV + CREATE (s)-[:RELATION]->(t)
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path


def export(graph_path: str, out_dir: str | None = None) -> tuple[str, str]:
    with open(graph_path, encoding="utf-8") as f:
        g = json.load(f)

    if out_dir is None:
        out_dir = str(Path(graph_path).parent)

    # Nodes
    nodes_path = Path(out_dir) / "neo4j_nodes.csv"
    with open(nodes_path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id:ID", "name", "type", "labels:STRING[]"])
        for e in g.get("entities", []):
            labels = ";".join(e.get("labels", []))
            w.writerow([e["id"], e.get("name", ""), e.get("type", ""), labels])

    # Edges
    edges_path = Path(out_dir) / "neo4j_edges.csv"
    with open(edges_path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow([
            ":START_ID", ":END_ID", ":TYPE",
            "confidence", "source_file", "context", "category",
        ])
        for e in g.get("edges", []):
            w.writerow([
                e["source"], e["target"], e.get("relation", ""),
                e.get("confidence", ""), e.get("source_file", ""),
                e.get("context", ""), e.get("category", ""),
            ])

    n_count = len(g.get("entities", []))
    e_count = len(g.get("edges", []))
    print(f"Exported {n_count} nodes  ->  {nodes_path}")
    print(f"Exported {e_count} edges  ->  {edges_path}")
    print()
    print("Neo4j Desktop: Place CSVs in <project>/import/ then run:")
    print("""  LOAD CSV WITH HEADERS FROM 'file:///neo4j_nodes.csv' AS row
  CREATE (n:Entity {
    id: row.id, name: row.name, type: row.type,
    labels: split(row.`labels:STRING[]`, ';')
  });

  LOAD CSV WITH HEADERS FROM 'file:///neo4j_edges.csv' AS row
  MATCH (s:Entity {id: row.`:START_ID`})
  MATCH (t:Entity {id: row.`:END_ID`})
  CALL apoc.create.relationship(s, row.`:TYPE`, {
    confidence: row.confidence, source_file: row.source_file,
    context: row.context, category: row.category
  }, t)
  YIELD rel
  RETURN count(rel);""")
    return str(nodes_path), str(edges_path)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m ingest.export_neo4j <knowledge_graph.json>")
        sys.exit(1)
    export(sys.argv[1])

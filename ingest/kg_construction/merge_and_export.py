"""
Merge enhanced knowledge graph and export to Neo4j-importable CSV.

Pipeline:
---------
resolve knowledge graph file (original -> enhanced -> legacy filled)
    |
merge legacy filled gaps (if knowledge_gaps_filled.json exists)
    |
write entities.csv  (id, name, type, observations as JSON array)
write edges.csv     (id, source, relation, target, confidence, source_file, context)

Key design decisions:
---------------------
- **Auto-detect enhanced file**: if --kg-file is not given, tries original first,
  then falls back to knowledge_graph_enhanced.json.
- **Legacy merge**: supports old knowledge_gaps_filled.json format (Tavily search era).
  Content is merged as observations with prefix "定义(搜索):" to distinguish from LLM-filled.
- **Observations as JSON**: entities.csv stores observations as a JSON array string,
  preserving multi-line descriptions in a single CSV cell.
- **Audited export by default**: rejected edges and pending repair candidates are
  excluded from edges.csv. Use --include-rejected only for diagnostics.
"""
from __future__ import annotations

import json
import csv
import argparse
from pathlib import Path

from ingest.entity_resolution import append_resolution_report, resolve_graph
from ingest.pipeline import load_dotenv


def merge_and_export(client_dir: str, kg_file: str = "", filter_reject: bool = True) -> None:
    """Merge knowledge graph (with optional legacy fills) and export to CSV."""
    # --- Resolve input file ---
    # Priority: explicit --kg-file > current enhanced graph > current raw graph.
    # Rationale: fill_gaps.py always writes to _enhanced.json, and audit_relations.py tags
    # edges in-place on _enhanced.json. So the canonical post-fill/audit file is enhanced.
    if kg_file:
        kg_path = Path(kg_file)
    else:
        raw_path = Path(client_dir) / "knowledge" / "knowledge_graph.json"
        enhanced_path = Path(client_dir) / "knowledge" / "knowledge_graph_enhanced.json"
        if not enhanced_path.exists():
            kg_path = raw_path
            print(f"增强版不存在，回退到原始知识图谱: {kg_path}")
        elif raw_path.exists() and raw_path.stat().st_mtime > enhanced_path.stat().st_mtime:
            kg_path = raw_path
            print(f"增强版早于当前原始图谱，回退到原始知识图谱: {kg_path}")
        else:
            kg_path = enhanced_path
            print(f"使用增强版知识图谱: {kg_path}")

    import_dir = Path(client_dir) / "knowledge" / "import"

    with open(kg_path, "r", encoding="utf-8") as f:
        kg = json.load(f)

    # --- Legacy merge (Tavily search era output) ---
    # Old fill_gaps.py wrote results to knowledge_gaps_filled.json.
    # Merge those definitions as observations with "定义(搜索):" prefix.
    filled_path = Path(client_dir) / "knowledge" / "knowledge_gaps_filled.json"
    filled_count = 0
    if filled_path.exists():
        with open(filled_path, "r", encoding="utf-8") as f:
            filled = json.load(f)
        for filled_entity in filled.get("missing_definitions", []):
            entity_id = filled_entity["entity_id"]
            for entity in kg["entities"]:
                if entity["id"] == entity_id:
                    if "observations" not in entity:
                        entity["observations"] = []
                    obs_text = f"定义(搜索): {filled_entity['filled_content']}"
                    if obs_text not in " ".join(entity.get("observations", [])):
                        entity["observations"].append(obs_text)
                    break
        filled_count = filled["meta"]["total_filled"]

    # Resolve duplicate nodes and aliases before writing external artifacts.
    # Keep the audited/enhanced source graph untouched and persist a resolved
    # snapshot for traceability.
    # Read incremental manifest to know which files are newer — entities from
    # newer files are preferred when merging duplicates.
    manifest_path = Path(client_dir) / "knowledge" / ".incremental_manifest.json"
    new_files: set[str] | None = None
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            new_files = set(manifest.get("new_files", []))
        except Exception:
            pass
    kg, resolution_report = resolve_graph(
        kg,
        model=None,
        new_files=new_files,
    )
    # Clean up manifest after merge_export has consumed it
    manifest_path.unlink(missing_ok=True)
    resolved_path = Path(client_dir) / "knowledge" / "knowledge_graph_resolved.json"
    resolved_path.write_text(
        json.dumps(kg, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    append_resolution_report(client_dir, resolution_report)

    # --- Export to CSV ---
    import_dir.mkdir(exist_ok=True)

    entities_csv = import_dir / "entities.csv"
    with open(entities_csv, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "name", "type", "observations"])
        for e in kg["entities"]:
            writer.writerow([
                e.get("id", ""),
                e.get("name", ""),
                e.get("type", ""),
                json.dumps(e.get("observations", []), ensure_ascii=False),
            ])

    edges_csv = import_dir / "edges.csv"
    with open(edges_csv, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "source", "relation", "target", "confidence", "source_file", "context", "audit_verdict"])
        filtered = 0
        for e in kg.get("edges", []):
            verdict = e.get("audit_verdict")
            # Rejected source edges and pending repair candidates are unsafe for
            # downstream Neo4j/RAG use until a second audit has passed them.
            if filter_reject and verdict in {"reject", "pending", "unknown"}:
                filtered += 1
                continue
            writer.writerow([
                e.get("id", ""),
                e.get("source", ""),
                e.get("relation", ""),
                e.get("target", ""),
                e.get("confidence", "medium"),
                e.get("source_file", ""),
                e.get("context", ""),
                verdict or "",
            ])

    entity_count = len(kg.get("entities", []))
    edge_total = len(kg.get("edges", []))
    edge_exported = edge_total - filtered

    print(f"合并完成!")
    print(f"  - 实体数: {entity_count}")
    print(f"  - 关系总数: {edge_total}")
    print(f"  - 导出关系: {edge_exported}")
    if filter_reject:
        print(f"  - 过滤掉未通过审计: {filtered}")
    print(f"  - 已补齐缺口: {filled_count}")
    print(f"  - CSV文件: {import_dir}/")


def main():
    parser = argparse.ArgumentParser(description="Merge filled gaps and export to CSV")
    parser.add_argument("--client-dir", default="clients/baishan", help="Path to client directory")
    parser.add_argument("--kg-file", default="", help="Path to knowledge graph JSON file (default: auto-detect)")
    parser.add_argument("--include-rejected", action="store_true", help="诊断用：导出 reject/pending 审计边")
    args = parser.parse_args()

    load_dotenv(Path(".env").resolve())
    merge_and_export(args.client_dir, args.kg_file, filter_reject=not args.include_rejected)


if __name__ == "__main__":
    main()


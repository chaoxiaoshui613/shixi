"""
精简版知识图谱导出工具
读取 knowledge_graph_enhanced.json，直接导出 entities.csv 和 edges.csv

用法:
-----
cd ingest
python export_enhanced.py                           # 默认不过滤 reject
python export_enhanced.py --filter-reject           # 过滤掉审计拒绝的边
python export_enhanced.py --filter-reject --client-dir ../clients/baishan
"""
import json
import csv
import argparse
from pathlib import Path


def export_to_csv(client_dir: str, filter_reject: bool = False):
    """读取 knowledge_graph_enhanced.json 并导出为CSV"""

    # 1. 定位文件
    kg_path = Path(client_dir) / "knowledge" / "knowledge_graph_enhanced.json"

    if not kg_path.exists():
        print(f"文件不存在: {kg_path}")
        return

    # 2. 读取JSON
    with open(kg_path, "r", encoding="utf-8") as f:
        kg = json.load(f)

    # 3. 创建导出目录
    import_dir = Path(client_dir) / "knowledge" / "import"
    import_dir.mkdir(exist_ok=True)

    # 4. 导出实体 CSV
    entities_csv = import_dir / "entities.csv"
    with open(entities_csv, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "name", "type", "observations"])
        for e in kg.get("entities", []):
            writer.writerow([
                e.get("id", ""),
                e.get("name", ""),
                e.get("type", ""),
                json.dumps(e.get("observations", []), ensure_ascii=False),
            ])

    # 5. 导出关系 CSV（可选过滤 reject）
    edges_csv = import_dir / "edges.csv"
    total_edges = len(kg.get("edges", []))
    filtered = 0

    with open(edges_csv, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "source", "relation", "target", "confidence", "source_file", "context", "audit_verdict"])
        for e in kg.get("edges", []):
            if filter_reject and e.get("audit_verdict") == "reject":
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
                e.get("audit_verdict", ""),
            ])

    exported = total_edges - filtered

    # 6. 输出统计
    print(f"导出完成!")
    print(f"  - 实体数: {len(kg.get('entities', []))}")
    print(f"  - 关系总数: {total_edges}")
    print(f"  - 导出关系: {exported}")
    if filter_reject:
        print(f"  - 过滤reject: {filtered}")
    else:
        print(f"  - 未开启reject过滤")
    print(f"  - CSV文件位置: {import_dir}/")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="导出 knowledge_graph_enhanced.json 为 CSV")
    parser.add_argument("--client-dir", default="../clients/baishan", help="客户目录路径")
    parser.add_argument("--filter-reject", action="store_true", help="过滤掉 audit_verdict == reject 的边")
    args = parser.parse_args()

    export_to_csv(args.client_dir, filter_reject=args.filter_reject)

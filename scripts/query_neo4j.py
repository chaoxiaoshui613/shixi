"""
Query Neo4j knowledge graph statistics and health metrics.

Usage:
    python query_neo4j.py --uri bolt://192.168.77.187:7687 --password <password>
"""
from __future__ import annotations

import argparse
from neo4j import GraphDatabase


def query_stats(uri: str, user: str, password: str) -> None:
    driver = GraphDatabase.driver(uri, auth=(user, password))

    with driver.session() as session:
        print("=" * 60)
        print("📊 Neo4j 知识图谱统计报告")
        print("=" * 60)

        # 1. 总节点数
        total_nodes = session.run("MATCH (n:Entity) RETURN count(n) AS c").single()["c"]
        print(f"\n📦 总实体数: {total_nodes}")

        # 2. 总关系数
        total_rels = session.run("MATCH ()-[r]->() RETURN count(r) AS c").single()["c"]
        print(f"🔗 总关系数: {total_rels}")

        # 3. 节点类型分布
        print(f"\n📑 实体类型分布:")
        print("-" * 40)
        for record in session.run(
            "MATCH (n:Entity) RETURN n.type AS t, count(*) AS c ORDER BY c DESC"
        ):
            t, c = record["t"], record["c"]
            bar = "█" * int(c / max(1, total_nodes) * 30)
            print(f"  {t:12s} {c:4d} {bar}")

        # 4. 关系类型分布（Top 15）
        print(f"\n🔗 关系类型分布 (Top 15):")
        print("-" * 40)
        for record in session.run(
            "MATCH ()-[r]->() RETURN r.relation_type AS t, count(*) AS c ORDER BY c DESC LIMIT 15"
        ):
            t, c = record["t"], record["c"]
            bar = "█" * int(c / max(1, total_rels) * 30)
            print(f"  {t:18s} {c:4d} {bar}")

        # 5. AI 生成边统计
        print(f"\n🤖 AI 生成边统计:")
        print("-" * 40)
        ai_total = session.run(
            "MATCH ()-[r]->() WHERE r.confidence = 'ai_generated' RETURN count(r) AS c"
        ).single()["c"]
        print(f"  AI 生成边总数: {ai_total}")
        if ai_total > 0:
            for record in session.run(
                "MATCH ()-[r]->() WHERE r.confidence = 'ai_generated' "
                "RETURN r.audit_verdict AS v, count(*) AS c ORDER BY c DESC"
            ):
                v, c = record["v"], record["c"]
                v = v if v else "未审计"
                icon = "✅" if v == "pass" else "❌" if v == "reject" else "⏳"
                print(f"  {icon} {v:12s}: {c}")

        # 6. 连接度 TOP 10
        print(f"\n🏆 连接度 TOP 10 实体:")
        print("-" * 40)
        print(f"  {'排名':4s} {'实体名':20s} {'类型':10s} {'连接数':6s}")
        print("-" * 40)
        rank = 1
        for record in session.run(
            "MATCH (n:Entity)-[r]-() RETURN n.name AS name, n.type AS t, count(r) AS c ORDER BY c DESC LIMIT 10"
        ):
            name, t, c = record["name"], record["t"], record["c"]
            print(f"  {rank:4d} {name:20s} {t:10s} {c:6d}")
            rank += 1

        # 7. 孤立节点
        print(f"\n⚠️ 孤立节点 (无任何连接):")
        print("-" * 40)
        isolated = list(session.run(
            "MATCH (n:Entity) WHERE NOT (n)-[]-() RETURN n.name AS name, n.type AS t ORDER BY t, name"
        ))
        if isolated:
            print(f"  总数: {len(isolated)}")
            for record in isolated[:20]:
                print(f"  - {record['name']} ({record['t']})")
            if len(isolated) > 20:
                print(f"  ... 还有 {len(isolated) - 20} 个")
        else:
            print("  无孤立节点 ✅")

        # 8. 数据健康度评分
        print(f"\n📈 数据健康度:")
        print("-" * 40)
        orphan_ratio = len(isolated) / max(1, total_nodes) * 100
        avg_degree = (total_rels * 2) / max(1, total_nodes)  # 每条边贡献2个连接
        ai_reject = session.run(
            "MATCH ()-[r]->() WHERE r.audit_verdict = 'reject' RETURN count(r) AS c"
        ).single()["c"]

        health_score = 100
        health_score -= min(orphan_ratio * 2, 30)  # 孤立节点扣分
        health_score -= min(ai_reject * 0.5, 20)   # 被拒绝的AI边扣分
        health_score = max(0, health_score)

        score_bar = "█" * int(health_score / 100 * 30) + "░" * (30 - int(health_score / 100 * 30))
        print(f"  综合评分: {health_score:.0f}/100")
        print(f"  {score_bar}")
        print(f"  平均连接度: {avg_degree:.1f}")
        print(f"  孤立节点占比: {orphan_ratio:.1f}%")
        print(f"  AI 边拒绝数: {ai_reject}")

    driver.close()
    print(f"\n{'=' * 60}")


def main():
    parser = argparse.ArgumentParser(description="查询 Neo4j 知识图谱统计")
    parser.add_argument("--uri", default="bolt://192.168.77.187:7687", help="Neo4j URI")
    parser.add_argument("--user", default="neo4j", help="用户名")
    parser.add_argument("--password", required=True, help="密码")
    args = parser.parse_args()

    query_stats(args.uri, args.user, args.password)


if __name__ == "__main__":
    main()

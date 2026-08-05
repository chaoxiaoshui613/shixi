"""
分析知识图谱主题领域，生成需要补充的行业材料清单和搜索关键词。

用法:
-----
python analyze_kg_gaps.py --neo4j-password <password>
python analyze_kg_gaps.py --neo4j-password <password> --output materials.txt
"""
import json
import os
import urllib.request
import argparse
from collections import Counter

from neo4j import GraphDatabase

DEFAULT_API_URL = os.environ.get("DOC2GEO_API_URL", "http://192.168.77.99:3000")
DEFAULT_API_KEY = os.environ.get("DOC2GEO_API_KEY", "")
DEFAULT_MODEL = os.environ.get("DOC2GEO_MODEL", "deepseek-v4-flash")
DEFAULT_NEO4J_URI = os.environ.get("DOC2GEO_NEO4J_URI", "bolt://192.168.77.187:7687")
DEFAULT_NEO4J_USER = os.environ.get("DOC2GEO_NEO4J_USER", "neo4j")


def call_llm(url, key, model, system, user, max_tokens=4096, temp=0.3):
    body = json.dumps({
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "max_tokens": max_tokens,
        "temperature": temp,
    }).encode()
    req = urllib.request.Request(
        f"{url.rstrip('/')}/v1/chat/completions",
        data=body,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"},
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read())["choices"][0]["message"]["content"]


def main():
    parser = argparse.ArgumentParser(description="分析知识图谱，生成需要补充的材料清单和搜索关键词")
    parser.add_argument("--neo4j-uri", default=DEFAULT_NEO4J_URI, help="Neo4j Bolt URI")
    parser.add_argument("--neo4j-user", default=DEFAULT_NEO4J_USER, help="Neo4j 用户名")
    parser.add_argument("--neo4j-password", required=True, help="Neo4j 密码（必填）")
    parser.add_argument("--output", default="", help="输出文件路径（默认输出到终端）")
    parser.add_argument("--api-url", default=DEFAULT_API_URL, help="LLM API 地址")
    parser.add_argument("--api-key", default=DEFAULT_API_KEY, help="API Key")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="模型名称")
    args = parser.parse_args()

    driver = GraphDatabase.driver(args.neo4j_uri, auth=(args.neo4j_user, args.neo4j_password))

    print("正在从 Neo4j 查询知识图谱...")
    entities = []
    with driver.session() as s:
        r = s.run("MATCH (n:Entity) RETURN n.id AS id, n.name AS name, n.type AS type, n.observations AS observations")
        for rec in r:
            obs = rec["observations"]
            if isinstance(obs, str):
                try:
                    obs = json.loads(obs)
                except Exception:
                    obs = [obs]
            entities.append({
                "id": rec["id"],
                "name": rec["name"],
                "type": rec["type"] or "unknown",
                "observations": obs or [],
            })

    type_counts = Counter(e["type"] for e in entities)
    with_def = [e for e in entities if any(not o.startswith("变体:") for o in e["observations"])]
    no_def = [e for e in entities if not any(not o.startswith("变体:") for o in e["observations"])]

    summary_lines = []
    summary_lines.append(f"知识图谱包含 {len(entities)} 个实体")
    summary_lines.append(f"\n按类型分布:")
    for t, c in type_counts.most_common():
        summary_lines.append(f"  {t}: {c} 个")
    summary_lines.append(f"\n有定义的实体: {len(with_def)} 个")
    summary_lines.append(f"无定义的实体: {len(no_def)} 个")

    with driver.session() as s:
        r = s.run(
            "MATCH (n:Entity)-[r]-(m:Entity) "
            "WITH n, count(r) AS deg ORDER BY deg DESC LIMIT 30 "
            "RETURN n.name AS name, n.type AS type, n.observations AS observations, deg"
        )
        summary_lines.append(f"\nTop 30 核心实体:")
        for rec in r:
            obs = rec["observations"]
            if isinstance(obs, str):
                try:
                    obs = json.loads(obs)
                except Exception:
                    obs = [obs]
            desc = next((o for o in (obs or []) if not o.startswith("变体:")), "")
            summary_lines.append(f"  - {rec['name']} ({rec['type']}, 度={rec['deg']}): {desc[:100]}")

    with driver.session() as s:
        r = s.run(
            "MATCH ()-[r:RELATION]->() "
            "RETURN r.relation_type AS rel, count(*) AS cnt "
            "ORDER BY cnt DESC LIMIT 20"
        )
        summary_lines.append(f"\n关系类型分布:")
        for rec in r:
            summary_lines.append(f"  {rec['rel']}: {rec['cnt']} 条")

    driver.close()
    kg_summary = "\n".join(summary_lines)

    system_prompt = (
    "你是一个网络安全行业的内容研究员。你的任务是根据知识图谱的主题领域，"
    "生成一份【行业材料搜集清单】，用于辅助撰写技术文章。\n\n"
    "输出格式（严格JSON）：\n"
    "{\n"
    '  "domain_summary": "一句话描述知识图谱覆盖的技术领域",\n'
    '  "knowledge_gaps": ["图谱中缺失或薄弱的知识领域1", "缺失的知识领域2", ...],\n'
    '  "recommended_materials": [\n'
    '    {"category": "材料类别", "why": "为什么需要这类材料（对文章的价值）"},\n'
    '    ...\n'
    '  ],\n'
    '  "search_strategy": "推荐的搜索策略和优先级（用自然语言描述去哪里找、怎么找）"\n'
    "}"
)
    user_prompt = f"知识图谱概况：\n\n{kg_summary}\n\n请分析并输出JSON。"

    print(f"图谱摘要: {len(kg_summary)} 字符")
    print(f"\n正在调用模型 {args.model} 分析材料需求...")
    result = call_llm(args.api_url, args.api_key, args.model, system_prompt, user_prompt)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"分析结果已保存到: {args.output}")
    else:
        print("\n" + result)


if __name__ == "__main__":
    main()

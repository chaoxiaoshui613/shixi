"""
事实校验脚本：输入一段话，结合知识图谱判断是否合理。

用法:
-----
# 直接输入段落
python verify_fact.py --text "YUNDUN Web安全加速产品支持定向威胁诱捕" --neo4j-password zhangxun123

# 从文件读取
python verify_fact.py --text-file claim.txt --neo4j-password zhangxun123

# 输出到文件
python verify_fact.py --text-file claim.txt --neo4j-password zhangxun123 --output result.txt
"""
import json
import urllib.request
import urllib.error
import argparse
from pathlib import Path

from neo4j import GraphDatabase


DEFAULT_API_URL = "http://192.168.77.99:3000"
DEFAULT_API_KEY = "sk-llE8aJO9HFVogbBgab8cyWVFDuDIrw8PUxxXyI5w9n7IHbIP"
DEFAULT_MODEL = "deepseek-v4-flash"
DEFAULT_NEO4J_URI = "bolt://192.168.77.187:7687"
DEFAULT_NEO4J_USER = "neo4j"


def call_llm(api_url: str, api_key: str, model: str, system_prompt: str, user_prompt: str, max_tokens: int = 2048, temperature: float = 0.2) -> str:
    """调用 OpenAI-compatible API."""
    url = f"{api_url.rstrip('/')}/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }
    body = json.dumps({
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "max_tokens": max_tokens,
        "temperature": temperature,
    }).encode()

    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            result = json.loads(resp.read())
            return result["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}: {e.read().decode()}")
    except Exception as e:
        raise RuntimeError(f"请求失败: {e}")


def query_relevant_kg(uri: str, user: str, password: str, keywords: list[str]) -> str:
    """从 Neo4j 查询与关键词相关的实体和关系作为事实依据。"""
    driver = GraphDatabase.driver(uri, auth=(user, password))
    lines = []

    try:
        with driver.session() as session:
            # 1. 模糊匹配名称或ID包含关键词的实体
            all_entities = []
            for kw in keywords:
                kw_clean = kw.strip()
                if len(kw_clean) < 2:
                    continue
                result = session.run(
                    "MATCH (n:Entity) "
                    "WHERE n.name CONTAINS $kw OR n.id CONTAINS $kw "
                    "RETURN DISTINCT n.id AS id, n.name AS name, n.type AS type, n.observations AS observations "
                    "LIMIT 10",
                    {"kw": kw_clean}
                )
                for record in result:
                    obs_raw = record["observations"]
                    observations = []
                    if obs_raw:
                        try:
                            if isinstance(obs_raw, str):
                                observations = json.loads(obs_raw)
                            elif isinstance(obs_raw, list):
                                observations = obs_raw
                        except Exception:
                            observations = [str(obs_raw)]
                    all_entities.append({
                        "id": record["id"],
                        "name": record["name"],
                        "type": record["type"] or "unknown",
                        "observations": observations,
                    })

            # 去重
            seen = set()
            unique_entities = []
            for e in all_entities:
                if e["id"] not in seen:
                    seen.add(e["id"])
                    unique_entities.append(e)

            lines.append(f"相关实体（共 {len(unique_entities)} 个）:\n")
            for e in unique_entities:
                name = e["name"]
                etype = e["type"]
                desc = ""
                for o in e["observations"]:
                    if not o.startswith("变体:"):
                        desc = o[:200]
                        break
                if not desc and e["observations"]:
                    desc = e["observations"][0][:200]
                lines.append(f"- {name} ({etype}): {desc}")

            # 2. 查询这些实体之间的关系
            if unique_entities:
                entity_ids = [e["id"] for e in unique_entities]
                entity_names = {e["id"]: e["name"] for e in unique_entities}
                lines.append(f"\n\n实体间关系:\n")

                result = session.run(
                    "MATCH (s:Entity)-[r:RELATION]->(t:Entity) "
                    "WHERE s.id IN $ids AND t.id IN $ids "
                    "AND NOT r.relation_type IN ['has_variant', 'has_definition'] "
                    "AND (r.audit_verdict IS NULL OR r.audit_verdict <> 'reject') "
                    "RETURN s.name AS src, r.relation_type AS rel, t.name AS tgt, r.context AS ctx "
                    "LIMIT 50",
                    {"ids": entity_ids}
                )
                for record in result:
                    ctx = record["ctx"] or ""
                    if ctx:
                        lines.append(f"- {record['src']} --[{record['rel']}]--> {record['tgt']} ({ctx[:60]})")
                    else:
                        lines.append(f"- {record['src']} --[{record['rel']}]--> {record['tgt']}")

            # 3. 如果关键词太少，补充查询核心实体
            if len(unique_entities) < 5:
                lines.append(f"\n\n参考背景（知识图谱核心实体）:\n")
                result = session.run(
                    "MATCH (n:Entity)-[r]-(m:Entity) "
                    "WITH n, count(r) AS degree "
                    "ORDER BY degree DESC LIMIT 20 "
                    "RETURN n.id AS id, n.name AS name, n.type AS type, n.observations AS observations"
                )
                for record in result:
                    obs_raw = record["observations"]
                    desc = ""
                    if obs_raw:
                        try:
                            obs = json.loads(obs_raw) if isinstance(obs_raw, str) else obs_raw
                            for o in obs:
                                if not o.startswith("变体:"):
                                    desc = o[:100]
                                    break
                        except Exception:
                            pass
                    lines.append(f"- {record['name']} ({record['type']}): {desc}")

    finally:
        driver.close()

    return "\n".join(lines)


def extract_keywords(text: str) -> list[str]:
    """简单的关键词提取（基于中文分词规则，无需额外依赖）。
    提取长度>=2的词语，过滤常见停用词。
    """
    # 简单规则：按标点和空格切分，再按常见分隔符切
    import re
    # 先去掉标点
    clean = re.sub(r'[，。！？、；：""''（）【】《》\n,.!?;:"\'()\[\]<>]', ' ', text)
    words = clean.split()
    # 过滤停用词
    stopwords = {
        '的', '了', '是', '在', '我', '有', '和', '就', '不', '人', '都', '一', '一个',
        '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有', '看', '好',
        '自己', '这', '那', '什么', '怎么', '为什么', '可以', '能', '能够', '可以',
        '支持', '提供', '进行', '通过', '基于', '以及', '包括', '等', '等多',
        '产品', '服务', '技术', '系统', '功能', '能力', '解决方案',
    }
    keywords = []
    for w in words:
        w = w.strip()
        if len(w) >= 2 and w not in stopwords:
            keywords.append(w)
    # 取前 10 个关键词
    return keywords[:10]


def verify_fact(text: str, kg_facts: str, api_url: str, api_key: str, model: str) -> str:
    """调用 LLM 进行事实校验."""

    system_prompt = (
        "你是一位严谨的技术事实核查专家。你的任务是根据知识图谱中的事实依据，"
        "判断用户输入的一段话是否合理、准确。\n\n"
        "核查原则：\n"
        "1. 以知识图谱中的事实为主要依据，但不要机械比对——知识图谱可能不完整\n"
        "2. 如果知识图谱中有明确证据支持或反驳，直接给出结论\n"
        "3. 如果知识图谱中没有相关信息，标注为\"无法确认\"，不要凭空判断\n"
        "4. 关注关键事实：品牌归属、产品功能、技术参数、关系描述\n"
        "5. 如果原文有部分正确、部分错误，分别指出\n\n"
        "输出格式（严格遵循）：\n"
        "【结论】：合理 / 部分合理 / 不合理 / 无法确认\n"
        "【置信度】：高 / 中 / 低\n"
        "【详细分析】：\n"
        "- 正确的部分：...\n"
        "- 错误或存疑的部分：...\n"
        "- 知识图谱依据：引用具体的实体和关系\n"
        "【建议】：..."
    )

    user_prompt = (
        f"## 待核查的段落\n\n{text}\n\n"
        f"## 知识图谱中的事实依据\n\n{kg_facts}\n\n"
        f"请根据以上事实依据，对段落进行事实核查，输出结构化的核查报告。"
    )

    return call_llm(api_url, api_key, model, system_prompt, user_prompt, max_tokens=2048, temperature=0.2)


def main():
    parser = argparse.ArgumentParser(description="结合知识图谱校验段落的事实合理性")
    parser.add_argument("--text", default="", help="待核查的段落（直接输入）")
    parser.add_argument("--text-file", default="", help="待核查段落的文件路径")
    parser.add_argument("--output", default="", help="输出文件路径（默认输出到终端）")
    parser.add_argument("--api-url", default=DEFAULT_API_URL, help="LLM API 地址")
    parser.add_argument("--api-key", default=DEFAULT_API_KEY, help="API Key")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="模型名称")
    parser.add_argument("--neo4j-uri", default=DEFAULT_NEO4J_URI, help="Neo4j Bolt URI")
    parser.add_argument("--neo4j-user", default=DEFAULT_NEO4J_USER, help="Neo4j 用户名")
    parser.add_argument("--neo4j-password", required=True, help="Neo4j 密码（必填）")
    args = parser.parse_args()

    # 读取文本
    if args.text_file:
        with open(args.text_file, "r", encoding="utf-8") as f:
            text = f.read().strip()
    elif args.text:
        text = args.text
    else:
        print("请提供 --text 或 --text-file")
        return

    print(f"待核查段落: {len(text)} 字符")

    # 提取关键词
    keywords = extract_keywords(text)
    print(f"提取关键词: {', '.join(keywords)}")

    # 查询知识图谱
    print("正在从 Neo4j 查询相关事实...")
    kg_facts = query_relevant_kg(args.neo4j_uri, args.neo4j_user, args.neo4j_password, keywords)
    print(f"知识图谱事实: {len(kg_facts)} 字符")

    # 调用 LLM 核查
    print(f"正在调用模型 {args.model} 进行事实核查...")
    result = verify_fact(text, kg_facts, args.api_url, args.api_key, args.model)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"核查结果已保存到: {args.output}")
    else:
        print("\n" + "=" * 50)
        print(result)
        print("=" * 50)


if __name__ == "__main__":
    main()

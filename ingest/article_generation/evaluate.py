"""
评估知识图谱生成的文章质量。
对比 original_article（原文）和 article_output.txt（知识图谱生成的文章），
用另一个大模型评估生成内容是否准确、完整、有无幻觉。

用法:
-----
python evaluate_article.py --neo4j-password zhangxun123

# 自定义文件路径
python evaluate_article.py --topic topic.txt --original original_article.txt --generated article_output.txt --output evaluation.txt --neo4j-password zhangxun123

# 使用不同的评估模型
python evaluate_article.py --eval-model qwen3.5-plus --eval-api-key sk-xxx --neo4j-password zhangxun123
"""
import json
import urllib.request
import urllib.error
import argparse
from pathlib import Path
from collections import Counter

from neo4j import GraphDatabase


DEFAULT_API_URL = "http://192.168.77.99:3000"
DEFAULT_API_KEY = "sk-llE8aJO9HFVogbBgab8cyWVFDuDIrw8PUxxXyI5w9n7IHbIP"
DEFAULT_MODEL = "deepseek-v4-flash"
DEFAULT_NEO4J_URI = "bolt://192.168.77.187:7687"
DEFAULT_NEO4J_USER = "neo4j"


def call_llm(api_url: str, api_key: str, model: str, system_prompt: str, user_prompt: str, max_tokens: int = 4096, temperature: float = 0.3) -> str:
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


def _extract_keywords(text: str) -> list[str]:
    """提取关键词，与 generate_article.py 保持一致."""
    import re
    clean = re.sub(r'[，。！？、；：""''（）【】《》\n,.!?;:"\'()<>]', ' ', text)
    try:
        import jieba
        words = list(jieba.analyse.extract_tags(clean, topK=15)
                     if hasattr(jieba, 'analyse')
                     else jieba.cut_for_search(clean))
    except ImportError:
        words = clean.split()
    stopwords = {
        '的', '了', '是', '在', '我', '有', '和', '就', '不', '人', '都', '一', '一个',
        '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有', '看', '好',
        '自己', '这', '那', '什么', '怎么', '为什么', '可以', '能', '能够',
        '支持', '提供', '进行', '通过', '基于', '以及', '包括', '等', '等多',
        '产品', '服务', '技术', '系统', '功能', '能力', '解决方案', '企业', '用户',
        '如何', '帮助', '防御', '实现', '使用', '需要', '本文', '介绍',
    }
    keywords = []
    for w in words:
        w = w.strip()
        if len(w) >= 2 and w not in stopwords and w not in keywords:
            keywords.append(w)
    return keywords[:12]


def query_neo4j_entities(uri: str, user: str, password: str, user_text: str) -> str:
    """从 Neo4j 查询与主题相关的实体和关系，用于评估时验证事实准确性.

    只查询与主题关键词匹配的实体及其关系，不查全库。
    """
    driver = GraphDatabase.driver(uri, auth=(user, password))
    lines = []
    keywords = _extract_keywords(user_text)

    if not keywords:
        driver.close()
        return "（未提取到关键词，无法查询相关实体）"

    try:
        with driver.session() as session:
            # 1. 按关键词匹配实体
            all_entities = []
            for kw in keywords:
                if len(kw.strip()) < 2:
                    continue
                result = session.run(
                    "MATCH (n:Entity) "
                    "WHERE n.name CONTAINS $kw OR n.id CONTAINS $kw "
                    "RETURN DISTINCT n.id AS id, n.name AS name, "
                    "n.type AS type, n.observations AS observations "
                    "LIMIT 10",
                    {"kw": kw.strip()}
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
            entities = []
            for e in all_entities:
                if e["id"] not in seen:
                    seen.add(e["id"])
                    entities.append(e)

            lines.append(f"与主题相关的知识图谱实体（共 {len(entities)} 个）:\n")
            for e in entities:
                name = e["name"]
                etype = e["type"]
                desc = ""
                for o in e["observations"]:
                    if not o.startswith("变体:"):
                        desc = o[:200]
                        break
                lines.append(f"- {name} ({etype}): {desc}")

            # 2. 查询这些实体之间的关系
            if entities:
                entity_ids = [e["id"] for e in entities]
                lines.append(f"\n\n这些实体之间的关系:\n")
                result = session.run(
                    "MATCH (s:Entity)-[r:RELATION]->(t:Entity) "
                    "WHERE s.id IN $ids AND t.id IN $ids "
                    "AND NOT r.relation_type IN ['has_variant', 'has_definition'] "
                    "AND (r.audit_verdict IS NULL OR r.audit_verdict <> 'reject') "
                    "RETURN s.name AS src, r.relation_type AS rel, t.name AS tgt, r.context AS ctx",
                    {"ids": entity_ids}
                )
                for record in result:
                    ctx = record.get("ctx", "") or ""
                    line = f"- {record['src']} --[{record['rel']}]--> {record['tgt']}"
                    if ctx:
                        line += f" ({ctx[:80]})"
                    lines.append(line)

    finally:
        driver.close()

    return "\n".join(lines)


def evaluate_article(topic: str, original: str, generated: str, kg_facts: str) -> str:
    """构建评估提示词，调用评估 LLM."""

    system_prompt = (
        "你是一位严谨的技术内容质量审核专家。你的任务是对比一篇原文和一篇基于知识图谱生成的文章，"
        "评估生成文章的质量。\n\n"
        "**重要声明：你需要评估的只有\"知识图谱生成的文章\"这一部分。**\n"
        "其他内容（主题摘要、原文、知识图谱事实依据）都是参考材料，不是被评估的对象。\n\n"
        "评估维度（请逐项评分 1-10 分，并给出详细理由）：\n"
        "1. 事实准确性：生成文章中的技术描述是否与原文一致？是否存在事实错误或幻觉？\n"
        "2. 完整性：原文中的关键信息是否都被覆盖？是否有重要遗漏？\n"
        "3. 一致性：生成文章是否偏离了原文的核心观点？\n"
        "4. 知识图谱利用合理性：评估的不是\"用了多少图谱实体\"，而是\"用得好不好\"：\n"
        "   - 文章正文是否引用了与主题相关的图谱实体？不相关的实体引入是减分项\n"
        "   - 引用的图谱关系是否与原文描述一致？错误的关联引用是严重问题\n"
        "   - 是否因为知识图谱的引入造成了事实混淆或场景归属错误？\n"
        "   - 知识图谱的引用是否真正增强了技术描述的深度？如果引用后反而让描述更模糊，是减分项\n"
        "   - 如果生成文章完全没有利用知识图谱但内容准确完整，应给中等分数（5-6分），而非低分\n"
        "   - 如果生成文章大量引入无关图谱实体导致事实错误，应给低分（1-3分）\n"
        "5. 专业深度：相比原文，生成文章的技术深度是否足够？\n\n"
        "请输出严格的结构化评审报告，包含：\n"
        "- 各维度评分与理由\n"
        "- 发现的具体事实错误（如果有）\n"
        "- 发现的具体遗漏（如果有）\n"
        "- 知识图谱利用的具体分析（正文中有哪些引用是合理的，哪些是有问题的）\n"
        "- 总体评价与改进建议\n"
        "- 最终结论：\"通过\"、\"需修改\" 或 \"不通过\""
    )

    user_prompt = (
        f"【以下内容中，只有\"知识图谱生成的文章\"是需要你评估的对象，其余都是参考材料】\n\n"
        f"---\n"
        f"## 一、主题摘要（参考）\n\n{topic}\n\n"
        f"---\n"
        f"## 二、原文（参考，用于对比）\n\n{original}\n\n"
        f"---\n"
        f"## 三、知识图谱生成的文章（★ 这是你需要评估的文章正文 ★）\n\n{generated}\n\n"
        f"---\n"
        f"## 四、知识图谱事实依据（参考，仅用于核实技术细节，不是文章的一部分）\n\n{kg_facts}\n\n"
        f"---\n\n"
        "请基于以上内容，对\"知识图谱生成的文章\"逐项评估，输出结构化评审报告。\n\n"
        "特别提醒：\n"
        "1. **你需要评估的 ONLY 是\"知识图谱生成的文章\"这一部分**，其余都是参考材料。\n"
        "2. 知识图谱事实依据是背景参考，不是文章的内容。如果文章正文本身没有包含它，不要将其视为\"文章附带图谱\"。\n"
        "3. 知识图谱利用合理性维度的评分标准不是\"用了多少实体\"，而是\"文章正文中的引用是否合理\"。"
    )

    return call_llm(
        api_url=DEFAULT_API_URL,
        api_key=DEFAULT_API_KEY,
        model=DEFAULT_MODEL,
        system_prompt=system_prompt,
        user_prompt=user_prompt,
        max_tokens=4096,
        temperature=0.3,
    )


def main():
    parser = argparse.ArgumentParser(description="评估知识图谱生成的文章质量")
    parser.add_argument("--topic", default="topic.txt", help="主题摘要文件")
    parser.add_argument("--original", default="original_article.txt", help="原文文件")
    parser.add_argument("--generated", default="article_output.txt", help="知识图谱生成的文章文件")
    parser.add_argument("--output", default="evaluation.txt", help="评估报告输出文件")
    parser.add_argument("--eval-api-url", default=DEFAULT_API_URL, help="评估 LLM API 地址")
    parser.add_argument("--eval-api-key", default=DEFAULT_API_KEY, help="评估 LLM API Key")
    parser.add_argument("--eval-model", default=DEFAULT_MODEL, help="评估 LLM 模型名称")
    parser.add_argument("--neo4j-uri", default=DEFAULT_NEO4J_URI, help="Neo4j Bolt URI")
    parser.add_argument("--neo4j-user", default=DEFAULT_NEO4J_USER, help="Neo4j 用户名")
    parser.add_argument("--neo4j-password", required=True, help="Neo4j 密码（必填）")
    args = parser.parse_args()

    # 校验文件存在
    for fname, label in [(args.topic, "主题摘要"), (args.original, "原文"), (args.generated, "生成文章")]:
        if not Path(fname).exists():
            print(f"文件不存在: {fname}（{label}）")
            return

    # 读取文件
    with open(args.topic, "r", encoding="utf-8") as f:
        topic = f.read().strip()
    with open(args.original, "r", encoding="utf-8") as f:
        original = f.read().strip()
    with open(args.generated, "r", encoding="utf-8") as f:
        generated = f.read().strip()

    print(f"主题摘要: {len(topic)} 字符")
    print(f"原文: {len(original)} 字符")
    print(f"生成文章: {len(generated)} 字符")

    print("正在从 Neo4j 查询知识图谱事实...")
    kg_facts = query_neo4j_entities(args.neo4j_uri, args.neo4j_user, args.neo4j_password, user_text=topic)
    print(f"知识图谱事实: {len(kg_facts)} 字符")

    print(f"正在调用评估模型 {args.eval_model} 进行评审...")
    evaluation = evaluate_article(topic, original, generated, kg_facts)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(evaluation)
    print(f"评估报告已保存到: {args.output}")


if __name__ == "__main__":
    main()
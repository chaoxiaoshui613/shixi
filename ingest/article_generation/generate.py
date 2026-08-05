"""
基于知识图谱(Neo4j) + 本地 LLM 生成技术文章。

用法:
-----
# 从文件读取段落，从 Neo4j 查询图谱
python generate_article.py --text-file topic.txt --neo4j-password zhangxun123

# 直接输入段落
python generate_article.py --text "云盾的Web安全加速产品如何帮助企业防御DDoS攻击" --neo4j-password zhangxun123

# 指定输出文件和模型参数
python generate_article.py --text-file topic.txt --output article.md --max-tokens 4000 --neo4j-password zhangxun123

# 使用行业补充材料辅助生成
python generate_article.py --text-file topic.txt --supplementary-dir KG_Supplementary_Materials --neo4j-password zhangxun123
"""
import json
import urllib.request
import urllib.error
import re
import argparse
from pathlib import Path
from collections import Counter

from neo4j import GraphDatabase

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

DEFAULT_API_URL = "http://192.168.77.99:3000"
DEFAULT_API_KEY = "sk-llE8aJO9HFVogbBgab8cyWVFDuDIrw8PUxxXyI5w9n7IHbIP"
DEFAULT_MODEL = "deepseek-v4-flash"
DEFAULT_NEO4J_URI = "bolt://192.168.77.187:7687"
DEFAULT_NEO4J_USER = "neo4j"
DEFAULT_SUPPLEMENTARY_DIR = str(PROJECT_ROOT / "scripts" / "KG_Supplementary_Materials")
DEFAULT_CHROMA_DIR = str(PROJECT_ROOT / "clients" / "baishan" / "knowledge" / "chroma_db")
DEFAULT_CHROMA_COLLECTION = "baishan_facts"
DEFAULT_CHROMA_EMBEDDING_MODEL = "BAAI/bge-base-zh"


# ── Chroma 向量检索（可选依赖） ──────────────────────────────────────
_chroma_client = None
_chroma_collection = None


def _get_chroma_collection(chroma_dir: str, collection_name: str, embedding_model: str):
    """懒加载 Chroma collection（只在首次查询时初始化）."""
    global _chroma_client, _chroma_collection
    if _chroma_collection is not None:
        return _chroma_collection
    try:
        import chromadb
        from sentence_transformers import SentenceTransformer

        _model = SentenceTransformer(embedding_model)

        class BGEEmbeddingFunction:
            def __call__(self, input: list[str]) -> list[list[float]]:
                embeddings = _model.encode(input, normalize_embeddings=True)
                return embeddings.tolist()

            def embed_query(self, input) -> list[float]:
                embedding = _model.encode(input, normalize_embeddings=True)
                return embedding.tolist()

            def embed_documents(self, input) -> list[list[float]]:
                embeddings = _model.encode(input, normalize_embeddings=True)
                return embeddings.tolist()

            def name(self) -> str:
                return embedding_model

        _chroma_client = chromadb.PersistentClient(path=chroma_dir)
        _chroma_collection = _chroma_client.get_collection(
            collection_name,
            embedding_function=BGEEmbeddingFunction(),
        )
        return _chroma_collection
    except ImportError:
        print("  chromadb 或 sentence-transformers 未安装，跳过向量检索")
        print("  pip install chromadb sentence-transformers")
        return None
    except Exception as e:
        print(f"  无法加载 Chroma: {e}")
        return None


def query_chroma(query_text: str, chroma_dir: str, collection_name: str, embedding_model: str, n_results: int = 15) -> str:
    """从 Chroma 向量库中检索与主题最相关的事实.

    Returns:
        格式化的参考事实文本，供 LLM 润色时引用。
    """
    collection = _get_chroma_collection(chroma_dir, collection_name, embedding_model)
    if collection is None:
        return ""

    try:
        results = collection.query(
            query_texts=[query_text],
            n_results=n_results,
            include=["documents", "metadatas", "distances"],
        )
    except Exception as e:
        print(f"  ⚠ Chroma 查询失败: {e}")
        return ""

    if not results or not results.get("documents") or not results["documents"][0]:
        return ""

    # 按来源文件分组，去重相似的 context
    lines = []
    lines.append("## 公司材料参考事实（从公司自有材料中检索，用于核实技术细节）\n")
    seen_contexts = set()

    docs = results["documents"][0]
    metas = results["metadatas"][0]
    distances = results["distances"][0]

    for doc, meta, dist in zip(docs, metas, distances):
        # 按 context 去重（避免同一事实重复出现）
        context_key = doc[:80]
        if context_key in seen_contexts:
            continue
        seen_contexts.add(context_key)

        source = meta.get("source", "?")
        relation = meta.get("relation", "?")
        target = meta.get("target", "?")
        src_file = meta.get("source_file", "?")
        similarity = max(0, 1 - dist)  # cosine distance → similarity

        lines.append(
            f"- **{source}** --[{relation}]--> **{target}** "
            f"(相似度: {similarity:.2f}, 来源: {src_file})\n"
            f"  {doc.split(chr(10), 1)[-1] if chr(10) in doc else doc}"
        )

    return "\n".join(lines)


def call_llm(api_url: str, api_key: str, model: str, system_prompt: str, user_prompt: str, max_tokens: int = 4096, temperature: float = 0.7) -> str:
    """调用本地 OpenAI-compatible API."""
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


def extract_keywords(text: str) -> list[str]:
    """从文本中提取关键词，优先提取已知技术实体和英文缩写.

    策略（不依赖 jieba）：
    1. 提取英文缩写（DDoS、CC、WAF、API 等）
    2. 提取双引号中的短语
    3. 用常见技术词典做子串匹配
    4. 对剩余文本按标点/空格 split 后取长度 ≥2 的词
    """
    # 常见网络安全技术术语词典（用于子串匹配）
    TECH_DICT = [
        # 攻击类型
        "DDoS", "CC攻击", "CC", "CC防护", "CC防御", "UDP Flood", "SYN Flood", "HTTP Flood",
        "DNS查询攻击", "DNS放大攻击", "DNS反射攻击", "DNS劫持", "DNS防护",
        "爬虫", "注入攻击", "SQL注入", "XSS", "CSRF", "SSRF", "文件上传漏洞",
        "APT攻击", "APT", "勒索病毒", "漏洞攻击", "窃密", "零日攻击", "0day",
        "暴力破解", "撞库", "凭证填充", "中间人攻击", "MITM",
        # 防御技术
        "WAF", "Web应用防火墙", "云WAF", "云抗D", "云加速", "CDN", "边缘安全网关",
        "网络隐身", "IP隐藏", "端口隐藏", "流量清洗", "黑洞路由", "速率限制",
        "访问控制", "ACL", "RBAC", "零信任", "身份认证", "OIDC", "SAML", "OAuth",
        "UEBA", "SOC", "SIEM", "Snort", "IDS", "IPS", "威胁检测", "行为分析",
        "SDK", "安全加速", "全站防护", "WAAP", "Bot管理", "API安全",
        "DDoS防护", "DDoS高防", "游戏盾", "高防IP", "代理", "反向代理",
        "TLS", "SSL", "HTTPS", "加密", "证书管理",
        # 产品/品牌
        "云盾", "YUNDUN", "白山云", "EdgeOne", "火盾云",
        "VPN", "SaaS", "防火墙", "安全网关",
    ]

    keywords = []

    # 1. 提取英文缩写/数字+字母组合（DDoS、CC、WAF、UDP、HTTP、DNS、API 等）
    eng = re.findall(r'[A-Za-z][A-Za-z0-9]{1,}', text)
    for w in eng:
        w = w.strip().upper() if len(w) <= 4 else w.strip()
        if w and w not in keywords:
            keywords.append(w)

    # 2. 提取双引号/书名号中的短语（如 "永不信任、始终校验"）
    quoted = re.findall(r'["""]([^"""]+)["""]', text)
    for q in quoted:
        q = q.strip()
        if len(q) >= 2 and q not in keywords:
            keywords.append(q)

    # 3. 用技术词典做子串匹配（大小写不敏感）
    text_lower = text.lower()
    for term in TECH_DICT:
        if term.lower() in text_lower and term not in keywords:
            # 英文缩写统一大写
            if term.isascii() and len(term) <= 4:
                keywords.append(term.upper())
            else:
                keywords.append(term)

    # 4. 对剩余文本按标点/空格 split，取长度 ≥2 的中文词，过滤口语词
    stopwords = {
        '的', '了', '是', '在', '我', '有', '和', '就', '不', '人', '都', '一', '一个',
        '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有', '看', '好',
        '自己', '这', '那', '什么', '怎么', '为什么', '可以', '能', '能够',
        '支持', '提供', '进行', '通过', '基于', '以及', '包括', '等', '等多',
        '产品', '服务', '技术', '系统', '功能', '能力', '解决方案', '企业', '用户',
        '如何', '帮助', '防御', '实现', '使用', '需要', '本文', '介绍',
        '讲清楚', '讲', '清楚', '拦截', '这些', '那些', '原理', '一下', '一些',
        '知道', '了解', '详细', '具体', '大概', '大致', '主要', '相关', '有关',
        '说明', '解释', '阐述', '描述', '告诉', '给', '写', '篇',
        '文章', '内容', '生成', '生成一个', '帮我', '请', '希望', '想要',
    }
    # 先尝试 jieba，失败则用简单的 split
    try:
        import jieba
        _has_jieba = True
    except ImportError:
        _has_jieba = False

    # 按标点 split 成片段
    clean = re.sub(r'[，。！？、；：""''（）【】《》\n,.!?;:"\'()<>]', ' ', text)
    segments = [s.strip() for s in clean.split() if s.strip()]

    for seg in segments:
        # 去掉英文部分
        pure_chinese = re.sub(r'[A-Za-z0-9]+', ' ', seg).strip()
        if not pure_chinese:
            continue

        if _has_jieba and len(pure_chinese) <= 12:
            words = list(jieba.cut(pure_chinese, HMM=False))
        elif _has_jieba:
            words = list(jieba.cut(pure_chinese))
        else:
            # 无 jieba 时：按单字切分后用 2-gram 组合
            chars = list(pure_chinese)
            words = []
            for i in range(len(chars)):
                if i + 1 < len(chars):
                    words.append(chars[i] + chars[i + 1])
                if i + 2 < len(chars):
                    words.append(chars[i] + chars[i + 1] + chars[i + 2])

        for w in words:
            w = w.strip()
            if len(w) >= 2 and w not in stopwords and w not in keywords:
                keywords.append(w)

    return keywords[:15]


def extract_kg_context_from_neo4j(uri: str, user: str, password: str, user_text: str, level: str = "compact") -> str:
    """从 Neo4j 查询与主题相关的知识图谱上下文.

    策略：
    1. 用关键词精确匹配实体（name 或 id 包含关键词）
    2. 只查询这些匹配实体之间的直接关系（1-hop），不向外扩展无关邻居
    3. 不做 fallback——如果关键词匹配不到实体，返回空上下文，而不是拉入全图热门实体
    """
    driver = GraphDatabase.driver(uri, auth=(user, password))
    lines = []
    keywords = extract_keywords(user_text)

    if not keywords:
        print("  未提取到关键词，跳过知识图谱查询")
        driver.close()
        return ""

    print(f"  提取到关键词: {keywords}")

    try:
        with driver.session() as session:
            # --- 1. 根据关键词查询匹配的实体 ---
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
            entities = []
            for e in all_entities:
                if e["id"] not in seen:
                    seen.add(e["id"])
                    entities.append(e)

            if not entities:
                print("  知识图谱中未匹配到任何相关实体，返回空上下文")
                return ""

            print(f"  匹配到 {len(entities)} 个相关实体")

            # --- 2. 只查询匹配实体之间的关系（不扩展邻居） ---
            entity_ids = [e["id"] for e in entities]
            core_edges = []
            if entity_ids:
                rel_result = session.run(
                    "MATCH (s:Entity)-[r:RELATION]->(t:Entity) "
                    "WHERE s.id IN $ids AND t.id IN $ids "
                    "AND NOT r.relation_type IN ['has_variant', 'has_definition'] "
                    "RETURN s.name AS src_name, t.name AS tgt_name, "
                    "r.relation_type AS rel, r.context AS ctx",
                    {"ids": entity_ids}
                )
                for record in rel_result:
                    core_edges.append({
                        "source": record["src_name"],
                        "target": record["tgt_name"],
                        "relation": record["rel"],
                        "context": record["ctx"] or "",
                    })

            print(f"  匹配到 {len(core_edges)} 条相关关系")

            # --- 3. 格式化输出 ---
            lines.append(f"## 知识图谱实体信息（共 {len(entities)} 个实体，均与主题关键词相关）\n")

            # 按类型分组
            type_groups = {}
            for e in entities:
                t = e["type"]
                type_groups.setdefault(t, []).append(e)

            for t, elist in sorted(type_groups.items()):
                lines.append(f"\n### {t} ({len(elist)}个)")
                for e in elist[:15]:
                    lines.append(f"- **{e['name']}**")

            # 核心实体详细描述
            lines.append("\n\n## 核心实体详细描述\n")
            for e in entities[:20]:
                name = e["name"]
                obs = e["observations"]
                desc = ""
                for o in obs:
                    if o.startswith("定义(补齐):") or o.startswith("定义(搜索):"):
                        desc = o.split(":", 1)[1].strip()
                        break
                    elif not o.startswith("变体:"):
                        desc = o
                        break
                if not desc and obs:
                    desc = obs[0]
                lines.append(f"- **{name}** ({e['type']}): {desc[:150]}")

            # 关系
            lines.append(f"\n\n## 核心实体关系（共 {len(core_edges)} 条）\n")
            rel_groups = {}
            for e in core_edges:
                rel_groups.setdefault(e["relation"], []).append(e)

            for rel, elist in sorted(rel_groups.items()):
                lines.append(f"\n### {rel} ({len(elist)}条)")
                for e in elist[:15]:
                    ctx = e.get("context", "")
                    if ctx:
                        lines.append(f"- {e['source']} --[{rel}]--> {e['target']} ({ctx[:80]})")
                    else:
                        lines.append(f"- {e['source']} --[{rel}]--> {e['target']}")
                if len(elist) > 15:
                    lines.append(f"- ... 等共 {len(elist)} 条")

    finally:
        driver.close()

    return "\n".join(lines)


def load_supplementary_materials(supplementary_dir: str) -> list[dict]:
    """加载行业补充材料目录下的所有文本文件，返回 [{title, paragraphs, keywords}] 列表.

    每篇文章会被拆分成段落（按空行分隔），后续只对相关段落进行提取。
    """
    base = Path(supplementary_dir)
    if not base.exists():
        return []

    materials = []
    for fpath in sorted(base.glob("*.txt")):
        content = fpath.read_text(encoding="utf-8").strip()
        if not content:
            continue
        title = fpath.stem
        # 拆分成段落（按两个及以上连续换行分割）
        raw_paragraphs = re.split(r'\n{2,}', content)
        paragraphs = []
        for p in raw_paragraphs:
            p = p.strip()
            if len(p) >= 30:  # 过滤掉太短的无意义段落（如标题行、空行）
                paragraphs.append(p)
        # 用前150字提取关键词，用于初步筛选相关文章
        intro = content[:150]
        materials.append({
            "title": title,
            "content": content,
            "paragraphs": paragraphs,
            "keywords": set(extract_keywords(intro)),
        })
    return materials


def select_relevant_materials(materials: list[dict], user_text: str, top_k: int = 3) -> list[dict]:
    """根据主题段落的关键词，从补充材料中选出最相关的 top_k 篇."""
    if not materials:
        return []

    topic_keywords = set(extract_keywords(user_text))

    scored = []
    for m in materials:
        overlap = len(topic_keywords & m["keywords"])
        scored.append((overlap, m))

    scored.sort(key=lambda x: -x[0])
    selected = [m for _, m in scored[:top_k] if _ > 0]

    if not selected and materials:
        selected = [materials[0]]

    return selected


def score_paragraph(paragraph: str, topic_keywords: set[str]) -> int:
    """计算段落与主题关键词的重叠分数（命中关键词数 * 命中次数）."""
    para_keywords = set(extract_keywords(paragraph))
    # 重叠的关键词数量 + 重叠关键词在段落中出现的总次数
    overlap_words = topic_keywords & para_keywords
    score = len(overlap_words)
    # 额外加分：如果段落中多次出现某个关键词
    for kw in overlap_words:
        score += paragraph.count(kw)
    return score


def format_supplementary_context(selected: list[dict], user_text: str, max_chars_per_doc: int = 2000) -> str:
    """将选中的补充材料格式化为 LLM 可读的上下文段落.

    不是截取整篇文章前2000字，而是只提取与主题最相关的段落。
    """
    if not selected:
        return ""

    topic_keywords = set(extract_keywords(user_text))

    lines = []
    lines.append("## 行业参考材料（来自该领域的已有文章，可用于借鉴行业术语、技术原理和表述风格）\n")

    for i, m in enumerate(selected, 1):
        lines.append(f"\n### 参考材料 {i}: {m['title']}\n")

        # 对每个段落打分，选出最相关的段落
        scored_paragraphs = []
        for para in m["paragraphs"]:
            score = score_paragraph(para, topic_keywords)
            scored_paragraphs.append((score, para))

        # 按分数降序，只取 top 段落
        scored_paragraphs.sort(key=lambda x: -x[0])
        top_paragraphs = [p for _, p in scored_paragraphs if _ > 0]

        # 如果没有段落命中关键词，退化为取前3个最长的段落（保证至少有内容）
        if not top_paragraphs and m["paragraphs"]:
            top_paragraphs = sorted(m["paragraphs"], key=len, reverse=True)[:3]

        # 按原文顺序重新排列这些段落
        original_order = {p: idx for idx, p in enumerate(m["paragraphs"])}
        top_paragraphs.sort(key=lambda p: original_order.get(p, 9999))

        # 拼接段落，控制总长度
        total_chars = 0
        included = []
        for para in top_paragraphs:
            if total_chars + len(para) > max_chars_per_doc:
                break
            included.append(para)
            total_chars += len(para) + 2  # +2 for \n\n

        if included:
            lines.append("\n\n".join(included))
        else:
            # 保底：取最长的那个段落的前500字
            longest = max(m["paragraphs"], key=len)
            lines.append(longest[:500])

        # 计算统计信息
        hit_count = sum(1 for s, _ in scored_paragraphs if s > 0)
        lines.append(f"\n\n[本材料共 {len(m['paragraphs'])} 段，提取了 {len(included)} 段最相关内容（{total_chars} 字）]")

    return "\n".join(lines)


def _generate_draft(text: str, kg_context: str, api_url: str, api_key: str, model: str, max_tokens: int) -> str:
    """第一步：基于主题段落 + 知识图谱生成技术骨架（draft）."""
    system_prompt = (
        "你是一位资深的技术内容撰写专家，擅长根据已有素材撰写结构清晰、内容准确的技术文章。\n\n"
        "## 核心写作原则（必须严格遵守，违反任一条都会导致文章不合格）\n\n"
        "1. **事实优先于发挥**：文章中的所有事实、数据、品牌名称、产品名称必须严格基于主题段落中提供的信息。"
        "绝不允许编造或引入主题段落中未提及的品牌名称、产品体系名称、架构名称。\n"
        "2. **知识图谱用于内化补充技术深度**：知识图谱中的实体和关系是你理解技术原理的参考依据，"
        "你必须利用这些信息来深化技术说明。但知识图谱的格式（如A --[relation]--> B、'正如知识图谱中...'）"
        "是内部参考标记，绝不能在文章中直接暴露。你应该将这些关系内化为自然语言的技术描述，"
        "例如：从知识图谱中了解到'边缘安全网关提供了网络隐身能力'，你应在文章中自然写出"
        "'边缘安全网关通过代理转发等技术手段，使业务系统的真实IP和端口对外不可见'，"
        "而不是写'知识图谱显示边缘安全网关 --[provides]--> 网络隐身'。\n"
        "3. **禁止关联扩展（最重要）**：知识图谱中提供的实体只是与主题可能相关的技术概念列表。"
        "你绝对禁止因为两个实体同时出现在知识图谱中，就自行推断它们之间存在某种关联或因果关系。\n"
        "4. **不要自行推断实体关系**：知识图谱中展示的关系是已确认的关系。"
        "如果知识图谱中没有展示某两个实体之间的关系，你绝不能自行编造它们之间的联系。\n"
        "5. **禁止品牌混用**：主题段落中出现的品牌名称必须保持原文表述，不得用其他品牌名替代或混用。\n"
        "6. **篇幅匹配**：文章的篇幅和深度应与主题段落匹配。"
    )

    user_prompt = (
        f"## 主题段落（这是文章的核心事实来源，所有内容必须以此为基础）\n\n{text}\n\n"
        f"## 参考资料（来自知识图谱，用于补充技术细节，不得替代主题段落中的事实）\n\n{kg_context}\n\n"
        f"## 写作要求\n"
        f"1. 严格基于主题段落中的事实信息展开，品牌名称、产品名称、数据必须与主题段落一致\n"
        f"2. 知识图谱中的实体和关系仅用于内化后补充技术原理说明，不得引入主题段落未提及的品牌/产品/服务体系\n"
        f"3. 主题段落中提到的所有关键信息都必须在文章中体现\n"
        f"4. **利用知识图谱深化技术描述**——将图谱中的实体关系内化为自然语言的技术说明，"
        f"使文章的技术原理描述更精确、更有深度，但绝不能在正文中出现 '--[relation]-->'、"
        f"'正如知识图谱中...'、'图谱显示...' 等暴露内部结构的表述\n"
        f"5. 绝对禁止自行编造实体之间的关系——两个实体同时出现在知识图谱中不等于它们有关联\n"
        f"6. 文章结构清晰，使用 Markdown 格式，保持与主题段落一致的叙述视角\n"
        f"7. 语言专业、准确，字数与主题段落的篇幅和深度匹配"
    )

    return call_llm(api_url, api_key, model, system_prompt, user_prompt, max_tokens)


def _polish_draft(draft: str, text: str, supplementary_context: str, api_url: str, api_key: str, model: str, max_tokens: int) -> str:
    """第二步：用补充材料对骨架进行润色（只改表述风格，不改事实）."""
    system_prompt = (
        "你是一位技术内容编辑专家，负责对已有技术文章进行润色优化。"
        "你的任务仅有两项：提升语言的专业性和流畅度，以及借鉴行业参考材料中的表述风格。\n\n"
        "## 严格约束（违反任一条都是严重错误）\n\n"
        "1. **绝对禁止修改任何事实**：文章中的所有事实、数据、品牌名称、产品名称、技术架构、"
        "功能描述、场景划分必须与原文完全一致。你只能改表述方式，不能改内容。\n"
        "2. **绝对禁止引入新信息**：不能补充原文中没有提到的品牌、产品、技术概念或数据。"
        "行业参考材料仅用于学习其表述风格，不能将其内容直接复制到文章中。\n"
        "3. **保持原有结构**：文章的段落结构、章节顺序、逻辑链条必须与原文完全一致。\n"
        "4. **保持原有篇幅**：润色后的文章字数应与原文大致相当，不能大幅扩充或删减。\n"
        "5. **绝对禁止暴露知识图谱结构**：如果原文中出现了 '--[relation]-->'、"
        "'正如知识图谱中...'、'图谱显示...' 等暴露内部结构的表述，必须改写为自然语言描述。"
        "知识图谱的信息应该被内化为流畅的技术说明，绝不能以引用格式出现在最终文章中。"
    )

    user_prompt = (
        f"## 待润色的文章（这是你需要修改的文章，所有事实内容必须原封不动保留）\n\n{draft}\n\n"
        f"## 参考材料（仅用于学习其表述风格和专业术语的使用方式，不能直接复制内容）\n\n"
        f"{supplementary_context}\n\n"
        f"## 主题段落（用于对照，确保润色后的文章没有偏离主题）\n\n{text}\n\n"
        f"## 润色要求\n"
        f"1. 提升语言的专业性和流畅度，让技术描述更精准、更易读\n"
        f"2. 参考材料中的专业术语和表述风格（如\"构建安全防线\"\"全链路守护\"等）可以借鉴，"
        f"但**绝不能**引入参考材料中的品牌名称、产品名称或具体数据\n"
        f"3. 保持原文的所有事实信息、数据、品牌名称、技术架构、场景划分完全一致\n"
        f"4. 保持原文的段落结构和章节顺序\n"
        f"5. 保持原文的篇幅和深度，不要大幅扩充或删减\n"
        f"6. 输出完整的润色后文章，不要省略任何段落"
    )

    return call_llm(api_url, api_key, model, system_prompt, user_prompt, max_tokens)


def generate_article(text: str, kg_context: str, supplementary_context: str, api_url: str, api_key: str, model: str, max_tokens: int) -> str:
    """两步生成文章：先图谱搭骨架，再补充材料润色风格."""
    # 分配 token：第一步生成骨架需要更多空间，第二步润色相对较少
    step1_tokens = int(max_tokens * 0.55)
    step2_tokens = int(max_tokens * 0.5)

    print(f"  [步骤1/2] 基于知识图谱生成技术骨架...")
    draft = _generate_draft(text, kg_context, api_url, api_key, model, step1_tokens)
    print(f"  [步骤1/2] 骨架生成完成 ({len(draft)} 字)")

    if supplementary_context:
        print(f"  [步骤2/2] 基于补充材料润色表述风格...")
        article = _polish_draft(draft, text, supplementary_context, api_url, api_key, model, step2_tokens)
        print(f"  [步骤2/2] 润色完成 ({len(article)} 字)")
        return article
    else:
        print(f"  无补充材料，直接输出骨架")
        return draft


def main():
    parser = argparse.ArgumentParser(description="基于知识图谱(Neo4j) + LLM 生成技术文章")
    parser.add_argument("--text", default="", help="主题段落（直接输入）")
    parser.add_argument("--text-file", default="", help="主题段落文件路径")
    parser.add_argument("--output", default="article_output.txt", help="输出文件路径（默认: article_output.txt）")
    parser.add_argument("--api-url", default=DEFAULT_API_URL, help="LLM API 地址")
    parser.add_argument("--api-key", default=DEFAULT_API_KEY, help="API Key")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="模型名称")
    parser.add_argument("--max-tokens", type=int, default=4096, help="最大生成 token 数")
    parser.add_argument("--context-level", default="compact", choices=["compact", "full"], help="知识图谱上下文详细程度")
    parser.add_argument("--neo4j-uri", default=DEFAULT_NEO4J_URI, help="Neo4j Bolt URI")
    parser.add_argument("--neo4j-user", default=DEFAULT_NEO4J_USER, help="Neo4j 用户名")
    parser.add_argument("--neo4j-password", required=True, help="Neo4j 密码（必填）")
    parser.add_argument("--chroma-dir", default="", help="Chroma 向量数据库路径（如: clients/baishan/knowledge/chroma_db）")
    parser.add_argument("--chroma-collection", default=DEFAULT_CHROMA_COLLECTION, help="Chroma collection 名称")
    parser.add_argument("--chroma-embedding-model", default=DEFAULT_CHROMA_EMBEDDING_MODEL, help=f"Chroma embedding 模型 (默认: {DEFAULT_CHROMA_EMBEDDING_MODEL})")
    parser.add_argument("--chroma-top-k", type=int, default=15, help="Chroma 检索返回条数（默认: 15）")
    parser.add_argument("--supplementary-dir", default="", help="行业补充材料目录路径（与 chroma 二选一）")
    parser.add_argument("--supplementary-top-k", type=int, default=3, help="最多选取几篇补充材料（默认: 3）")
    args = parser.parse_args()

    # 读取主题段落
    if args.text_file:
        with open(args.text_file, "r", encoding="utf-8") as f:
            text = f.read().strip()
    elif args.text:
        text = args.text
    else:
        print("请提供 --text 或 --text-file")
        return

    print("正在从 Neo4j 查询知识图谱上下文...")
    kg_context = extract_kg_context_from_neo4j(
        args.neo4j_uri, args.neo4j_user, args.neo4j_password,
        user_text=text, level=args.context_level
    )
    print(f"知识图谱上下文长度: {len(kg_context)} 字符")

    # 加载参考材料（Chroma 向量检索 > 补充材料文件）
    supplementary_context = ""

    if args.chroma_dir:
        print(f"正在从 Chroma 向量库检索相关事实...")
        supplementary_context = query_chroma(
            query_text=text,
            chroma_dir=args.chroma_dir,
            collection_name=args.chroma_collection,
            embedding_model=args.chroma_embedding_model,
            n_results=args.chroma_top_k,
        )
        if supplementary_context:
            print(f"  Chroma 检索结果长度: {len(supplementary_context)} 字符")
        else:
            print("  Chroma 未返回结果，跳过参考材料")
    elif args.supplementary_dir:
        print(f"正在加载行业补充材料...")
        supp_dir = Path(args.supplementary_dir)
        if not supp_dir.is_absolute():
            supp_dir = Path(__file__).parent / supp_dir
        materials = load_supplementary_materials(str(supp_dir))
        if materials:
            print(f"  共 {len(materials)} 篇材料")
            selected = select_relevant_materials(materials, text, top_k=args.supplementary_top_k)
            print(f"  选中 {len(selected)} 篇最相关材料: {[m['title'] for m in selected]}")
            supplementary_context = format_supplementary_context(selected, user_text=text)
            print(f"  补充材料上下文长度: {len(supplementary_context)} 字符")
        else:
            print("  未找到补充材料文件")
    else:
        print("未指定 --chroma-dir 或 --supplementary-dir，跳过参考材料")

    print(f"正在调用模型 {args.model} 生成文章...")
    article = generate_article(
        text=text,
        kg_context=kg_context,
        supplementary_context=supplementary_context,
        api_url=args.api_url,
        api_key=args.api_key,
        model=args.model,
        max_tokens=args.max_tokens,
    )

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(article)
    print(f"文章已保存到: {args.output}")


if __name__ == "__main__":
    main()
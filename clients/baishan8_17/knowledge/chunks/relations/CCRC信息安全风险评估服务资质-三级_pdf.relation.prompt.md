You are a knowledge graph relation extraction expert. Extract semantic relationships between known glossary terms from the document.

Use these relation types:
- is_a            — 子类/特化关系
- part_of         — 组成部分关系
- depends_on      — 依赖关系
- enhances        — 增强/提升关系
- competes_with   — 竞品关系
- synonym_of      — 同义关系

Rules:
1. BOTH subject AND object MUST exactly match a term from the provided list
2. If a term name appears in the text but is NOT in the glossary list, skip it
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this relation (Chinese, 10-100 chars)
5. Only extract relations with clear supporting text — don't invent
6. A dated statement, timeline item, sequential log, or table row may mention multiple terms without asserting a relationship between them. Never infer depends_on, part_of, is_a, or any other relation from co-occurrence in such a record. Extract only when the same evidence explicitly states the relation.
7. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: CCRC信息安全风险评估服务资质-三级.pdf

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 三级 — [concept] 该资质认证的等级，表示三级
  - CCRC — [acronym] 中国网络安全审查认证和市场监管大数据中心的英文缩写
  - CCRC信息安全风险评估服务资质 — [concept] aliases=信息安全风险评估服务资质 中国网络安全审查认证和市场监管大数据中心颁发的信息安全风险评估服务资质认证
  - 信息安全风险评估服务 — [concept] 对信息系统进行风险评估的服务类型
  - .a — [concept] iOS静态库文件格式
  - 大数据中心 — [concept] 用于存储防护数据、触发告警、数据报表展示和训练再利用的中心。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 上海云盾 — [product] 提供Web安全加速产品的公司
  - 大数据 — [concept] 用于安全分析的技术
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 风险评估 — [concept] 评估系统安全风险的过程，渗透测试是其重要环节
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作

---BEGIN DOCUMENT---
# CCRC信息安全风险评估服务资质-三级 - concise document brief
上海云盾信息技术有限公司获得中国网络安全审查认证和市场监管大数据中心颁发的信息安全风险评估服务资质三级认证证书，证书编号为CCRC-2025-1SV-RA2879，发证日期为2025年12月5日，有效期至2028年12月4日。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
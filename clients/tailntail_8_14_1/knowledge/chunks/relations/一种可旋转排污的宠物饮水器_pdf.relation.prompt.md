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

Document: 一种可旋转排污的宠物饮水器.pdf

Known glossary terms (extract relations ONLY between these):
  - 实用新型专利 — [concept] 中国专利法中的一种专利类型，保护产品的形状、构造或者其结合所提出的适于实用的新的技术方案。
  - 东莞市优普宠爱电子科技有限公司 — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业
  - 一种可旋转排污的宠物饮水器 — [product] aliases=可旋转排污的宠物饮水器 该专利的正式名称，指一种可旋转排污的宠物饮水器
  - 班尉翔 — [concept] 该专利的发明人
  - 东莞 — [concept] 公司总部所在地，制造业名城
  - 宠物饮水机 — [product] aliases=宠物饮水器 一种为宠物提供饮用水的设备，是本实用新型专利的名称。
  - 专利号 — [concept] 专利的唯一编号标识
  - 专利权人 — [concept] 拥有专利权的主体
  - 授权公告日 — [concept] 专利授权并公告的日期

---BEGIN DOCUMENT---
# 一种可旋转排污的宠物饮水器 - concise document brief
该文件为实用新型专利证书，专利名称为“一种可旋转排污的宠物饮水器”，专利号ZL 2022 2 0381298.5，申请日2022年02月24日，授权公告日2022年06月24日，专利权人为东莞市优普宠爱电子科技有限公司，发明人为班尉翔。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
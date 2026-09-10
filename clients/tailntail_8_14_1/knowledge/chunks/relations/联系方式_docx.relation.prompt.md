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

Document: 联系方式.docx

Known glossary terms (extract relations ONLY between these):
  - 宠物用品 — [concept] 公司核心业务领域，指宠物相关产品
  - 东莞 — [concept] 公司总部所在地，制造业名城
  - TAILNTAIL — [product] aliases=TAILNTAIL宠物用品旗舰店 该品牌在电商平台开设的官方旗舰店名称
  - 公司电话:0769-22283585 — [contact] aliases=公司电话 公开联系方式：公司电话=0769-22283585

---BEGIN DOCUMENT---
（文档开头）
公司电话：0769-22283585
公司地址：广东省东莞市万江街道坝新路177号2栋
电商渠道：陈女士 18028222607
线下渠道：宋先生 18128545238
店铺：
天猫旗舰店：TAILNTAIL宠物用品旗舰店
抖店：TAILNTAIL宠物用品旗舰店
自媒体：
小红书@TAILNTAIL
抖音 @TAILNTAIL
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
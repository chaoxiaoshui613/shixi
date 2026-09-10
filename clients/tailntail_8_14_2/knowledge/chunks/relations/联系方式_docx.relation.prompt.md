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
6. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 联系方式.docx

Known glossary terms (extract relations ONLY between these):
  - 宠物用品 — [concept] 公司核心业务领域，指宠物相关的产品
  - 东莞 — [concept] 公司总部所在地，制造业名城
  - 天猫 — [product] 中国电商平台，销往国家之一
  - TAILNTAIL宠物用品旗舰店 — [product] 该品牌在电商平台开设的官方旗舰店名称
  - TAILNTAIL — [product] 品牌名称，用于社交媒体账号标识
  - 公司地址 — [concept] 公司注册或办公地址标签
  - 电商渠道 — [concept] 负责电商业务的联系渠道标签
  - 线下渠道 — [concept] 负责线下业务的联系渠道标签
  - 店铺 — [concept] 电商平台店铺的统称标签
  - 自媒体 — [concept] 社交媒体账号的统称标签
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
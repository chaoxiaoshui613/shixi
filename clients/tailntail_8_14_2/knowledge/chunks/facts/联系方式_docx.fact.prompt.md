You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

Use these predicate types:
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like.
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. Use has_contact only for a real public contact endpoint: a phone, email, website, or similar reachable entry paired with a contact label such as phone, hotline, email, website, or customer service. Keep the label and exact value together as the object; contact endpoints may become entities. A generic 'label: value' pattern is not contact. Dates, people, certificate/patent/report numbers, model numbers, addresses in records, and arbitrary table fields must never use has_contact.
   Only a real explicit public contact endpoint may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
6. Only extract facts with clear supporting text — don't invent
7. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: 联系方式.docx

Known glossary terms (reference these as subjects):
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
  - 东莞市优普宠爱电子科技有限公司 (primary) — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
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

Extract fact cards. Return ONLY valid JSON per the schema.
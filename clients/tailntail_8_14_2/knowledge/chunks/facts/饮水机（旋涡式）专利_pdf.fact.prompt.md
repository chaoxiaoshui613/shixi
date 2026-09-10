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

Document: 饮水机（旋涡式）专利.pdf

Known glossary terms (reference these as subjects):
  - 东莞市优普宠爱电子科技有限公司 (primary) — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业
  - 杨友明 — [concept] aliases=YoumiYang,杨友明先生 公司创始人，技术型连续创业者
  - 专利号 — [concept] 专利的编号标识，用于唯一识别一项专利
  - 申请日 — [concept] 专利申请提交的日期
  - 授权公告日 — [concept] 专利被授权并公告的日期
  - 专利权人 — [concept] 拥有专利权利的个人或组织
  - 东莞 — [concept] 公司总部所在地，制造业名城
  - 宠物喂水器 — [product] aliases=宠物饮水器,宠物饮水机,饮水机 一种为宠物提供饮用水的设备，是本实用新型专利的名称。
  - 外观设计专利 — [concept] 专利类型，指对产品外观设计给予保护的专利
  - 饮水机旋涡式 — [product] aliases=饮水机漩涡式 一种外观设计专利的名称，指代旋涡式饮水机产品


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# 饮水机（旋涡式）专利 - concise document brief
该文件为一份外观设计专利证书，授予饮水机（漩涡式）外观设计专利权，专利号ZL 2022 3 0044140.4，申请日为2022年01月21日，授权公告日为2022年04月26日，专利权人为东莞市优普宠爱电子科技有限公司，设计人为杨友明。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
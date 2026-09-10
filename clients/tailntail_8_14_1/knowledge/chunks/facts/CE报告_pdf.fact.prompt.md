You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

Use these predicate types:
- has_attribute   — 具有静态属性、指标或描述
- has_event       — 发生带时间锚点的事件或状态变化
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
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like. The only exception is has_event: its object is a concise event name and the pipeline will materialize an event node after validating the evidence.
3. Choose the representation that matches the assertion, not the document title or domain:
   - has_event: a real action, state transition, achievement, release, approval, failure, or other occurrence with an explicit temporal anchor. The object is the short event name WITHOUT the date; the context must retain the exact date/period and event wording.
   - has_attribute: a static property, metric, literal value, description, contact detail, or other fact that should remain attached to the subject rather than becoming a node.
   - Other predicates: a supported semantic relation. Do not select part_of, depends_on, uses, or has_capability merely because entities occur in the same dated list or table row.
   - Record metadata alone (certificate number, patent number, application/issue/expiry date, model number, report field) is not an event. Keep it as has_attribute evidence unless the source explicitly states a real change or achievement.
4. confidence: high = explicitly stated, medium = clearly implied, low = inferred
5. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
6. Use has_contact only for a real public contact endpoint: a phone, email, website, or similar reachable entry paired with a contact label such as phone, hotline, email, website, or customer service. Keep the label and exact value together as the object; contact endpoints may become entities. A generic 'label: value' pattern is not contact. Dates, people, certificate/patent/report numbers, model numbers, addresses in records, and arbitrary table fields must never use has_contact.
   Only a real explicit public contact endpoint may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities. A dated achievement is still allowed as has_event; the metric belongs in that event's evidence.
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
7. Only extract facts with clear supporting text — don't invent
8. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "has_event|has_attribute|provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "event|attribute|capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: CE报告.pdf

Known glossary terms (reference these as subjects):
  - smartpetfeeder — [concept] 智能宠物喂食器，一种自动化宠物喂养设备。
  - P9-K-1 — [product] 智能宠物喂食器的型号之一
  - P9-K-2 — [product] 智能宠物喂食器的型号之一
  - P9-K-3 — [product] 智能宠物喂食器的型号之一
  - PT03K — [product] 智能宠物喂食器的型号之一
  - P9-W-1 — [product] 智能宠物喂食器的型号之一
  - P9-W-2 — [product] 智能宠物喂食器的型号之一
  - P9-W-3 — [product] 智能宠物喂食器的型号之一
  - PT03 — [product] 智能宠物喂食器的型号之一
  - P9-V-1 — [product] 智能宠物喂食器的型号之一
  - PT03V — [product] 智能宠物喂食器的型号之一
  - EN55014-1:2017 — [concept] 家用电器电磁兼容性发射标准
  - EN55014-2:2015 — [concept] 家用电器电磁兼容性抗扰度标准
  - ENIEC61000-3-2:2019 — [concept] 谐波电流发射限值标准
  - EN61000-3-3:2013+A1:2019 — [concept] 电压波动和闪烁限值标准
  - CE — [acronym] aliases=CEAttestationofCompliance,CE证书 欧盟强制性安全认证标志，一种国际认证类型
  - 东莞市优普宠爱电子科技有限公司 (primary) — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# CE报告 - concise document brief
This is an EMC test report for the smart pet feeder (models P9-K-1, P9-K-2, P9-K-3, PT03K, P9-W-1, P9-W-2, P9-W-3, PT03, P9-V-1, PT03V) by Dongguan Eursin Pet Electionic Technology Co.,Ltd., tested by Shenzhen HUT Testing Technology Co., Ltd. against EN 55014-1:2017, EN 55014-2:2015, EN IEC 61000-3-2:2019, and EN 61000-3-3:2013+A1:2019, with a positive result and issue date May 22, 2021.
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
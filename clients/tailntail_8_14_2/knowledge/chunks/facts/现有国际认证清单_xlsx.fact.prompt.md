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

Document: 现有国际认证清单.xlsx

Known glossary terms (reference these as subjects):
  - FCC — [acronym] aliases=FederalCommunicationsCommission 美国联邦通信委员会，负责制定和监管电磁兼容性等标准
  - RoHS — [concept] aliases=RoHS指令 限制有害物质指令，欧盟关于电子电气产品中特定有害物质限制的法规
  - CE — [acronym] aliases=CEAttestationofCompliance,CE证书 欧盟强制性安全认证标志，一种国际认证类型
  - UKCA — [acronym] 英国合格评定认证，一种国际认证类型
  - PSE — [acronym] aliases=PSEcertificate,PSE证书 日本电气用品安全认证，一种国际认证类型
  - Reach — [concept] 欧盟化学品注册、评估、许可和限制法规认证，一种国际认证类型
  - WEEE — [acronym] 欧盟废弃电子电气设备指令认证，一种国际认证类型
  - 东莞市优普宠爱电子科技有限公司 (primary) — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
表格：证书类型 
是否支持 
FCC 
已支持 
CE 
已支持 
UKCA 
已支持 
RoHS 
已支持 
PSE 
已支持 
Reach 
可支持 
WEEE 
可支持
表格1：
列包括：证书类型、是否支持。
证书类型为FCC；是否支持为已支持。
证书类型为CE；是否支持为已支持。
证书类型为UKCA；是否支持为已支持。
证书类型为RoHS；是否支持为已支持。
证书类型为PSE；是否支持为已支持。
证书类型为Reach；是否支持为可支持。
证书类型为WEEE；是否支持为可支持。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
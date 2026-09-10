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

Document: 公司简介.docx

Known glossary terms (reference these as subjects):
  - 东莞市优普宠爱电子科技有限公司 (primary) — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业
  - 宠物用品 — [concept] 公司核心业务领域，指宠物相关的产品
  - 高新技术企业 — [concept] 公司资质认定，指科技型高新技术企业
  - 东莞 — [concept] 公司总部所在地，制造业名城
  - ISO — [acronym] 国际标准化组织认证，公司通过该认证
  - TUV — [acronym] 德国技术监督协会认证，公司通过该认证
  - 电磁干扰测试暗室 — [concept] 公司配备的精密实验设备，用于电磁干扰测试
  - 恒温恒湿试验箱 — [concept] aliases=可程式恒温恒湿试验箱 公司配备的精密实验设备，用于恒温恒湿环境测试
  - 盐雾试验机 — [concept] aliases=精密盐雾试验机 公司配备的精密实验设备，用于盐雾腐蚀测试
  - 宠物智能用品 — [concept] 公司专注研发的产品类别，指智能化的宠物用品
  - 宠物喂水器 — [product] aliases=宠物饮水器,宠物饮水机,饮水机 一种为宠物提供饮用水的设备，是本实用新型专利的名称。
  - 宠物喂食器 — [product] aliases=喂食器 一种用于自动或半自动喂养宠物的设备外观设计
  - 知识产权贯标企业 — [concept] 公司资质，指通过知识产权管理体系认证的企业
  - 数字化智造基地 — [concept] 数字化智能制造基地，指代自建的现代化生产基地


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
东莞市优普宠爱电子科技有限公司成立于2018年，是一家以宠物用品设计研发为核心的科技型高新技术企业。
公司总部位于制造业名城东莞，公司占地10000多平方，拥有完整的研发团队和生产管理运营团队，核心成员来自国内优质上市公司及知名高校，专注于宠物用品领域的技术创新，是国内为数不多的专业研发团队之一。
东莞市优普宠爱电子科技有限公司成立于2018年，是一家以宠物用品设计研发为核心的科技型高新技术企业。公司总部位于制造业名城东莞，拥有占地超10,000平方米的数字化智造基地，月产能达12万台以上，并通过ISO及TUV双重国际认证。
核心研发团队来自国内优质上市公司及知名高校，平均从业年限12年以上，是国内为数不多的专注于宠物用品领域的专业团队之一。公司配备电磁干扰测试暗室、恒温恒湿试验箱、盐雾试验机等精密实验设备，为产品耐用性与可靠性提供科学数据支持。
我们专注于宠物智能用品的研发与设计，拥有宠物饮水机、喂食器等相关产品专利百余项，是知识产权贯标企业。以创新技术为核心，我们致力于为宠物家庭提供便捷、安全、健康的生活解决方案，让养宠更省心，让每一份爱与陪伴更加从容美好。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
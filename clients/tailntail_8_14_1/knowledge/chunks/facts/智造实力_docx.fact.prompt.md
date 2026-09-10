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

Document: 智造实力.docx

Known glossary terms (reference these as subjects):
  - 东莞 — [concept] 公司总部所在地，制造业名城
  - ISO — [acronym] 国际标准化组织认证，公司通过的国际认证之一
  - TUV — [acronym] 德国技术监督协会认证，公司通过的国际认证之一
  - 宠物饮水机 — [product] aliases=宠物饮水器 一种为宠物提供饮用水的设备，是本实用新型专利的名称。
  - 宠物喂食器 — [product] aliases=喂食器 一种用于自动或半自动喂养宠物的设备外观设计
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 储粮桶 — [product] 宠物储粮容器，合作品类之一
  - 数字化智造基地 — [concept] 数字化智能制造基地，指代自建的数字化工厂设施
  - 智能云仓系统 — [product] 智能化的云端仓储管理系统，用于动态调节库存
  - 数字化工厂 — [concept] 采用数字化技术进行生产管理的工厂
  - SMT生产线 — [concept] aliases=半自动SMT生产线 表面贴装技术生产线，用于电子元器件组装
  - WMS系统 — [concept] aliases=工业级WMS系统 仓库管理系统，用于管理仓库作业和库存
  - AI视觉质检系统 — [product] 基于人工智能的视觉质量检测系统
  - 品控体系 — [concept] 质量控制体系，涵盖从原料到成品的质检流程
  - ISO9001 — [acronym] 国际质量管理体系标准
  - 质检节点 — [concept] 质量检测环节或检查点
  - 供应链协同平台 — [product] aliases=开放供应链协同平台 用于供应链各方协作的信息化平台
  - 安全库存 — [concept] 为应对需求波动而设置的额外库存量
  - 现代化生产线 — [concept] 现代化生产线
  - 数字化管理 — [concept] 数字化管理方式
  - 科学品控 — [concept] 科学品质控制体系
  - 全链路体系 — [concept] 覆盖全流程的体系
  - 东莞市优普宠爱电子科技有限公司 (primary) — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
智造实力
扎根东莞10000㎡数字化智造基地，我们构建了涵盖现代化生产线、数字化管理及科学品控的全链路体系，并通过ISO/TUV权威双认证，实现月产量120,000台以上的高效产出。依托智能云仓系统，动态调节全球库存，实现全链路精准协同，确保高效率、高确定性的交付承诺。
智造基地
自建10000㎡数字化工厂，配备8条半自动SMT生产线、工业级WMS系统设备及AI视觉质检系统，支持宠物饮水机/喂食器/储粮桶等全品类柔性生产，月均产能达15万台
品控体系
通过ISO9001/TUV双认证，建立从原料入厂到成品出库的多道质检节点，产品不良率低于0.3‰。
库存管理
开放供应链协同平台，支持经销商实时查看生产排期与库存物料，按系统配备安全库存
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
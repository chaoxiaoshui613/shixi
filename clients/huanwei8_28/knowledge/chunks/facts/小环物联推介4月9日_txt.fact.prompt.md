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

Document: 小环物联推介4月9日.txt

Known glossary terms (reference these as subjects):
  - 合肥 — [concept] 安徽省省会城市，文档描述其城市发展背景
  - 人工智能 — [concept] aliases=AI 一种模拟人类智能的技术领域，文中指用于环卫监管的AI技术。
  - 物联网 — [concept] aliases=IoT 物联网技术的简称，指通过信息传感设备实现物物相连的网络
  - 合肥小环物联科技有限公司 (primary) — [product] aliases=小环物联 公司简称，指代合肥小环物联科技有限公司
  - 智慧生态 — [concept] 智慧化生态体系的概念
  - 长三角智慧城市 — [concept] 长三角地区的智慧城市建设概念
  - 华为 — [product] 战略合作伙伴，指华为公司
  - 中国移动 — [product] 战略合作伙伴，指中国移动公司
  - aiott平台 — [product] 自主研发的物联网平台名称
  - 数据采集 — [concept] 物联网数据采集环节
  - 智能分析 — [concept] 对数据进行智能分析的过程
  - 云端协同 — [concept] 云端协同工作的概念
  - 全链路闭环管理 — [concept] 从数据采集到分析协同的闭环管理概念
  - 数字化生态 — [concept] 数字化生态系统概念
  - ISO27001信息认证 — [acronym] aliases=ISO27001 信息安全管理体系认证标准
  - 国家级专利技术 — [concept] 国家级的专利技术概念
  - 多重加密防护体系 — [concept] 多重加密防护体系概念
  - 智慧交通 — [concept] 智慧交通领域概念
  - 环境监测 — [concept] 环境监测领域概念
  - 工业互联 — [concept] 工业互联网领域概念
  - 低碳城市 — [concept] 低碳城市建设概念
  - 资源智能循环 — [concept] 资源智能循环利用概念
  - 物联生态 — [concept] 物联网生态系统概念
  - 万物互联 — [concept] 万物互联的概念


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# 小环物联推介4月9日
合肥小环物联科技有限公司以物联科技赋能智慧生态，驱动产业革新。作为长三角智慧城市建设的核心服务商，我们聚焦物联网技术研发与场景应用，携手华为，中国移动等战略伙伴，为政府，企业提供全域智能解决方案。依托自主研发的aiott平台，从数据采集，智能分析到云端协同，全链路闭环管理，打造高效可塑的数字化生态，坚持技术安全双驱动，通过ISO 27001信息认证与国家级专利技术构建多重加密防护体系，确保数据零风险。服务覆盖智慧交通、环境监测、工业互联等领域，落地项目超300个，以创新实力领跑行业赛道，践行科技向善，我们助力低碳城市建设，推动资源智能循环，用技术点亮绿色未来未来，小黄物联将持续深耕物联生态。以智慧为纽带，携手全球伙伴，共汇万物互联新篇章。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
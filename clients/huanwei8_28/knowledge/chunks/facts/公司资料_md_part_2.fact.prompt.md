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

Document: 公司资料.md [part 2]

Known glossary terms (reference these as subjects):
  - 合肥 — [concept] 安徽省省会城市，文档描述其城市发展背景
  - 安徽环城科技有限公司 — [product] aliases=HuanchengTechnology,环城科技 公司全称，专注于城乡人居环境治理的大数据应用服务商
  - 人工智能 — [concept] aliases=AI 一种模拟人类智能的技术领域，文中指用于环卫监管的AI技术。
  - 数字孪生 — [concept] 用于城市更新场景的创新技术，可像指挥沙盘一样管理城市
  - 餐厨垃圾称重技术 — [product] 从源头到终点对餐厨垃圾进行数字化精准计量的技术
  - 自动考核中心 — [product] 自动处理环卫工单并生成考核报表的系统
  - 全域资产管控 — [product] 构筑智慧环卫超级算力底座的资产管控方案
  - 电子存证防伪 — [product] AI驱动的城市管理证据存证防伪技术
  - 智慧环卫产品 — [concept] 公司产品分类名称
  - 云平台 — [product] aliases=数字化平台,智慧化环卫平台,智慧平台,智慧环卫 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 热线:13355517987 — [contact] aliases=热线 公开联系方式：热线=13355517987
  - 邮箱:KK@cnhctek.com — [contact] aliases=邮箱 公开联系方式：邮箱=KK@cnhctek.com
  - 地址:合肥高新区创新产业园G4幢C座 — [contact] aliases=地址 公开联系方式：地址=合肥高新区创新产业园G4幢C座
  - 备案:皖ICP备19012968号 — [contact] aliases=备案 公开联系方式：备案=皖ICP备19012968号
  - 合肥小环物联科技有限公司 (primary) — [product] aliases=小环物联 公司简称，指代合肥小环物联科技有限公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
### 核心技术
核心技术总览（5 项）： - 数字孪生——城市更新场景创新技术 — 像看指挥沙盘一样管理城市，哪里垃圾堆积一目了然  前沿科技对于城市更新，既有社会效益，也有经济效益，例如：三维城市、数字 - 餐厨垃圾称重技术：从源头到终点的"数字化精准计量" — 餐厨垃圾称重技术：从源头到终点的"数字化精准计量" 安徽环城科技有限公司 智慧环卫产品 2026年 - 告别人工统计！【自动考核中心】让环卫管理提速10倍 — 自动处理海量环卫工单，比人工统计快10倍，且自动生成考核报表 告别人工统计！【自动考核中心】让环卫管理提速10倍
- 全域资产管控：构筑智慧环卫的"超级算力底座" — 全域资产管控：构筑智慧环卫的"超级算力底座" 安徽环城科技有限公司 智慧环卫产品 2026年 - 电子存证防伪：AI驱动的城市管理“铁打证据” — 电子存证防伪：AI驱动的城市管理"铁打证据" 安徽环城科技有限公司 智慧环卫产品 2026年
自动考核中心（1 项）： - 告别人工统计！【自动考核中心】让环卫管理提速10倍 — 自动处理海量环卫工单，比人工统计快10倍，且自动生成考核报表 告别人工统计！【自动考核中心】让环卫管理提速10倍
全域资产管控（1 项）： - 全域资产管控：构筑智慧环卫的"超级算力底座" — 全域资产管控：构筑智慧环卫的"超级算力底座" 安徽环城科技有限公司 智慧环卫产品 2026年
餐厨垃圾称重技术（1 项）： - 餐厨垃圾称重技术：从源头到终点的"数字化精准计量" — 餐厨垃圾称重技术：从源头到终点的"数字化精准计量" 安徽环城科技有限公司 智慧环卫产品 2026年
## 联系方式
- 热线：13355517987, 400-6060-729 - 邮箱：KK@cnhctek.com, jinbuzhang@cnhctek.com - 地址：合肥高新区创新产业园G4幢C座 - 备案：皖ICP备19012968号
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
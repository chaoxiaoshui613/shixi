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

Document: 简述&里程碑&故事.xlsx

Known glossary terms (reference these as subjects):
  - 高新技术企业 — [concept] 中国对高新技术企业的认定称号
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 储粮桶 — [product] 宠物储粮容器，合作品类之一
  - 用户体验 — [concept] 用户体验这一概念
  - 杨友明 — [concept] aliases=YoumiYang 创始人姓名，英文名Youmi Yang
  - 称重喂食碗 — [product] 首款产品，具备称重功能的宠物喂食碗
  - 1.0代饮水机 — [product] 第一代饮水机产品
  - 素洁饮水机 — [product] 一款饮水机产品名称
  - 东莞市优普宠爱电子科技有限公司 (primary) — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
表格：创始人背景简述 
创始人 杨友明（Youmi Yang），一位热爱生活、心怀匠心的技术型连续创业者。
深耕家电行业多年，曾历练于多家知名家电大厂，沉淀了扎实的小家电研发功底与行业视野。他天生细腻敏锐，善于从日常烟火里捕捉生活琐碎痛点，痴迷于用技术创新，为普通人解决生活里的小麻烦、小不便。深耕产品设计、钻研技术机理多年，他对用户真实需求、产品功能创新有着自己独到的理解与落地思路。始终坚守非创新、不出品的初心信条，不跟风、不将就，只为做出真正好用、贴心、有温度的产品。
在他的创业理念里，从来没有做不到的设计与构想，只有愿意沉下心、慢慢打磨的匠心，宁愿延迟交付，也绝不妥协创新与体验。 
团队里程碑事件 
2018.9.19 起点标记（公司成立/首款产品启动）
— 首款产品：称重喂食碗
2019.8.8 1.0代饮水机
2020.4.12 GMV破50万
2021.9.1 第2条产线投产
2022.1.12 海外大客户首单签约
2022.8.10 全球爆款储粮桶研发成功
2023.1 取得高新技术企业认定至今
2023.10.30 月产能破10万 
研发团队故事 
为了解决噪音、操作简化等需求，三个部件打手板次数多达40次 
素洁饮水机初期用户体验并非最佳，交期在即，为了将产品完善好，创始人杨友明先生和团队，一起到客户处解释情况，争取时间完善产品，最终产品成功上线后，也给我们的客户带来了一个不错的市场反响，并在投入市场后的第二个月进行了加单。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
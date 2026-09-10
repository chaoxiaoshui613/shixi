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

Document: 白山YUNDUN安全服务整体介绍.pdf [part 3]

Known glossary terms (reference these as subjects):
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 使命 — [concept] 企业使命
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 重保 — [concept] 重大活动安全保障服务
  - 智能备源 — [concept] 智能备用源服务
  - 央视网 — [product] 中国中央电视台官方网站
  - 技术重保团队 — [concept] 负责重大活动技术保障的团队
  - 销售总监 — [concept] 负责销售部门的高级管理职位
  - 销售经理 — [concept] 负责销售业务的管理职位
  - 售前工程师 — [concept] 负责售前技术支持工作的工程师
  - 项目工程师 — [concept] 负责项目管理或实施的技术人员
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 感谢信
我部网站提供了CDN加速、智能备源等服务。工作人员能够做到积极配合，及时响应，认真落实各项需求，协助我中心圆满完成了多项安全运行保障工作任务。你公司销售总监路建伟、销售经理陈慧，售前工程师蒙旭东、项目工程师王露露、兰晓琴、陈万
提出表扬，对上述同志和各级领导的鼎力支持表示诚挚感谢。望
## 感谢信
##
seal
法制网传媒(北京)有限公
1610501
任务已圆满完成。建党百年庆祝活动政治性强，保障任务重，安全责任大，贵公司作为央视网的技术服务商，积极派出精兵强将，精心组织筹备，为卖视网提供了强有力的支撑服务，最终按时保质完成了各项技术保障任务。尤其是由江桂林，胡晓行、李越、陈腾飞组成的技术重保团队能迅速适应工作，认真负责，恪尽职守，连续奋战在一线，不怕苦、不怕累，表现出强烈的查任心和使命感、为庆祝建党百年活动技术重保工作有序推进做出了积极努力和重要贡献。
建议贵公司对于参与重保的员工给予表彰奖励
此致敬札！
我部网站提供了CDN加速、智能备源等服务。工作人员能够做到积极配合，及时响应，认真落实各项需求，协助我中心圆满完成了多项安全运行保障工作任务。你公司销售总监路建伟、销售经理陈慧，售前工程师蒙旭东、项目工程师王露露、兰晓琴、陈万
提出表扬，对上述同志和各级领导的鼎力支持表示诚挚感谢。望
##
## 地产
香联招聘
神州租车
## 乘风破浪 安全启航
成就不可预知的需求，防护不可预知的风险
白山云科技有限公司
Copyright © 2015-2022 Baishan. All rights reserved.
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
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

Document: Web安全加速技术白皮书 v2.0 20200423.docx [part 1]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 漏洞入侵模块 — [concept] 用于检测和处置针对Web系统脆弱性的入侵行为的模块。
  - 自动机算法 — [concept] 一种算法，作为智能解码引擎的核心驱动，用于发现感兴趣项。
  - 语义分析引擎 — [concept] 用于语义分析的检测引擎，是三大核心检测引擎之一。
  - 规则引擎 — [concept] 用于规则检测的引擎，是三大核心检测引擎之一。
  - 机器学习引擎 — [concept] 用于机器学习检测的引擎，是三大核心检测引擎之一。
  - 风险决策模块 — [concept] 依据检测结果进行决策的模块。
  - 风险处置模块 — [concept] 依据检测结果进行处置的模块。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 上海云盾 — [product] 提供Web安全加速产品的公司
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - Shell — [concept] 操作系统的命令行解释器
  - 法律责任 — [concept] 法律概念，指违反法律应承担的责任
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - Web安全加速产品 — [contact] 上海云盾科技有限公司的产品名称，用于Web安全加速。
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
Web安全加速产品技术白皮书
上海云盾科技有限公司
2020年4月
表格：版本 完成时间 起草人 修订 v1.0 2020年4月21日 朱传江、刘美麟 朱传江、刘美麟 v2.0 2020年4月23日 高力、刘贺 朱传江、刘美麟
表格1：
列包括：版本、完成时间、起草人、修订。
版本为v1.0；完成时间为2020年4月21日；起草人为朱传江、刘美麟；修订为朱传江、刘美麟。
版本为v2.0；完成时间为2020年4月23日；起草人为高力、刘贺；修订为朱传江、刘美麟。
# **保密申明**
本文为上海云盾信息技术有限公司Web安全加速产品核心技术秘密和商业秘密，文中出现的任何文字叙述、文档格式、插图、照片、方法、过程等内容，除另有特别注明，仅供内部学习使用，禁止外部传播。
任何个人、机构在履行商业合作过程中，以任何方式获知了本文，均对本文负有保密义务，不得向任何第三方透露或泄露其中部分或全部内容。否则，我方有权追究泄密方法律责任，并且由此产生的一切后果由泄密方承担。
### **2.1.1 模块说明**
漏洞入侵模块由自动机算法驱动，基于语义分析引擎、规则引擎和机器学习引擎三大部分，面向针对Web系统脆弱性造成的入侵行为进行检测和处置。自动机算法驱动引擎可灵活调配三大核心检测引擎对威胁进行检测，三大核心检测引擎极大程度地提升了漏洞检测的准确率和召回率，具有很强的抗干扰性；同时，风险决策模块和风险处置模块可以依据检测结果进行决策和处置，使整个威胁防御过程更灵活，更贴合用户需求。
同时，针对Webshell，该模块提供了专门的完全基于机器学习的检测引擎，以确保精确识别真正的Webshell。这种检测方式无需考虑Webshell源文件进行如何的变形及加密，亦无需考虑请求通信中是否含有特征，只要黑客攻击者尝试访问Webshell时，均可被识别。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
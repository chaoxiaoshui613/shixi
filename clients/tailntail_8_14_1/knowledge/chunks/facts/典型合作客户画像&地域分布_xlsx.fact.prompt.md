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

Document: 典型合作客户画像&地域分布.xlsx

Known glossary terms (reference these as subjects):
  - 宠物喂食器 — [product] aliases=喂食器 一种用于自动或半自动喂养宠物的设备外观设计
  - 亚马逊 — [concept] 电商平台，客户销售渠道之一
  - 线下连锁宠物店 — [concept] 线下销售渠道类型
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 除味器 — [product] 宠物除味设备，合作品类之一
  - 储粮桶 — [product] 宠物储粮容器，合作品类之一
  - 客户类型 — [concept] 表格字段，指客户销货方式
  - 销往国家 — [concept] 表格字段，指客户销售的国家或地区
  - 美国 — [concept] 国家名称，销往国家之一
  - 欧洲 — [concept] 地区名称，销往地区之一
  - 日本 — [concept] 国家名称，销往国家之一
  - 东莞市优普宠爱电子科技有限公司 (primary) — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
表格：客户类型 
销往国家 
合作品类 
年订单量级/月订单量级（年/月） 
合作年限（年） 
亚马逊（TJYY) 
澳大利亚 
饮水机 
8000/666 
5+ 
亚马逊（JLT) 
美国/欧洲/日本 
饮水机 
70000/6000 
3+ 
国内（MA) 
天猫/京东 
储粮桶 
60000/5000 
5+ 
饮水机 
6000/500 
国内 
京东 
饮水机 
1000/0 
0.2 
乐天 
日本 
饮水机 
6000/500 
4+ 
独立站 
美国/墨西哥 
饮水机 
60000/5000 
2+ 
亚马逊（PDL&NY) 
美国/欧洲 
饮水机 
35000/3000 
4+ 
线上/线下 
荷兰/波兰 
饮水机 
13000/1000 
2+ 
线上/亚马逊 
阿根廷/美国 
饮水机 
8000/666 
4+ 
线上/线下 
韩国 
饮水机 
1000/0 
0.2
表格：填写要求：
客户类型：主要写客户销货的方式（亚马逊、线下连锁宠物店等等）
销往国家：按客户实际情况填写（美国、德国、英国、韩国、加拿大等等）
合作品类：按实际情况填写即可（饮水机/喂食器/除味器/储粮桶）
年订单量/月订单量：按客户的实际合作实际情况填写，注意单位
合作年限：按合作年限的实际情况填写，注意单位，不足1年，换算小数表示 
目前出货前三大国家美国、欧洲、日本
表格1：
列包括：客户类型、销往国家、合作品类、年订单量级/月订单量级（年/月）、合作年限（年）。
客户类型为亚马逊（TJYY)；销往国家为澳大利亚；合作品类为饮水机；年订单量级/月订单量级（年/月）为8000/666；合作年限（年）为5+。
客户类型为亚马逊（JLT)；销往国家为美国/欧洲/日本；合作品类为饮水机；年订单量级/月订单量级（年/月）为70000/6000；合作年限（年）为3+。
客户类型为国内（MA)；销往国家为天猫/京东；合作品类为储粮桶；年订单量级/月订单量级（年/月）为60000/5000；合作年限（年）为5+。
客户类型为饮水机；销往国家为6000/500。
客户类型为国内；销往国家为京东；合作品类为饮水机；年订单量级/月订单量级（年/月）为1000/0；合作年限（年）为0.2。
客户类型为乐天；销往国家为日本；合作品类为饮水机；年订单量级/月订单量级（年/月）为6000/500；合作年限（年）为4+。
客户类型为独立站；销往国家为美国/墨西哥；合作品类为饮水机；年订单量级/月订单量级（年/月）为60000/5000；合作年限（年）为2+。
客户类型为亚马逊（PDL&NY)；销往国家为美国/欧洲；合作品类为饮水机；年订单量级/月订单量级（年/月）为35000/3000；合作年限（年）为4+。
客户类型为线上/线下；销往国家为荷兰/波兰；合作品类为饮水机；年订单量级/月订单量级（年/月）为13000/1000；合作年限（年）为2+。
客户类型为线上/亚马逊；销往国家为阿根廷/美国；合作品类为饮水机；年订单量级/月订单量级（年/月）为8000/666；合作年限（年）为4+。
客户类型为线上/线下；销往国家为韩国；合作品类为饮水机；年订单量级/月订单量级（年/月）为1000/0；合作年限（年）为0.2。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
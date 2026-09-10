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

Document: 客户成功故事素材.xlsx

Known glossary terms (reference these as subjects):
  - 净污分离 — [concept] 将净水和污水进行物理隔离的设计概念
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 包销 — [concept] 一种销售模式，指厂商将产品全部或部分交由特定渠道销售
  - 分销 — [concept] 将产品通过多个渠道进行销售的方式
  - 水泵 — [concept] 用于输送液体的机械设备
  - 滤芯 — [concept] 饮水机等设备中用于过滤的耗材部件
  - 水路结构 — [concept] 饮水机等设备中水流通道的设计结构
  - 真空负压 — [concept] 容器内部气压低于外部大气压的状态
  - 一键泄压开盖设计 — [concept] 通过按钮一键释放压力并打开盖子的设计
  - 抽真空 — [concept] 将容器内空气抽出形成真空状态的过程
  - 物理隔离 — [concept] 通过物理结构将不同物质分隔开
  - 循环式饮水机 — [product] 一种可循环使用水流的饮水机类型
  - 东莞市优普宠爱电子科技有限公司 (primary) — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
表格：序号 
客户痛点 
解决方案 
量化成果 
客户1 
1、渠道管控混乱，多个分销，价格不可控
2、水泵不良率高和水泵寿命虚标
1、支持包销，一个品最多提供给三家进行分销
2、结合痛点和经验，与泵厂联合开发水泵 
1、价格可控，0市场恶意竞争行为
2、水泵良率95%，寿命100000h以上 
客户2 
1、循环式饮水机，固定耗材滤芯，滤芯寿命和可靠性不可控
2、净污分离外观臃肿，净污分离不切合实际 
1、取消滤芯耗材，使用物理结构达到过滤作用
2、重新设计水路结构，实现净污物理隔离，同时优化外观 
1、0滤芯设计
2、净水和污水完全分离
3、外观受到市场认可（国内平台总榜第1，单品前5） 
客户3 
1、真空负压导致开盖困难，需用力撬开
2、操作不便捷，从放到开始抽真空，需要3个动作 
1、一键泄压开盖设计，按按钮自动破真空
2、合盖即自动触发抽真空，零额外操作 
1、一键开盖
2、合盖自动抽真空
表格1：
列包括：序号、客户痛点、解决方案、量化成果。
序号为客户1；客户痛点为1、渠道管控混乱，多个分销，价格不可控
2、水泵不良率高和水泵寿命虚标；解决方案为1、支持包销，一个品最多提供给三家进行分销
2、结合痛点和经验，与泵厂联合开发水泵；量化成果为1、价格可控，0市场恶意竞争行为
2、水泵良率95%，寿命100000h以上。
序号为客户2；客户痛点为1、循环式饮水机，固定耗材滤芯，滤芯寿命和可靠性不可控
2、净污分离外观臃肿，净污分离不切合实际；解决方案为1、取消滤芯耗材，使用物理结构达到过滤作用
2、重新设计水路结构，实现净污物理隔离，同时优化外观；量化成果为1、0滤芯设计
2、净水和污水完全分离
3、外观受到市场认可（国内平台总榜第1，单品前5）。
序号为客户3；客户痛点为1、真空负压导致开盖困难，需用力撬开
2、操作不便捷，从放到开始抽真空，需要3个动作；解决方案为1、一键泄压开盖设计，按按钮自动破真空
2、合盖即自动触发抽真空，零额外操作；量化成果为1、一键开盖
2、合盖自动抽真空。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
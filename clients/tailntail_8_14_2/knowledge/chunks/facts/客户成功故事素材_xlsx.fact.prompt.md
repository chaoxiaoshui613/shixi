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

Document: 客户成功故事素材.xlsx

Known glossary terms (reference these as subjects):
  - 净污分离 — [concept] 将净水和污水进行物理隔离的设计概念
  - 宠物喂水器 — [product] aliases=宠物饮水器,宠物饮水机,饮水机 一种为宠物提供饮用水的设备，是本实用新型专利的名称。
  - 包销 — [concept] 一种销售模式，指厂商将产品全部或部分交由特定渠道销售
  - 分销 — [concept] 将产品通过多个渠道进行销售的方式
  - 水泵 — [product] 用于输送液体或提升液体压力的设备
  - 滤芯 — [product] 用于过滤杂质的可更换部件
  - 水路结构 — [concept] 饮水机内部水流通道的设计结构
  - 真空负压 — [concept] 容器内部气压低于外部大气压的状态
  - 一键泄压 — [concept] 通过单一操作释放内部压力的功能
  - 抽真空 — [concept] 将容器内部空气抽出形成真空的过程
  - 循环式饮水机 — [product] 一种采用循环过滤方式的饮水设备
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
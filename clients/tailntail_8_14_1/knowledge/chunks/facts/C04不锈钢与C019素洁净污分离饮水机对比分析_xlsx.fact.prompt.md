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

Document: C04不锈钢与C019素洁净污分离饮水机对比分析.xlsx

Known glossary terms (reference these as subjects):
  - C04不锈钢饮水机 — [product] 一款不锈钢材质的饮水机产品型号
  - C019素洁净污分离饮水机 — [product] 一款具备净污分离功能的饮水机产品型号
  - 无刷直流电机 — [concept] 一种采用无刷直流技术的电机
  - 减震结构 — [concept] 用于减少震动的结构设计
  - 外卷边工艺 — [concept] 不锈钢桶桶身的一种卷边工艺
  - 内卷边工艺 — [concept] 不锈钢桶桶身的一种卷边工艺，行业首创
  - 活性炭+PP棉复合滤芯 — [product] 由活性炭和PP棉组合而成的复合滤芯
  - 余氯去除率 — [concept] 衡量去除余氯效果的指标
  - 滤材配比 — [concept] 滤材的配比方案
  - 流道设计 — [concept] 水流通道的设计
  - 净污分离 — [concept] 将净水和污水进行物理隔离的设计概念
  - 单水箱循环 — [concept] 采用单一水箱进行循环的设计
  - 污水箱 — [concept] 用于存放污水的箱体
  - 净水箱 — [concept] 用于存放净水的箱体
  - 物理结构过滤 — [concept] 通过物理结构实现过滤的方式
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 水泵 — [concept] 用于输送液体的机械设备
  - 滤芯 — [concept] 饮水机等设备中用于过滤的耗材部件
  - 东莞市优普宠爱电子科技有限公司 (primary) — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
表格：C04不锈钢饮水机 
对比维度 
行业常见方案 
我司方案 
差异说明 
水泵噪音 
30-35dB（主流区间28.5-33.2dB） 
≤25dB 
与泵厂联合开发，无刷直流电机+减震结构，低于行业主流10dB 
水泵寿命 
标称2000-5000h，实测多3-6个月故障（约2000h） 
≥100000h，良率95% 
行业标称虚标严重，我司联合泵厂定制开发，实测寿命翻倍 
工艺创新 
不锈钢桶桶身使用外卷边工艺 
不锈钢桶桶身使用内卷边工艺 
为了外观更美观，行业首创内卷边工艺 
滤芯过滤效果 
活性炭+PP棉复合滤芯，余氯去除率初始约80%，2周后衰减至50%以下 
余氯去除率≥90%，3-4周衰减≤10% 
优化滤材配比与流道设计，延长有效过滤周期 
C019素洁净污分离饮水机 
对比维度 
行业常见方案 
我司方案 
差异说明 
净污分离 
单水箱循环，宠物饮用后回流水与净水混合，毛发/残渣反复循环 
污水箱与净水箱物理分离，互不串流 
行业通病是回流水污染净水，我司彻底隔离 
水泵噪音 
30-35dB 
≤26dB 
联合开发水泵 
滤芯依赖 
依赖滤芯耗材，2-4周更换，月均成本50-100元 
0滤芯设计，物理结构过滤 
消除滤芯寿命不可控痛点
表格1：
列包括：C04不锈钢饮水机。
C04不锈钢饮水机为对比维度；第2列为行业常见方案；第3列为我司方案；第4列为差异说明。
C04不锈钢饮水机为水泵噪音；第2列为30-35dB（主流区间28.5-33.2dB）；第3列为≤25dB；第4列为与泵厂联合开发，无刷直流电机+减震结构，低于行业主流10dB。
C04不锈钢饮水机为水泵寿命；第2列为标称2000-5000h，实测多3-6个月故障（约2000h）；第3列为≥100000h，良率95%；第4列为行业标称虚标严重，我司联合泵厂定制开发，实测寿命翻倍。
C04不锈钢饮水机为工艺创新；第2列为不锈钢桶桶身使用外卷边工艺；第3列为不锈钢桶桶身使用内卷边工艺；第4列为为了外观更美观，行业首创内卷边工艺。
C04不锈钢饮水机为滤芯过滤效果；第2列为活性炭+PP棉复合滤芯，余氯去除率初始约80%，2周后衰减至50%以下；第3列为余氯去除率≥90%，3-4周衰减≤10%；第4列为优化滤材配比与流道设计，延长有效过滤周期。
C04不锈钢饮水机为C019素洁净污分离饮水机。
C04不锈钢饮水机为对比维度；第2列为行业常见方案；第3列为我司方案；第4列为差异说明。
C04不锈钢饮水机为净污分离；第2列为单水箱循环，宠物饮用后回流水与净水混合，毛发/残渣反复循环；第3列为污水箱与净水箱物理分离，互不串流；第4列为行业通病是回流水污染净水，我司彻底隔离。
C04不锈钢饮水机为水泵噪音；第2列为30-35dB；第3列为≤26dB；第4列为联合开发水泵。
C04不锈钢饮水机为滤芯依赖；第2列为依赖滤芯耗材，2-4周更换，月均成本50-100元；第3列为0滤芯设计，物理结构过滤；第4列为消除滤芯寿命不可控痛点。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
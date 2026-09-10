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

Document: 部分专利与产品对应表（可对外展示）.xlsx

Known glossary terms (reference these as subjects):
  - 一种可伸缩调节的夹取器 — [product] aliases=可伸缩调节的夹取器 专利名称，指一种可伸缩调节的夹取器
  - 实用新型专利 — [concept] 中国专利法中的一种专利类型，保护产品的形状、构造或者其结合所提出的适于实用的新的技术方案。
  - 一种可旋转排污的宠物饮水器 — [product] aliases=可旋转排污的宠物饮水器 该专利的正式名称，指一种可旋转排污的宠物饮水器
  - 宠物投食器用倾倒警报装置 — [product] 一种用于宠物投食器的倾倒警报装置，属于实用新型专利
  - 宠物烘干箱 — [product] 用于烘干宠物毛发的设备
  - 一种宠物脚踏智能饮水机 — [product] aliases=宠物脚踏智能饮水机 该专利的名称，指一种通过宠物脚踏方式供水的智能饮水设备
  - 感应式宠物饮水机 — [product] 一种通过感应方式为宠物提供饮水的设备
  - 一种打翻后不溢水的宠物喂水装置 — [product] aliases=打翻后不溢水的宠物喂水装置 该专利的名称，指一种在打翻后不会溢水的宠物喂水装置
  - 拾取器的夹头装置 — [product] 一种用于拾取器的夹头装置，属于实用新型专利
  - 一种新型宠物喂食器 — [product] aliases=宠物喂食器B,新型宠物喂食器 该专利的正式名称，指代一种宠物喂食器产品
  - 逗猫棒 — [product] aliases=一种逗猫棒 该专利的实用新型名称，指一种逗猫棒产品
  - 宠物饮水机 — [product] aliases=宠物饮水器 一种为宠物提供饮用水的设备，是本实用新型专利的名称。
  - 宠物喂食器 — [product] aliases=喂食器 一种用于自动或半自动喂养宠物的设备外观设计
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 储粮桶 — [product] 宠物储粮容器，合作品类之一
  - 宠物喂养用水粮碗 — [product] 一种用于宠物喂养的、同时容纳水和粮食的碗具外观设计
  - 外观设计专利 — [concept] 专利类型，指对产品外观设计授予的专利权
  - 宠物喂水器 — [product] 一种用于宠物饮水的设备，本专利保护其外观设计
  - 水泵 — [concept] 用于输送液体的机械设备
  - 抽真空 — [concept] 将容器内空气抽出形成真空状态的过程
  - 滤盒 — [product] 一种过滤装置的外观设计产品名称
  - 用于拾取器的伸缩管 — [product] 一种用于拾取器的伸缩管专利名称
  - 电源盒 — [product] 一种用于供电的盒状设备
  - 除臭盒可充电 — [product] 一种可充电的除臭盒产品，作为外观设计专利的客体
  - 饮水机旋涡式 — [product] aliases=饮水机漩涡式 一种外观设计专利的产品名称，指旋涡式饮水机
  - 软胶气密性密封贴合机构 — [product] 软胶气密性密封贴合机构
  - 伸缩式拾便器 — [product] 可伸缩的拾便器
  - 伸缩杆的按压式手柄 — [product] 伸缩杆的按压式手柄
  - 集成式宠物饮水机 — [product] 集成式宠物饮水机
  - 宠物饮水机的水位视窗结构 — [product] 宠物饮水机的水位视窗结构
  - 易于开启的真空储粮桶 — [product] 易于开启的真空储粮桶
  - 智能抽真空储粮器 — [product] aliases=智能真空储粮桶 智能抽真空储粮器
  - 宠物饮水机4L — [product] 宠物饮水机（4L）
  - 线控宠物饮水机 — [product] 线控宠物饮水机
  - 储粮桶的密封结构 — [product] 储粮桶的密封结构
  - 监控水温的宠物饮水机 — [product] 监控水温的宠物饮水机
  - 宠物饮水机6L — [product] 宠物饮水机（6L）
  - 电源盒1.5S — [product] 电源盒（1.5S）
  - 宠物饮水机1.5S — [product] 宠物饮水机（1.5S）
  - 专利号 — [concept] 专利的唯一编号标识
  - 东莞市优普宠爱电子科技有限公司 (primary) — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
表格：专利号 
专利类型 
专利名称 
对应产品功能 
6586438 
外观设计专利证书 
宠物喂食器（B） 
6512887 
外观设计专利证书 
宠物喂食器 
6513321 
外观设计专利证书 
宠物喂水器 
6372385 
外观设计专利证书 
宠物喂养用水粮碗 
16791311 
实用新型专利证书 
宠物饮水机 
7224066 
外观设计专利证书 
宠物饮水器 
6856476 
外观设计专利证书 
除臭盒（可充电） 
7312064 
外观设计专利证书 
电源盒 
7292115 
外观设计专利证书 
滤盒 
14163070 
实用新型专利证书 
一种宠物烘干箱 
13845064 
实用新型专利证书 
一种宠物脚踏智能饮水机 
14031734 
实用新型专利证书 
一种宠物投食器用倾倒警报装置 
13242540 
实用新型专利证书 
一种打翻后不溢水的宠物喂水装置 
13841916 
实用新型专利证书 
一种逗猫棒 
13858138 
实用新型专利证书 
一种感应式宠物饮水机 
16109304 
实用新型专利证书 
一种可伸缩调节的夹取器 
16796353 
实用新型专利证书 
一种可旋转排污的宠物饮水器 
17002145 
实用新型专利证书 
一种拾取器的夹头装置 
16557784 
实用新型专利证书 
一种新型宠物喂食器 
7319848 
外观设计专利证书 
饮水机（漩涡式） 
17004791 
实用新型专利证书 
用于拾取器的伸缩管 
18898950 
实用新型专利证书 
一种软胶气密性密封贴合机构 
17129656 
实用新型专利证书 
一种伸缩式拾便器 
17507722 
实用新型专利证书 
伸缩杆的按压式手柄 
18021753 
实用新型专利证书 
集成式宠物饮水机 
18067021 
实用新型专利证书 
宠物饮水机的水位视窗结构 
18291617 
实用新型专利证书 
易于开启的真空储粮桶 
7620520 
外观设计专利证书 
智能抽真空储粮器 
7678619 
外观设计专利证书 
智能真空储粮桶 
7747753 
外观设计专利证书 
智能宠物饮水机（2） 
7777274 
外观设计专利证书 
宠物饮水机（4L） 
20662656 
实用新型专利证书 
线控宠物饮水机 
20714728 
实用新型专利证书 
储粮桶的密封结构 
21839224 
实用新型专利证书 
监控水温的宠物饮水机 
8590472 
外观设计专利证书 
宠物饮水机（6L） 
8675126 
外观设计专利证书 
电源盒（1.5S） 
8757000 
外观设计专利证书 
宠物饮水机（1.5S） 
22774835 
实用新型专利证书 
宠物饮水机 
22534431 
实用新型专利证书 
宠物饮水机 
23173622 
实用新型专利证书 
双层桶体的排气结构及其真空储粮桶 
23329210 
实用新型专利证书 
储粮桶的密封结构及其真空储粮桶 
23069271 
实用新型专利证书 
储粮桶的桶盖开启结构及其真空储粮桶 
9065107 
外观设计专利证书 
宠物饮水器（带口腔清洁功能） 
9218834 
外观设计专利证书 
宠物饮水机（C011A） 
23768990 
实用新型专利证书 
真空储粮桶 
9588514 
外观设计专利证书 
宠物饮水机（素洁） 
9873709 
外观设计专利证书 
宠物饮水机控制模组（C015） 
9282253 
外观设计专利证书 
宠物饮水机（016） 
23946890 
实用新型专利证书 
用于宠物饮水机的水泵 
9585466 
外观设计专利证书 
喂食器（冰封）
表格1：
列包括：专利号、专利类型、专利名称、对应产品功能。
专利号为6586438；专利类型为外观设计专利证书；专利名称为宠物喂食器（B）。
专利号为6512887；专利类型为外观设计专利证书；专利名称为宠物喂食器。
专利号为6513321；专利类型为外观设计专利证书；专利名称为宠物喂水器。
专利号为6372385；专利类型为外观设计专利证书；专利名称为宠物喂养用水粮碗。
专利号为16791311；专利类型为实用新型专利证书；专利名称为宠物饮水机。
专利号为7224066；专利类型为外观设计专利证书；专利名称为宠物饮水器。
专利号为6856476；专利类型为外观设计专利证书；专利名称为除臭盒（可充电）。
专利号为7312064；专利类型为外观设计专利证书；专利名称为电源盒。
专利号为7292115；专利类型为外观设计专利证书；专利名称为滤盒。
专利号为14163070；专利类型为实用新型专利证书；专利名称为一种宠物烘干箱。
专利号为13845064；专利类型为实用新型专利证书；专利名称为一种宠物脚踏智能饮水机。
专利号为14031734；专利类型为实用新型专利证书；专利名称为一种宠物投食器用倾倒警报装置。
专利号为13242540；专利类型为实用新型专利证书；专利名称为一种打翻后不溢水的宠物喂水装置。
专利号为13841916；专利类型为实用新型专利证书；专利名称为一种逗猫棒。
专利号为13858138；专利类型为实用新型专利证书；专利名称为一种感应式宠物饮水机。
专利号为16109304；专利类型为实用新型专利证书；专利名称为一种可伸缩调节的夹取器。
专利号为16796353；专利类型为实用新型专利证书；专利名称为一种可旋转排污的宠物饮水器。
专利号为17002145；专利类型为实用新型专利证书；专利名称为一种拾取器的夹头装置。
专利号为16557784；专利类型为实用新型专利证书；专利名称为一种新型宠物喂食器。
专利号为7319848；专利类型为外观设计专利证书；专利名称为饮水机（漩涡式）。
专利号为17004791；专利类型为实用新型专利证书；专利名称为用于拾取器的伸缩管。
专利号为18898950；专利类型为实用新型专利证书；专利名称为一种软胶气密性密封贴合机构。
专利号为17129656；专利类型为实用新型专利证书；专利名称为一种伸缩式拾便器。
专利号为17507722；专利类型为实用新型专利证书；专利名称为伸缩杆的按压式手柄。
专利号为18021753；专利类型为实用新型专利证书；专利名称为集成式宠物饮水机。
专利号为18067021；专利类型为实用新型专利证书；专利名称为宠物饮水机的水位视窗结构。
专利号为18291617；专利类型为实用新型专利证书；专利名称为易于开启的真空储粮桶。
专利号为7620520；专利类型为外观设计专利证书；专利名称为智能抽真空储粮器。
专利号为7678619；专利类型为外观设计专利证书；专利名称为智能真空储粮桶。
专利号为7747753；专利类型为外观设计专利证书；专利名称为智能宠物饮水机（2）。
专利号为7777274；专利类型为外观设计专利证书；专利名称为宠物饮水机（4L）。
专利号为20662656；专利类型为实用新型专利证书；专利名称为线控宠物饮水机。
专利号为20714728；专利类型为实用新型专利证书；专利名称为储粮桶的密封结构。
专利号为21839224；专利类型为实用新型专利证书；专利名称为监控水温的宠物饮水机。
专利号为8590472；专利类型为外观设计专利证书；专利名称为宠物饮水机（6L）。
专利号为8675126；专利类型为外观设计专利证书；专利名称为电源盒（1.5S）。
专利号为8757000；专利类型为外观设计专利证书；专利名称为宠物饮水机（1.5S）。
专利号为22774835；专利类型为实用新型专利证书；专利名称为宠物饮水机。
专利号为22534431；专利类型为实用新型专利证书；专利名称为宠物饮水机。
专利号为23173622；专利类型为实用新型专利证书；专利名称为双层桶体的排气结构及其真空储粮桶。
专利号为23329210；专利类型为实用新型专利证书；专利名称为储粮桶的密封结构及其真空储粮桶。
专利号为23069271；专利类型为实用新型专利证书；专利名称为储粮桶的桶盖开启结构及其真空储粮桶。
专利号为9065107；专利类型为外观设计专利证书；专利名称为宠物饮水器（带口腔清洁功能）。
专利号为9218834；专利类型为外观设计专利证书；专利名称为宠物饮水机（C011A）。
专利号为23768990；专利类型为实用新型专利证书；专利名称为真空储粮桶。
专利号为9588514；专利类型为外观设计专利证书；专利名称为宠物饮水机（素洁）。
专利号为9873709；专利类型为外观设计专利证书；专利名称为宠物饮水机控制模组（C015）。
专利号为9282253；专利类型为外观设计专利证书；专利名称为宠物饮水机（016）。
专利号为23946890；专利类型为实用新型专利证书；专利名称为用于宠物饮水机的水泵。
专利号为9585466；专利类型为外观设计专利证书；专利名称为喂食器（冰封）。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
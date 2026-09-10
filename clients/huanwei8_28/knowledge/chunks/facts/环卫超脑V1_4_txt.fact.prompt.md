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

Document: 环卫超脑V1.4.txt

Known glossary terms (reference these as subjects):
  - 人工智能 — [concept] aliases=AI 一种模拟人类智能的技术领域，文中指用于环卫监管的AI技术。
  - 物联网 — [concept] aliases=IoT 物联网技术的简称，指通过信息传感设备实现物物相连的网络
  - 行为AI — [concept] 技术领域，指分析人类行为的人工智能技术
  - 垃圾转运 — [concept] aliases=垃圾运输 将垃圾从产生地运往处理地的过程。
  - 环卫超脑智慧平台 — [product] aliases=环卫超脑,环卫超脑V1.4,超脑平台 利用智能手表采集心率和体表温度，实现高温预警和科学排班的智慧平台。
  - 云平台 — [product] aliases=数字化平台,智慧化环卫平台,智慧平台,智慧环卫 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 传感器 — [concept] 用于检测物理量的设备，文中指垃圾桶上的传感器。
  - 作业质量 — [concept] 作业的质量指标
  - 轨迹 — [concept] 车辆行驶的路径记录。
  - 环卫工人 — [concept] aliases=城市的美容师 从事城市清洁工作的工人，是高温作业的主要暴露群体。
  - 中科院 — [acronym] aliases=中国科学院 中国科学院，参与环卫超脑研发的机构之一。
  - 中科大 — [acronym] aliases=中国科学技术大学 中国科学技术大学，参与环卫超脑研发的机构之一。
  - 安大 — [acronym] aliases=安徽大学 安徽大学，参与环卫超脑研发的机构之一。
  - 上海交大 — [acronym] aliases=上海交通大学 上海交通大学，参与环卫超脑研发的机构之一。
  - 算法模型 — [concept] 基于环卫作业场景建立的数学模型，用于AI分析。
  - 环卫监管 — [concept] 对环境卫生工作进行监督和管理的过程。
  - 路面清扫 — [concept] 环卫作业中的一种具体任务，指清扫路面。
  - 洒水作业 — [concept] 环卫作业中的一种具体任务，指洒水降尘等。
  - 生活垃圾分类 — [concept] 对生活垃圾进行分类处理的概念。
  - 分类运输 — [concept] 按垃圾类别分别运输的方式。
  - 分类处理 — [concept] 按垃圾类别分别处理的方式。
  - 垃圾减量化 — [concept] 减少垃圾产生量的处理原则。
  - 资源化 — [concept] 将垃圾转化为可再利用资源的原则。
  - 无害化 — [concept] 使垃圾处理不危害环境的原则。
  - 超级AI算法 — [concept] 一种高级人工智能算法，用于环卫状态监测。
  - 空间信息 — [concept] 与地理位置相关的信息技术。
  - 云存储 — [concept] 将数据存储在云端的技术。
  - 图像识别 — [concept] 通过图像分析识别对象的技术。
  - 合肥小环物联科技有限公司 (primary) — [product] aliases=小环物联 公司简称，指代合肥小环物联科技有限公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# 环卫超脑V1.4
人工智能将为环卫带来什么？垃圾正在不断侵蚀人类的生存空间。中国年产生活垃圾2.6亿吨，造成损失超500亿，中国环卫产业升级迫在眉睫。随着中国经济不断高速发展，城市消费日益活跃，城市环境压力与日俱增，环卫工作面临巨大挑战。每一个清晨、每一个角落、每一份付出、每一次坚持，都蕴藏着环卫人的信念与执着，中国环卫正向现代化不断迈进，环卫超导走在中国智慧环卫的前端与环卫产业。一同感知人工智能的力量环卫超脑。中国智慧环卫人工智能引领者会同中科院、中科大、安大、上海交大等互联网大数据AI超脑专家，基于城市各种环卫作业场景建立算法模型，运用人工智能尖端技术，极大提升环卫监管的准确性、高效性，大幅降低环卫智慧化成本。让各地环卫监管全面升级成为可能。城市环卫管理更智慧、更简单，环卫超脑及时掌握环卫工人作业情况，实时核查路面清扫、洒水作业质量。居民可以通过环卫超脑提交环卫问题，还可以为环卫工评分点赞。环卫超脑生成5星排名，奖励优秀环卫工人环卫超脑。江浙区生活垃圾分类数据与垃圾运输进行算法同步，实现垃圾转运、分类运输、分类处理，推动落实垃圾减量化、资源化、无害化。环卫超脑运用超级AI算法，垃圾桶不装传感器，人工智能学习3周即可实时掌握全域垃圾桶收运状态。环卫超脑打造人工智能、空间信息、物联网、云存储、图像识别、行为AI等多维技术矩阵，精确识别垃圾混装、跨区作业、偷拉偷盗、低效务工、沿途漏洒等各种违规作业情况。在环卫超脑AI协助下，环卫管理可以做到更多，不用执法，累死累活并行，处理事故更快不用亡羊补牢，事前预警始终快人一步更好不用。人工查轨迹，自动证据链报告更贴心更省，不用高投入，低成本，见效快，政府更省钱，科技赋能，助力环卫产业提速增效，智能高效、精准务实，这就是未来的中国智慧环卫，环卫超脑，中国智慧环卫人工智能引领者。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
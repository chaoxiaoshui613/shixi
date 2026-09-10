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

Document: 许倩讲解视频3.txt

Known glossary terms (reference these as subjects):
  - 云平台 — [product] aliases=数字化平台,智慧化环卫平台,智慧平台,智慧环卫 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 洒水车 — [concept] 用于洒水作业的环卫车辆类型。
  - 三位一体工作模式 — [concept] aliases=软硬件结合的三维一体工作模式 软硬件结合的工作模式，包括车辆端、云计算后台和智慧化大屏
  - 探测器 — [concept] 安装在车辆上用于收集数据的设备。
  - 传感器 — [concept] 用于检测物理量的设备，文中指垃圾桶上的传感器。
  - 摄像头 — [concept] 安装在车辆上用于采集图像数据的设备。
  - 智慧化大屏 — [product] 实时呈现各项指标作业的大屏幕显示系统
  - 云图模块 — [concept] 平台中用于展示作业区域和车辆分布等信息的模块
  - 车辆围栏 — [concept] 用于框定作业范围并显示车辆点位的功能
  - 标段 — [concept] 将作业区域划分成的不同区段
  - 作业云图 — [concept] 平台核心功能模块，用于查看作业区域、车辆分布和作业进度
  - 细分模块 — [concept] 用于分析数据背后问题的具体功能模块
  - 抓拍 — [concept] 实时视频功能之一，用于视频抓拍了解情况
  - 作业车辆 — [concept] 执行环卫作业的车辆。
  - 上班时间 — [concept] 车辆或人员开始工作的时间记录。
  - 行驶里程 — [concept] 车辆行驶的总里程数。
  - 环卫监管 — [concept] 对环境卫生工作进行监督和管理的过程。
  - 数据分析 — [concept] 对告警数据进行分析以诊断问题
  - 最干净城市 — [concept] 城市管理目标，指通过精细化管理实现城市环境整洁。
  - 保洁路段 — [concept] 需要进行保洁作业的道路区段。
  - 保洁趟数 — [concept] 保洁作业完成的次数指标。
  - 完成率 — [concept] 作业完成情况的百分比指标。
  - 实时分析 — [concept] 对实时数据进行分析的功能。
  - 环卫资源 — [concept] 用于环卫工作的人员和车辆等资源。
  - 出勤数量 — [concept] 车辆或人员出勤的数量指标。
  - 出勤率 — [concept] 出勤数量与总数量的比率指标。
  - 出车分析 — [concept] 对车辆出车情况进行分析的功能。
  - 出车对比 — [concept] 对不同车辆或区域出车情况进行对比的功能。
  - 工作里程 — [concept] 车辆作业行驶的里程数。
  - 出勤天数 — [concept] 车辆或人员出勤的天数指标。
  - 闲置天数 — [concept] 车辆或人员未出勤的天数指标。
  - 作业总里程 — [concept] 车辆作业累计行驶的总里程。
  - 加水量 — [concept] 洒水车加水的水量指标。
  - 合肥小环物联科技有限公司 (primary) — [product] aliases=小环物联 公司简称，指代合肥小环物联科技有限公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# 许倩讲解视频3
大家好，我是讲解员许倩，今天我为大家带来的主题是数字化平台助力最干净城市建设。我区结合数字技术打造智慧平台，助力环卫监管，为最干净城市赋能。接下来由我具体介绍该平台，平台采用软硬件结合的三位一体工作模式，车辆加装探测器，传感器，摄像头实时收集一线数据，云平台后台实时计算产出有效内容，智慧化大屏实时呈现各项指标，作业云图模块就是这种工作模式的集中体现。点击车辆围栏，能够自动框定作业范围，显示不同标段，划分并及时显示车辆点位，这时我去南北片的作业区域和车辆分布一目了然。通过读取云图，我们能够整体了解各标段保洁路段保洁趟数和完成情况。绿色为已完成当天额定趟次，橙色为已开展作业但未跑完额定趟次。灰色的为当天尚未开展作业的路段，点击选定道路还能查看当天作业详情。通过道路具体情况具体显示不同时段的作业趟数、完成率显示，并抓拍当天已前往该区域作业车辆等。当我们借助作业云图整体研判后，我们就能对症下药，通过各项细分模块进行分析。我们可以通过实时分析了解人、车等环卫资源的投入情况，可以看到繁昌共46辆车，目前已出动了41辆。下面的卡片可以明确的看到各家公司的车型及他们的出勤数量、出勤率可以选择同一企业各类型车辆进行出车分析，也可以选择同一车型对南北片。进行出车对比，在详情里可以筛选某一公司，可以看到上班时间和工作里程，同时下载留存。点击车辆卡片，可以看到单个车辆出勤天数、闲置天数及作业总里程。下面两个报表可以看到车辆在不同时间段的行驶里程，以及洒水车加水量与作业里程的对比。智慧化平台通过自动化和智能化的方式可以大大提高我们的工作效率。通过数据分析，平台可以精准掌握各区域的垃圾产生量、清扫频次等，为管理部门提供科学依据，实现环卫工作的精细化管理。这有助于提升环卫的服务质量，感谢大家的聆听。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
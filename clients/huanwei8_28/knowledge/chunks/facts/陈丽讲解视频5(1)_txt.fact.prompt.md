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

Document: 陈丽讲解视频5(1).txt

Known glossary terms (reference these as subjects):
  - 智能作业工牌 — [product] aliases=智能工牌 支持GPS/北斗定位、一键求救、跌倒报警、语音对讲等功能，专为一线环卫工人设计的工牌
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
  - 环卫工人 — [concept] aliases=城市的美容师 从事城市清洁工作的工人，是高温作业的主要暴露群体。
  - 洒水作业 — [concept] 环卫作业中的一种具体任务，指洒水降尘等。
  - 最干净城市 — [concept] 城市管理目标，指通过精细化管理实现城市环境整洁。
  - 保洁趟数 — [concept] 保洁作业完成的次数指标。
  - 完成率 — [concept] 作业完成情况的百分比指标。
  - 加水量 — [concept] 洒水车加水的水量指标。
  - 加水记录折线图 — [concept] 展示加水量和洒水作业里程的图表
  - 洒水作业里程 — [concept] 洒水车作业里程的指标
  - 洒水明细 — [concept] 每辆车每天的洒水作业记录
  - 加水曲线 — [concept] 表示加水量的曲线
  - 里程曲线 — [concept] 表示洒水作业里程的曲线
  - 一键SOS求救功能 — [concept] 紧急情况下的求救功能
  - 合肥小环物联科技有限公司 (primary) — [product] aliases=小环物联 公司简称，指代合肥小环物联科技有限公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# 陈丽讲解视频5(1)
大家好，我是今天的讲解员陈丽。今天给大家带来的主题是数字化平台助力最干净城市建设。平台采用软硬件结合的三位一体工作模式。这一幅加水记录折线图呈现的是加水量和洒水作业里程的分析。从这张图表我们可以看见两家企业的整体加水量。下面就是每一辆车每一天的加水明细。我们可以点开任意一台车辆，查看它的洒水明细。从这张图表的浅蓝色水量波峰，我们可以看见洒水集中加水的时间段，深蓝色的里程波峰可以告诉我们洒水作业的高峰。这两条折线相吻合，呈现出正比例趋势，表明当前的洒水工作状态是正常的。那么，右边我们可以看见它只有加水曲线，但没有相对应的里程曲线。这是因为呢，洒水车完成了当日的工作任务，他加完水即返回了停车场。车辆加装探测器、传感器、摄像头实时收集一线数据，云平台实时计算产出有效内容，智慧化大屏实时呈现各项指标作业。云图模块正是这种工作模式的集中体现。点击车辆围栏按钮，能够自动框定作业范围，显示不同标段划分并及时显示车辆定位。这时，我区南北片的作业区域和车辆分布一目了然。通过读取云图，我们能够整体了解各标段保洁道路的保洁趟数和完成情况。绿色为已完成当天额定套数，橙色为已开展作业但尚未完成额定套数，灰色的为当天尚未开展作业的路段。点击选定道路，还能查看当天作业详情，追踪道路具体情况，具体显示不同时段的作业趟数、完成率显示，并抓拍当天已前往该区域作业车辆等。当我们借助作业云图整体研判后，我们就能够对症下药，通过各项细分模块进行分析。智慧化环卫平台实现了对人员和车辆的调度和精细化管理，从线下转至线上，降低了人力物力和财力的浪费，实现降本增效。智慧化环卫平台在提升城市环卫管理效率的同时，也体现了对环卫工人的人文关怀。通过为环卫工人配备智能工牌等设备，提供一键SOS求救功能，确保在紧急情况下能够迅速获得援助，保障工人的人身安全。感谢大家的聆听。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
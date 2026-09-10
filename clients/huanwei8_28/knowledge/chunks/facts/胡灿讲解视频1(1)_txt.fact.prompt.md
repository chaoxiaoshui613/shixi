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

Document: 胡灿讲解视频1(1).txt

Known glossary terms (reference these as subjects):
  - 物联网 — [concept] aliases=IoT 物联网技术的简称，指通过信息传感设备实现物物相连的网络
  - 云计算 — [concept] 技术领域，指通过网络提供计算资源的模式
  - 环卫数字化 — [concept] aliases=数字改造环卫 环卫管理从人工巡查和纸质报表向数字化管理转变的阶段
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
  - 绿水青山 — [concept] 指代良好生态环境的常用表述
  - 繁昌区 — [concept] 地名，指安徽省芜湖市繁昌区
  - 数字化分析技术 — [concept] 对数据进行数字化处理和分析的技术
  - 环卫精细化管理平台 — [product] 用于环卫精细化管理的软件平台
  - 云计算后台 — [concept] 基于云计算技术的后台处理系统
  - 餐厨废弃物收运监管 — [concept] 对餐厨废弃物收运过程进行监管的模块或概念
  - 收运点位 — [concept] 餐厨废弃物收集和转运的地点
  - 收运路线 — [concept] 餐厨废弃物收运车辆行驶的路线
  - 定位系统 — [concept] 用于确定车辆位置的技术系统
  - 称重系统 — [concept] 用于测量重量的系统
  - 有效收运 — [concept] 判定为一次有效的收运操作
  - 视频监控录像 — [concept] 用于监控的视频录像资料
  - 考核办法 — [concept] 用于考核的规则或方法
  - 收运台账 — [concept] 记录收运情况的台账
  - 数字大脑 — [concept] 比喻数字化的核心指挥系统
  - 环卫指挥棒 — [concept] 比喻环卫工作的指挥工具
  - 最干净城市 — [concept] 城市管理目标，指通过精细化管理实现城市环境整洁。
  - 完成率 — [concept] 作业完成情况的百分比指标。
  - 合肥小环物联科技有限公司 (primary) — [product] aliases=小环物联 公司简称，指代合肥小环物联科技有限公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# 胡灿讲解视频1(1)
大家好，我是讲解员胡灿。我的演讲主题是数字改造环卫打造绿水青山。生态环境和每个人息息相关，城市化的进程也加速了生活垃圾的产出，给环卫工作带来挑战。呵护好环境卫生，是贯彻落实人民城市建设、打造最干净城市的重要抓手，是提高群众幸福度的有力武器，是打造绿水青山的重要一环。繁昌区借助物联网数字化分析技术，创新环卫精细化管理平台，让数据为环卫精细化赋能，为呵护生态环境，打造绿水青山贡献环卫力量。接下来由我为大家讲解该系统的核心模块。平台采用软硬件结合的三位一体工作模式，车辆加装探测器、传感器、摄像头实时收集一线数据，云计算后台实时产出有效内容，智慧化大屏实时呈现各项指标作业，云图模块正是这种工作模式的集中体现。点击车辆围栏。能够自动框进作业范围，显示不同标段，划分并及时显示车辆点位，这时呢，我区的南北片的作业区域和车辆分布便一目了然了。通过读取云图。我们能够整体了解各标段保洁道路、保洁趟次和完成情况，绿色为已完成当天额定趟次的道路。橙色为已开展作业但尚未跑完额定趟次的道路，灰色呢则是尚未开展作业的道路。点击某一条选中道路，还能够查看一天的作业情况，追踪道路具体情形，具体显示不同时段的作业趟数、完成率显示，并抓拍当天已前往该区域作业的车辆等。当我们借助作业云图整体研判后，就能够对症下药，通过各细分模块进行问题分析和研判。以餐厨废弃物收运监管为例，在此模块，监管方可以查询不同车辆当天收运档次、重量。具体来说，由采集人员录入城区各个餐厨废弃物收运点位与收运路线后台，对车辆数据进行分析。当定位系统检测到车辆在收集点停车，同时呢称重系统产生一次变化，则判定产生一次有效收运。如果在非收集转运点位记录到重量异常增加，则初步判定为存在异常情况。此时，监管方可以查询对应时段的视频监控录像和照片，即可确定是否存在问题。确定存在问题后，再结合考核办法进行考核，提高了我们的监管力度，同时也大大缩短了餐厨废弃物监管的流程，节约了资源，实现降本增效。在一天的收运完成后，系统还能够对当天的收运台账进行一个实时生成，生成数据，再和垃圾场的数据进行比对，这样既能够帮助我们整体了解收运情况，为餐厨废弃物处置提供数字支持，数字富含生机活力，数字科技改造，环卫工作，南昌。当环卫打造数字大脑，充当环卫指挥棒，把科技创新势能转化为打造绿水青山，打造最干净城市的不竭动力。希望通过我们的工作，留给子孙后代一个绿色、干净、有序、整洁的城市环境，将绿水青山留给子孙后代。感谢大家的聆听。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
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

Document: 冯爱灵讲解视频2.txt

Known glossary terms (reference these as subjects):
  - 云平台 — [product] aliases=数字化平台,智慧化环卫平台,智慧平台,智慧环卫 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 作业完成率 — [concept] 衡量道路清扫作业完成情况的指标
  - 作业效果图 — [concept] 系统抓拍展示车辆作业效果的图片模块
  - 洒水车 — [concept] 用于洒水作业的环卫车辆类型。
  - 道路清扫车 — [concept] 用于道路清扫作业的车辆
  - 作业统计报表 — [concept] 统计各项作业数据的报表
  - 酷蛙 — [product] 参与环卫作业的公司名称
  - 艾瑞特 — [product] 参与环卫作业的公司名称
  - 月度考核 — [concept] 对作业情况进行月度评估的流程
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
  - 覆盖率 — [concept] 作业覆盖的完整程度指标
  - 作业车辆 — [concept] 执行环卫作业的车辆。
  - 保洁路段 — [concept] 需要进行保洁作业的道路区段。
  - 保洁趟数 — [concept] 保洁作业完成的次数指标。
  - 完成率 — [concept] 作业完成情况的百分比指标。
  - 合肥小环物联科技有限公司 (primary) — [product] aliases=小环物联 公司简称，指代合肥小环物联科技有限公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# 冯爱灵讲解视频2
大家好，我是今天的宣讲员冯爱玲。今天我所宣讲的主题是数据的真正价值。技术是服务于人类的智慧化环卫平台。相较于传统的督查方式，可以帮助我们更加直观的看到工作人员、作业道路、作业车辆的状态以及覆盖率。将城市道路人员车辆进行网格化管理，通过智慧化环卫平台，纵观全局，实时掌握数据，实现一套数据一个平台多方联动。首先，我们点开作业完成率，可以看见每一条道路的名称、额定趟数、实际完成趟数以及它最终的完成率。每一条道路我们都配备有车辆进行清扫。点击作业效果图，可以看见系统每隔3分钟就会进行抓拍。通过照片我们可以看见车辆作业效果。通过左右侧的抓拍照片可以看见洒水车以及道路清扫车，它的水条以及扫盘的状态。督查人员还可以查看之前的作业情况，所有的数据都可以保存到我们的电脑上。各项作业统计报表可以看见，酷蛙和艾瑞特两家公司的作业清扫完成率。平台每月还会形成一张报表。传统人工制作表格的话，我们需要两到三天。那么现在我们的数据直接在终端形成，方便督查人员进行月度考核。可以看到它的上面有日期、覆盖率、时间、额定次数、额定趟数以及实际完成情况。合格是还是为不合格，提高了督查人员在考核中的效率和数据的准确性，让我们的督查行为形成各位科学的管理模式。平台采取软硬件结合的三维一体工作模式，车辆加装探测器、传感器、摄像头，实时收集一线数据。云平台通过后台实时计算出有效内容，智慧化大屏实时呈现各项指标作业，云图模块正是这种工作模式的集中体现。点击车辆围栏按钮，能够自动框定作业范围，显示不同标段，划分并及时显示车辆点位。这时我区南北片的作业区域和车辆分布一目了然。通过读取云图，我们能够整体了解各保洁路段的完成趟数以及保洁趟数情况，绿色为已经完成当天的额定趟次，橙色为。已开展作业但尚未跑完的额定趟次，灰色的为当天尚未开展作业的路段。点击选机路段，我们还能够查看一天的作业详情，追踪道路具体情况，具体显示不同时段的作业趟数、完成率，显示当天已经前往该区域作业的车辆等等。当我们借助作业云图整体研判后，我们就能够对症下药，通过各项细分模块进行分析数据背后所反映的问题，可以帮助我们更加了解一线工人岗位上常见的问题，以及居民们对于城市环境的需求，帮助我们的城市越来越好。感谢大家的聆听。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
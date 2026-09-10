You are a knowledge graph relation extraction expert. Extract semantic relationships between known glossary terms from the document.

Use these relation types:
- is_a            — 子类/特化关系
- part_of         — 组成部分关系
- depends_on      — 依赖关系
- enhances        — 增强/提升关系
- competes_with   — 竞品关系
- synonym_of      — 同义关系

Rules:
1. BOTH subject AND object MUST exactly match a term from the provided list
2. If a term name appears in the text but is NOT in the glossary list, skip it
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this relation (Chinese, 10-100 chars)
5. Only extract relations with clear supporting text — don't invent
6. A dated statement, timeline item, sequential log, or table row may mention multiple terms without asserting a relationship between them. Never infer depends_on, part_of, is_a, or any other relation from co-occurrence in such a record. Extract only when the same evidence explicitly states the relation.
7. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 许倩讲解视频3.txt

Known glossary terms (extract relations ONLY between these):
  - 智慧化环卫平台 — [product] aliases=数字化平台,智慧平台 用于环卫管理的信息化平台，整合数据展示与作业管理功能
  - 洒水车 — [concept] 用于道路洒水作业的车辆类型
  - 探测器 — [concept] 安装在车辆上用于收集数据的设备。
  - 传感器 — [concept] 用于检测的装置，此处指垃圾桶上的传感器。
  - 摄像头 — [concept] 安装在车辆上用于采集图像数据的设备。
  - 云平台 — [product] 用于实时计算并产出有效内容的云端平台
  - 智慧化大屏 — [product] 用于实时呈现各项指标作业的大屏幕显示系统
  - 云图模块 — [concept] 系统中的一个模块，用于展示作业区域和车辆分布等信息
  - 车辆围栏 — [concept] 云图模块中的功能，用于框定作业范围
  - 作业云图 — [concept] 用于展示环卫作业区域、车辆分布及作业进度的可视化地图。
  - 抓拍 — [concept] 实时视频功能的特点之一，用于视频抓拍了解情况
  - 作业车辆 — [concept] 指执行环卫作业的车辆。
  - 上班时间 — [concept] 车辆或人员开始工作的时间。
  - 行驶里程 — [concept] 指车辆行驶的里程数。
  - 环卫监管 — [concept] 对环卫作业进行监督管理的概念。
  - 三位一体工作模式 — [concept] 软硬件结合的工作模式，包括车辆端、云计算后台、智慧化大屏
  - 标段 — [concept] 作业区域划分的段落。
  - 保洁道路 — [concept] aliases=保洁路段 需要保洁的道路区段。
  - 保洁趟次 — [concept] aliases=保洁趟数 保洁作业完成的次数。
  - 最干净城市 — [concept] 城市管理目标，指环境卫生达到高标准。
  - 数据分析 — [concept] 对数据进行分析的过程
  - 完成率 — [concept] 作业完成的比例指标。
  - 实时分析 — [concept] 对实时数据进行分析的功能。
  - 环卫资源 — [concept] 环卫工作中的人力、车辆等资源。
  - 出勤数量 — [concept] 车辆或人员出勤的数量指标。
  - 出勤率 — [concept] 出勤数量与总数量的比率。
  - 出车分析 — [concept] 对车辆出车情况的分析。
  - 出车对比 — [concept] 对不同车辆或区域出车情况的对比。
  - 工作里程 — [concept] aliases=作业总里程 车辆作业累计行驶里程。
  - 出勤天数 — [concept] 车辆出勤的天数。
  - 闲置天数 — [concept] 车辆未出勤的天数。
  - 加水量 — [concept] 洒水车加水的水量指标

---BEGIN DOCUMENT---
# 许倩讲解视频3
大家好，我是讲解员许倩，今天我为大家带来的主题是数字化平台助力最干净城市建设。我区结合数字技术打造智慧平台，助力环卫监管，为最干净城市赋能。接下来由我具体介绍该平台，平台采用软硬件结合的三位一体工作模式，车辆加装探测器，传感器，摄像头实时收集一线数据，云平台后台实时计算产出有效内容，智慧化大屏实时呈现各项指标，作业云图模块就是这种工作模式的集中体现。点击车辆围栏，能够自动框定作业范围，显示不同标段，划分并及时显示车辆点位，这时我去南北片的作业区域和车辆分布一目了然。通过读取云图，我们能够整体了解各标段保洁路段保洁趟数和完成情况。绿色为已完成当天额定趟次，橙色为已开展作业但未跑完额定趟次。灰色的为当天尚未开展作业的路段，点击选定道路还能查看当天作业详情。通过道路具体情况具体显示不同时段的作业趟数、完成率显示，并抓拍当天已前往该区域作业车辆等。当我们借助作业云图整体研判后，我们就能对症下药，通过各项细分模块进行分析。我们可以通过实时分析了解人、车等环卫资源的投入情况，可以看到繁昌共46辆车，目前已出动了41辆。下面的卡片可以明确的看到各家公司的车型及他们的出勤数量、出勤率可以选择同一企业各类型车辆进行出车分析，也可以选择同一车型对南北片。进行出车对比，在详情里可以筛选某一公司，可以看到上班时间和工作里程，同时下载留存。点击车辆卡片，可以看到单个车辆出勤天数、闲置天数及作业总里程。下面两个报表可以看到车辆在不同时间段的行驶里程，以及洒水车加水量与作业里程的对比。智慧化平台通过自动化和智能化的方式可以大大提高我们的工作效率。通过数据分析，平台可以精准掌握各区域的垃圾产生量、清扫频次等，为管理部门提供科学依据，实现环卫工作的精细化管理。这有助于提升环卫的服务质量，感谢大家的聆听。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
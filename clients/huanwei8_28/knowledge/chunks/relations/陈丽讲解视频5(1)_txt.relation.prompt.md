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

Document: 陈丽讲解视频5(1).txt

Known glossary terms (extract relations ONLY between these):
  - 智能作业工牌 — [product] aliases=智能工牌 支持GPS/北斗定位、一键求救、跌倒报警、语音对讲等功能的工牌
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
  - 环卫工人 — [concept] aliases=城市的美容师 从事城市清洁工作的工人，本片主要关注对象
  - 洒水作业 — [concept] 对路面进行洒水的作业类型。
  - 三位一体工作模式 — [concept] 软硬件结合的工作模式，包括车辆端、云计算后台、智慧化大屏
  - 标段 — [concept] 作业区域划分的段落。
  - 保洁道路 — [concept] aliases=保洁路段 需要保洁的道路区段。
  - 保洁趟次 — [concept] aliases=保洁趟数 保洁作业完成的次数。
  - 最干净城市 — [concept] 城市管理目标，指环境卫生达到高标准。
  - 完成率 — [concept] 作业完成的比例指标。
  - 加水量 — [concept] 洒水车加水的水量指标
  - 加水记录折线图 — [concept] 展示加水量和洒水作业里程关系的折线图
  - 洒水作业里程 — [concept] 洒水车作业行驶的里程指标
  - 洒水明细 — [concept] 每辆车每天的洒水作业详细记录
  - 加水曲线 — [concept] 表示加水量随时间变化的曲线
  - 里程曲线 — [concept] 表示洒水作业里程随时间变化的曲线
  - 一键SOS求救功能 — [concept] 紧急情况下快速获得援助的功能

---BEGIN DOCUMENT---
# 陈丽讲解视频5(1)
大家好，我是今天的讲解员陈丽。今天给大家带来的主题是数字化平台助力最干净城市建设。平台采用软硬件结合的三位一体工作模式。这一幅加水记录折线图呈现的是加水量和洒水作业里程的分析。从这张图表我们可以看见两家企业的整体加水量。下面就是每一辆车每一天的加水明细。我们可以点开任意一台车辆，查看它的洒水明细。从这张图表的浅蓝色水量波峰，我们可以看见洒水集中加水的时间段，深蓝色的里程波峰可以告诉我们洒水作业的高峰。这两条折线相吻合，呈现出正比例趋势，表明当前的洒水工作状态是正常的。那么，右边我们可以看见它只有加水曲线，但没有相对应的里程曲线。这是因为呢，洒水车完成了当日的工作任务，他加完水即返回了停车场。车辆加装探测器、传感器、摄像头实时收集一线数据，云平台实时计算产出有效内容，智慧化大屏实时呈现各项指标作业。云图模块正是这种工作模式的集中体现。点击车辆围栏按钮，能够自动框定作业范围，显示不同标段划分并及时显示车辆定位。这时，我区南北片的作业区域和车辆分布一目了然。通过读取云图，我们能够整体了解各标段保洁道路的保洁趟数和完成情况。绿色为已完成当天额定套数，橙色为已开展作业但尚未完成额定套数，灰色的为当天尚未开展作业的路段。点击选定道路，还能查看当天作业详情，追踪道路具体情况，具体显示不同时段的作业趟数、完成率显示，并抓拍当天已前往该区域作业车辆等。当我们借助作业云图整体研判后，我们就能够对症下药，通过各项细分模块进行分析。智慧化环卫平台实现了对人员和车辆的调度和精细化管理，从线下转至线上，降低了人力物力和财力的浪费，实现降本增效。智慧化环卫平台在提升城市环卫管理效率的同时，也体现了对环卫工人的人文关怀。通过为环卫工人配备智能工牌等设备，提供一键SOS求救功能，确保在紧急情况下能够迅速获得援助，保障工人的人身安全。感谢大家的聆听。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
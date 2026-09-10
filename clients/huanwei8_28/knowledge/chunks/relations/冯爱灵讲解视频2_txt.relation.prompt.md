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

Document: 冯爱灵讲解视频2.txt

Known glossary terms (extract relations ONLY between these):
  - 智慧化环卫平台 — [product] aliases=数字化平台,智慧平台 用于环卫管理的信息化平台，整合数据展示与作业管理功能
  - 作业完成率 — [concept] 衡量道路清扫作业完成情况的指标名称
  - 作业效果图 — [concept] 展示车辆作业效果的抓拍图像模块
  - 洒水车 — [concept] 用于道路洒水作业的车辆类型
  - 道路清扫车 — [concept] 用于道路清扫作业的车辆类型
  - 作业统计报表 — [concept] 汇总作业完成情况的统计报表
  - 酷蛙 — [product] 参与环卫作业的公司名称
  - 艾瑞特 — [product] 参与环卫作业的公司名称
  - 月度考核 — [concept] 按月进行的考核流程
  - 探测器 — [concept] 安装在车辆上用于收集数据的设备。
  - 传感器 — [concept] 用于检测的装置，此处指垃圾桶上的传感器。
  - 摄像头 — [concept] 安装在车辆上用于采集图像数据的设备。
  - 云平台 — [product] 用于实时计算并产出有效内容的云端平台
  - 智慧化大屏 — [product] 用于实时呈现各项指标作业的大屏幕显示系统
  - 云图模块 — [concept] 系统中的一个模块，用于展示作业区域和车辆分布等信息
  - 车辆围栏 — [concept] 云图模块中的功能，用于框定作业范围
  - 作业云图 — [concept] 用于展示环卫作业区域、车辆分布及作业进度的可视化地图。
  - 抓拍 — [concept] 实时视频功能的特点之一，用于视频抓拍了解情况
  - 覆盖率 — [concept] 指作业覆盖的比例。
  - 作业车辆 — [concept] 指执行环卫作业的车辆。
  - 标段 — [concept] 作业区域划分的段落。
  - 保洁道路 — [concept] aliases=保洁路段 需要保洁的道路区段。
  - 保洁趟次 — [concept] aliases=保洁趟数 保洁作业完成的次数。
  - 完成率 — [concept] 作业完成的比例指标。

---BEGIN DOCUMENT---
# 冯爱灵讲解视频2
大家好，我是今天的宣讲员冯爱玲。今天我所宣讲的主题是数据的真正价值。技术是服务于人类的智慧化环卫平台。相较于传统的督查方式，可以帮助我们更加直观的看到工作人员、作业道路、作业车辆的状态以及覆盖率。将城市道路人员车辆进行网格化管理，通过智慧化环卫平台，纵观全局，实时掌握数据，实现一套数据一个平台多方联动。首先，我们点开作业完成率，可以看见每一条道路的名称、额定趟数、实际完成趟数以及它最终的完成率。每一条道路我们都配备有车辆进行清扫。点击作业效果图，可以看见系统每隔3分钟就会进行抓拍。通过照片我们可以看见车辆作业效果。通过左右侧的抓拍照片可以看见洒水车以及道路清扫车，它的水条以及扫盘的状态。督查人员还可以查看之前的作业情况，所有的数据都可以保存到我们的电脑上。各项作业统计报表可以看见，酷蛙和艾瑞特两家公司的作业清扫完成率。平台每月还会形成一张报表。传统人工制作表格的话，我们需要两到三天。那么现在我们的数据直接在终端形成，方便督查人员进行月度考核。可以看到它的上面有日期、覆盖率、时间、额定次数、额定趟数以及实际完成情况。合格是还是为不合格，提高了督查人员在考核中的效率和数据的准确性，让我们的督查行为形成各位科学的管理模式。平台采取软硬件结合的三维一体工作模式，车辆加装探测器、传感器、摄像头，实时收集一线数据。云平台通过后台实时计算出有效内容，智慧化大屏实时呈现各项指标作业，云图模块正是这种工作模式的集中体现。点击车辆围栏按钮，能够自动框定作业范围，显示不同标段，划分并及时显示车辆点位。这时我区南北片的作业区域和车辆分布一目了然。通过读取云图，我们能够整体了解各保洁路段的完成趟数以及保洁趟数情况，绿色为已经完成当天的额定趟次，橙色为。已开展作业但尚未跑完的额定趟次，灰色的为当天尚未开展作业的路段。点击选机路段，我们还能够查看一天的作业详情，追踪道路具体情况，具体显示不同时段的作业趟数、完成率，显示当天已经前往该区域作业的车辆等等。当我们借助作业云图整体研判后，我们就能够对症下药，通过各项细分模块进行分析数据背后所反映的问题，可以帮助我们更加了解一线工人岗位上常见的问题，以及居民们对于城市环境的需求，帮助我们的城市越来越好。感谢大家的聆听。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
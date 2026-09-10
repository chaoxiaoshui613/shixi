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

Document: 胡灿讲解视频1(1).txt [part 1]

Known glossary terms (extract relations ONLY between these):
  - 物联网 — [concept] aliases=IoT 物联网技术的简称，指物物相连的互联网
  - 云计算 — [concept] 技术领域，指通过网络提供计算服务
  - 探测器 — [concept] 安装在车辆上用于收集数据的设备。
  - 传感器 — [concept] 用于检测的装置，此处指垃圾桶上的传感器。
  - 摄像头 — [concept] 安装在车辆上用于采集图像数据的设备。
  - 智慧化大屏 — [product] 用于实时呈现各项指标作业的大屏幕显示系统
  - 云图模块 — [concept] 系统中的一个模块，用于展示作业区域和车辆分布等信息
  - 车辆围栏 — [concept] 云图模块中的功能，用于框定作业范围
  - 作业云图 — [concept] 用于展示环卫作业区域、车辆分布及作业进度的可视化地图。
  - 抓拍 — [concept] 实时视频功能的特点之一，用于视频抓拍了解情况
  - 数字改造环卫 — [concept] 利用数字技术对环卫工作进行改造升级的概念
  - 绿水青山 — [concept] 指代良好生态环境的常用表述
  - 繁昌区 — [concept] 地名，指安徽省芜湖市繁昌区
  - 数字化分析技术 — [concept] 对数据进行分析处理的技术
  - 环卫精细化管理平台 — [product] 用于环卫精细化管理的平台系统
  - 三位一体工作模式 — [concept] 软硬件结合的工作模式，包括车辆端、云计算后台、智慧化大屏
  - 云计算后台 — [concept] 进行数据处理和分析的后台系统
  - 标段 — [concept] 作业区域划分的段落。
  - 保洁道路 — [concept] aliases=保洁路段 需要保洁的道路区段。
  - 保洁趟次 — [concept] aliases=保洁趟数 保洁作业完成的次数。
  - 餐厨废弃物收运监管 — [concept] 对餐厨废弃物收运过程进行监管的模块
  - 收运点位 — [concept] 餐厨废弃物收运的指定地点
  - 收运路线 — [concept] 餐厨废弃物收运的行驶路线
  - 定位系统 — [concept] 用于检测车辆位置的系统
  - 称重系统 — [concept] 用于检测重量变化的系统
  - 有效收运 — [concept] 判定为一次有效的收运行为
  - 视频监控录像 — [concept] 用于查看现场情况的录像资料
  - 考核办法 — [concept] 用于考核的规则或方法
  - 收运台账 — [concept] 记录收运情况的台账
  - 最干净城市 — [concept] 城市管理目标，指环境卫生达到高标准。
  - 完成率 — [concept] 作业完成的比例指标。

---BEGIN DOCUMENT---
# 胡灿讲解视频1(1)
大家好，我是讲解员胡灿。
我的演讲主题是数字改造环卫打造绿水青山。
生态环境和每个人息息相关，城市化的进程也加速了生活垃圾的产出，给环卫工作带来挑战。
呵护好环境卫生，是贯彻落实人民城市建设、打造最干净城市的重要抓手，是提高群众幸福度的有力武器，是打造绿水青山的重要一环。
繁昌区借助物联网数字化分析技术，创新环卫精细化管理平台，让数据为环卫精细化赋能，为呵护生态环境，打造绿水青山贡献环卫力量。
接下来由我为大家讲解该系统的核心模块。
平台采用软硬件结合的三位一体工作模式，车辆加装探测器、传感器、摄像头实时收集一线数据，云计算后台实时产出有效内容，智慧化大屏实时呈现各项指标作业，云图模块正是这种工作模式的集中体现。
点击车辆围栏。
能够自动框进作业范围，显示不同标段，划分并及时显示车辆点位，这时呢，我区的南北片的作业区域和车辆分布便一目了然了。
通过读取云图。
我们能够整体了解各标段保洁道路、保洁趟次和完成情况，绿色为已完成当天额定趟次的道路。
橙色为已开展作业但尚未跑完额定趟次的道路，灰色呢则是尚未开展作业的道路。
点击某一条选中道路，还能够查看一天的作业情况，追踪道路具体情形，具体显示不同时段的作业趟数、完成率显示，并抓拍当天已前往该区域作业的车辆等。
当我们借助作业云图整体研判后，就能够对症下药，通过各细分模块进行问题分析和研判。
以餐厨废弃物收运监管为例，在此模块，监管方可以查询不同车辆当天收运档次、重量。
具体来说，由采集人员录入城区各个餐厨废弃物收运点位与收运路线后台，对车辆数据进行分析。
当定位系统检测到车辆在收集点停车，同时呢称重系统产生一次变化，则判定产生一次有效收运。
如果在非收集转运点位记录到重量异常增加，则初步判定为存在异常情况。
此时，监管方可以查询对应时段的视频监控录像和照片，即可确定是否存在问题。
确定存在问题后，再结合考核办法进行考核，提高了我们的监管力度，同时也大大缩短了餐厨废弃物监管的流程，节约了资源，实现降本增效。
在一天的收运完成后，系统还能够对当天的收运台账进行一个实时生成，生成数据，再和垃圾场的数据进行比对，这样既能够帮助我们整体了解收运情况，为餐厨废弃物处置提供数字支持，数字富含生机活力，数字科技改造，环卫工作，南昌。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
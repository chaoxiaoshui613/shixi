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

Document: 汪俊讲解视频4.txt

Known glossary terms (extract relations ONLY between these):
  - 道路保洁 — [concept] 业务领域，指道路清洁维护
  - 洒水车 — [concept] 用于道路洒水作业的车辆类型
  - 摄像头 — [concept] 安装在车辆上用于采集图像数据的设备。
  - 作业云图 — [concept] 用于展示环卫作业区域、车辆分布及作业进度的可视化地图。
  - 智慧环卫 — [concept] 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 实时视频 — [concept] 平台功能模块，用于日常监管，包含抓拍、对讲、驾驶行为分析三个特点
  - 抓拍 — [concept] 实时视频功能的特点之一，用于视频抓拍了解情况
  - 对讲 — [concept] 实时视频功能的特点之一，用于与驾驶员实时沟通
  - 驾驶行为分析 — [concept] aliases=DSM,DSM价值行为分析,DSM驾驶行为分析 实时视频功能的特点之一，用于分析驾驶员工作状态
  - 南北标段 — [concept] 指环卫作业区域划分的南北两个标段。
  - 作业进度 — [concept] aliases=道路保洁作业进度 道路保洁作业的进度状态，用颜色区分
  - 道路基本信息 — [concept] 指道路的基础信息，如名称、位置等。
  - 作业要求 — [concept] 指对环卫作业的具体要求或标准。
  - 当日额定趟数 — [concept] 当日规定的作业趟数指标
  - 实际趟数 — [concept] 实际完成的作业趟数指标
  - 覆盖率 — [concept] 指作业覆盖的比例。
  - 作业路线 — [concept] 指车辆执行作业的路线。
  - 电子工牌 — [product] 用于采集信息的设备
  - 督查考核 — [concept] 对环卫作业的督查和考核工作
  - 作业量 — [concept] 作业量的监控指标
  - 作业质量 — [concept] 作业质量的监控指标
  - 作业行为 — [concept] 作业行为的监控指标
  - 作业车辆 — [concept] 指执行环卫作业的车辆。
  - 自动识别 — [concept] 指系统对车辆进行自动识别的功能。
  - 轨迹 — [concept] 指车辆行驶的轨迹。
  - 质量不达标 — [concept] 指作业质量未达到标准。
  - 标段 — [concept] 作业区域划分的段落。
  - 疲劳驾驶 — [concept] 驾驶行为中的一种危险状态
  - 报警处理 — [concept] 对告警信息进行处理的操作

---BEGIN DOCUMENT---
# 汪俊讲解视频4
大家好，我是此次的讲解员汪俊。此次演讲的主题是智慧环卫，让城市更干净。随着城市建设的高速发展，智慧化平台能大大提升我们环卫部门对于环卫作业的监管。接下来由我为大家讲解平台的核心模块。我们可以看到平台上实时视频这个功能，这个功能主要有三个特点，用于我们日常监管。一抓拍。例如，市民李某来电反映洒水车违规作业，遇行人不避让。这个时候，我们就可以通过视频抓拍进行了解并解决。二兑奖。顾名思义，就是可以和驾驶员实时沟通，提高工作效率。三驾驶行为分析，我们在每辆车的驾驶室都安装了摄像头，可以实时观看驾驶员的工作状态。例如驾驶员抽烟。疲劳驾驶。打电话。我们可以通过对讲功能及时提醒驾驶员规范作业，避免安全事故的发生。接下来，我为大家讲解作业云图。通过作业云图的分析，我们可以直观的看到南北标段作业区域、车辆分布以及道路保洁的作业进度。不同颜色代表不同的作业进度，绿色代表已完成作业，橙色代表正在作业中，灰色代表未作业。点击某一条道路，可以查看分时段的作业次数。点击右侧，我们可以查看道路基本信息以及作业要求、当日额定趟数、实际趟数以及完整的覆盖率。点击作业车辆，查看作业路线。系统对车辆进行自动识别，每5秒更新一次轨迹。车辆在作业过程中，系统会每3分钟进行一次抓拍，并对抓拍的图片进行分析，比对是否有空或者质量不达标的情。我已经从事督查考核工作已经有两年多的时间了，在没有智慧化平台上线之前，我们的工作主要是依赖于线下巡查。现在利用电子工牌，车载等设备采集信息，我们可以对路段上的每辆车，每个驾驶员进行线上监管，从他们的作业量、作业质量、作业行为进行实时监控，然后报警处理。通过提高我们的监管时效性，这对于传统的督查考核来说都是质的变化与提升。利用我们精细化、智慧化的平台，更好的辅助我们的工作，为居民提供更加干净的城市环境。和更加美好的生活体验，感谢大家的聆听。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
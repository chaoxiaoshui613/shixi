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

Document: 王亚文讲解视频6(1).txt

Known glossary terms (extract relations ONLY between these):
  - 道路保洁 — [concept] 业务领域，指道路清洁维护
  - 作业云图 — [concept] 用于展示环卫作业区域、车辆分布及作业进度的可视化地图。
  - 智慧环卫 — [concept] 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 抓拍 — [concept] 实时视频功能的特点之一，用于视频抓拍了解情况
  - 南北标段 — [concept] 指环卫作业区域划分的南北两个标段。
  - 作业进度 — [concept] aliases=道路保洁作业进度 道路保洁作业的进度状态，用颜色区分
  - 道路基本信息 — [concept] 指道路的基础信息，如名称、位置等。
  - 作业要求 — [concept] 指对环卫作业的具体要求或标准。
  - 当日额定趟数 — [concept] 当日规定的作业趟数指标
  - 覆盖率 — [concept] 指作业覆盖的比例。
  - 作业路线 — [concept] 指车辆执行作业的路线。
  - 环卫信息化建设引擎 — [concept] 指推动环卫行业信息化转型的核心系统或平台。
  - 分时段作业趟数 — [concept] 指按时间段统计的作业次数。
  - 完成套数 — [concept] 指已完成作业的套数。
  - 作业车辆 — [concept] 指执行环卫作业的车辆。
  - 自动识别 — [concept] 指系统对车辆进行自动识别的功能。
  - 轨迹 — [concept] 指车辆行驶的轨迹。
  - 空保 — [jargon] 指作业中可能出现的空保行为，具体含义未明。
  - 质量不达标 — [concept] 指作业质量未达到标准。
  - 扫地机扫盘不落地 — [concept] 指扫地机扫盘未接触地面的异常情况。
  - 水车喷洒力度不够 — [concept] 指水车喷洒力度不足的异常情况。
  - 日台账 — [concept] 指每日的出车记录台账。
  - 出车数据 — [concept] 指车辆出车的相关数据。
  - 组织机构 — [concept] 指公司或组织的层级结构。
  - 库蛙 — [product] 指一家公司名称。
  - 上班时间 — [concept] 车辆或人员开始工作的时间。
  - 下班时间 — [concept] 指车辆结束工作的时间。
  - 行驶里程 — [concept] 指车辆行驶的里程数。
  - 工出勤时长 — [concept] 指车辆出勤的总时长。
  - 工作时长 — [concept] 指车辆工作的总时长。
  - 作业时长 — [concept] 指车辆执行作业的时长。
  - 标段 — [concept] 作业区域划分的段落。

---BEGIN DOCUMENT---
# 王亚文讲解视频6(1)
大家好，我是讲解人王亚文。今天我要讲解的内容是智慧环卫环卫信息化建设引擎。在城市化进程加速的今天，环卫工作作为城市管理的重要组成部分，其效率与质量直接关系到城市的面貌。随着信息技术的飞速发展，智慧环卫应运而生，成为推动环卫行业转型升级，提升城市管理水平的强大引擎。通过作业云图，我们可以直观看到南北标段的作业区域、车辆分布以及道路保洁作业进度，不同的颜色代表不同的进度，绿色表示已完成作业，橙色表示正在作业中，灰色代表尚未作业。点击。某条道路，我们可以查看分时段作业趟数，点击右侧可以查看道路基本信息以及作业要求、当日额定趟数、完成套数以及覆盖率。点击作业车辆查看作业路线，系统对车辆进行自动识别，每5秒更新一次轨迹。车辆在作业过程中，系统会每3分钟进行一次抓拍。对拍到的图片会进行自动分析是否有空保或存在质量不达标的行为，比方说，当出现扫地机扫盘不落地，水车喷洒力度不够时，系统会显示异常，这时我们会提醒公司加以改正并进行补扫，进入页面选择日台账。可以查看两家公司每日的出车数据，也可以通过组织机构选择公司查看相应数据。以库蛙为例，可以看到该公司所有车辆的上班时间、下班时间、行驶里程、工出勤时长、工作时长、作业时长等数据，通过数据的形式可以直观了解。各公司车辆的每日的出勤以及工作时长是否达到要求，最后这些信息都能通过导入下载至电脑备份查看。以上是关于出车台账的介绍，感谢大家的聆听。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
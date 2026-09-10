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

Document: 公司资料.md [part 4]

Known glossary terms (extract relations ONLY between these):
  - 人工智能 — [concept] aliases=AI 技术领域，指模拟人类智能的技术
  - 道路保洁 — [concept] 业务领域，指道路清洁维护
  - 环卫超脑 — [product] aliases=环卫超脑V1.4,环卫超脑智慧平台,超脑平台 智慧环卫综合管理系统的品牌名称，用于道路清扫、收运等监管
  - 智能作业工牌 — [product] aliases=智能工牌 支持GPS/北斗定位、一键求救、跌倒报警、语音对讲等功能的工牌
  - 一线人员智能化考勤 — [product] 利用智能工牌与AI轨迹核验实现无感考勤的功能
  - 电动保洁车作业管理 — [product] 监控快速保洁车、三轮保洁车行驶轨迹与停留时长的管理功能
  - 收运作业智慧监管 — [product] 根据区域地理、车辆历史作业等数据通过AI算法完善环卫智能收运作业的监管系统
  - 环卫全作业精细化管理 — [concept] 将人员排班、车辆维保、日常油耗等作业环节进行精细化管理的系统方案
  - 公厕智慧监管 — [concept] 对公厕开放、保洁等作业进行智慧化监管的系统
  - 县域环卫大数据考核平台 — [product] 面向县域环卫综合保洁的考核平台，满足招标要求并支持数据接入
  - 智慧环卫人员定位终端解决方案 — [product] 面向环卫工人作业质量的精细化管理端到端解决方案
  - 道路清扫作业智慧监管系统 — [product] 对道路保洁作业进行全流程监管的智慧环卫系统
  - 保洁人员智慧监管系统 — [product] 实现对保洁人员到岗时间、在岗状态等管理的系统
  - 洒水车 — [concept] 用于道路洒水作业的车辆类型
  - 智慧环卫 — [concept] 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 作业质量 — [concept] 作业质量的监控指标
  - 轨迹 — [concept] 指车辆行驶的轨迹。
  - 环卫工人 — [concept] aliases=城市的美容师 从事城市清洁工作的工人，本片主要关注对象

---BEGIN DOCUMENT---
### 智慧环卫产品
上文：，提升管 - 保洁人员智慧监管系统 — 环卫超脑环卫工人保洁管理系统主要是实现对保洁人员的管理。系统可实现对保洁员到岗时间及时收集、随时抽查保洁员当前是否在岗等
政府监管端 (G端)（7 项）： - 道路清扫与洒水监管 — 环卫超脑通过人工智能大数据算法，自我学习、自动分析洒水车作业情况，可以统计出洒水车的工作时间及洒水道路的里程数，并以曲线 - 收运作业智慧监管 — 环卫超脑，完善解决环卫智能收运作业的智慧环卫管理系统，根据区域地理特性、环卫车辆历史作业、投放时段等各种数据，通过AI算 - 公厕智慧监管 — 公厕数量多、分布广、保洁人员是否按时开放公厕、是否按时保洁，只能靠“人盯人”式巡查和抽查考核等方式，费时费力，效果不明显 - 县域环卫大数据考核平台 — 本系统充分满足x县区环卫综合保洁招标文件中有关建设智慧环卫系统的要求，所搭建系统完全满足与市局系统的数据接入，系统具备环 - 面向环卫工人作业质量的精细化管理端到端解决方案 — 智慧环卫人员定位终端解决方案  一、背景 环卫作业一线人员分布广、数量多，传统排班管理效率低，管理考核只能依靠“人 - 道路清扫作业智慧监管系统 — 环卫超脑，智慧环卫综合管理系统通过互联网机制，对道路保洁作业进行全流程监管，让垃圾处理的成效直观展现在管理者面前，提升管 - 保洁人员智慧监管系统 — 环卫超脑环卫工人保洁管理系统主要是实现对保洁人员的管理。系统可实现对保洁员到岗时间及时收集、随时抽查保洁员当前是否在岗等
企业运营端 (B端)（3 项）： - 一线人员智能化考勤 — 一线人员智能化考勤：利用智能工牌与AI轨迹核验，保洁员在不在岗、有没有去指定区域一目了然，实现无感考勤，降低隐性人工成本 - 电动保洁车作业管理 — 电动保洁车作业管理：全面监控快速保洁车、三轮保洁车的行驶轨迹与停留时长，告别“盲目调度”，提升单车日常巡查效率。 电 - 环卫全作业精细化管理 — 环卫全作业精细化管理：将人员排班、车辆维保、日常油耗深度绑定。每天加了多少油、耗了多少油、车辆故障率如何，系统自动生成日
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: 公司资料.md [part 3]

Known glossary terms (extract relations ONLY between these):
  - 人工智能 — [concept] aliases=AI 技术领域，指模拟人类智能的技术
  - 道路保洁 — [concept] 业务领域，指道路清洁维护
  - 环卫超脑 — [product] aliases=环卫超脑V1.4,环卫超脑智慧平台,超脑平台 智慧环卫综合管理系统的品牌名称，用于道路清扫、收运等监管
  - 车载AI车载摄像头 — [product] 自动抓拍道路漏扫、垃圾满溢、违规驾驶行为并通过边缘计算上传异常的摄像头
  - 边缘计算 — [concept] 技术概念，指在靠近数据源处进行计算
  - 环卫全作业精细化管理 — [concept] 将人员排班、车辆维保、日常油耗等作业环节进行精细化管理的系统方案
  - 公厕智慧监管 — [concept] 对公厕开放、保洁等作业进行智慧化监管的系统
  - 环卫数字化 — [concept] 环卫管理从人工巡查和纸质报表向数字化管理转变的阶段
  - 县域环卫大数据考核平台 — [product] 面向县域环卫综合保洁的考核平台，满足招标要求并支持数据接入
  - 智慧环卫人员定位终端解决方案 — [product] 面向环卫工人作业质量的精细化管理端到端解决方案
  - 道路清扫作业智慧监管系统 — [product] 对道路保洁作业进行全流程监管的智慧环卫系统
  - 保洁人员智慧监管系统 — [product] 实现对保洁人员到岗时间、在岗状态等管理的系统
  - 摄像头 — [concept] 安装在车辆上用于采集图像数据的设备。
  - 智慧环卫 — [concept] 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 抓拍 — [concept] 实时视频功能的特点之一，用于视频抓拍了解情况
  - 作业质量 — [concept] 作业质量的监控指标
  - 环卫工人 — [concept] aliases=城市的美容师 从事城市清洁工作的工人，本片主要关注对象

---BEGIN DOCUMENT---
### 智慧环卫产品
上文：扫没扫干净、垃圾桶有没有满 - 降本增效  让运营由虚入实 — 我们不再满足于“他在那”，而是关心“他省了多少”。
精细化运营的核心在于对成本因子的毫秒级捕捉。
通过路径优化与异常油耗监 - 车载AI车载摄像头 — 车载AI车载摄像头：自动抓拍道路漏扫、垃圾满溢、违规驾驶行为，通过边缘计算直接将异常上传至系统后台。
返回上一步
### 智慧环卫产品
上文：径优化与异常油耗监 - 车载AI车载摄像头 — 车载AI车载摄像头：自动抓拍道路漏扫、垃圾满溢、违规驾驶行为，通过边缘计算直接将异常上传至系统后台。
返回上一步
- 环卫全作业精细化管理 — 环卫全作业精细化管理：将人员排班、车辆维保、日常油耗深度绑定。每天加了多少油、耗了多少油、车辆故障率如何，系统自动生成日 - 公厕智慧监管 — 公厕数量多、分布广、保洁人员是否按时开放公厕、是否按时保洁，只能靠“人盯人”式巡查和抽查考核等方式，费时费力，效果不明显 - 开启环卫数字化新阶段 — 告别“盲盒式”管理，开启环卫数字化新阶段 引言 过去，环卫管理往往依赖人工巡查和纸质报表，“车去哪了、人干没干 - 县域环卫大数据考核平台 — 本系统充分满足x县区环卫综合保洁招标文件中有关建设智慧环卫系统的要求，所搭建系统完全满足与市局系统的数据接入，系统具备环 - 全域城乡一体化收转运与考核方案 — 下沉市场/县域合作方案：针对农村及县域项目“点位分散、转运距离远”的特点，量身打造全域城乡一体化收转运与考核方案。
- 面向环卫工人作业质量的精细化管理端到端解决方案 — 智慧环卫人员定位终端解决方案  一、背景 环卫作业一线人员分布广、数量多，传统排班管理效率低，管理考核只能依靠“人 - 零投资“效益分享”降本增效合作方案 — 零投资“效益分享”降本路径：企业不出资，我们垫资建系统，用实打实省下来的油费、人工费和考核扣款共创利润。 返回上一步 - 道路清扫作业智慧监管系统 — 环卫超脑，智慧环卫综合管理系统通过互联网机制，对道路保洁作业进行全流程监管，让垃圾处理的成效直观展现在管理者面前，提升管 - 保洁人员智慧监管系统 — 环卫超脑环卫工人保洁管理系统主要是实现对保洁人员的管理。系统可实现对保洁员到岗时间及时收集、随时抽查保洁员当前是否在岗等
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
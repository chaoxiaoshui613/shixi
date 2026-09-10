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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 18]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 空中之翼 — [product] 合肥交警联合新空安打造的无人机应用
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 统一飞行控制 — [concept] 无人机飞行调度的中枢大脑
  - 统一数据管理 — [concept] 低空数据的处理与分发中枢
  - 统一智能分析 — [concept] 低空智能分析的核心引擎
  - 统一时空信息 — [concept] 平台空间数据支撑底座
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 机巢 — [concept] 机巢是无人机的停放和充电设施。
  - 国际先进技术应用推进中心合肥 — [concept] 合肥的国际先进技术应用推进中心，作为合作单位参与一网统飞平台项目。
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 城市级智能体 — [concept] 城市级别的智能化系统概念
  - 软件著作权 — [concept] 软件著作权，一种知识产权保护形式
  - 交通勘察 — [product] 新空安与合肥交警合作的交通勘察项目名称。
  - 合肥交警 — [concept] 合肥市的交警部门，作为合作单位参与交通勘察等项目。
  - 基于低空高精度技术的交通事故全景还原系统 — [product] 基于低空高精度技术还原交通事故全景的系统软件。
  - 合肥市公安局交警支队 — [concept] 合肥市公安局下属的交警支队，作为合作单位参与多个项目。
  - 无人机+高速管理 — [concept] 一种将无人机应用于高速管理的模式或场景。
  - 低空数字底座 — [concept] 由五大系统构建的低空数字化基础设施。
  - 事故处置 — [concept] 交管领域核心场景，指对交通事故的处置工作。
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。

---BEGIN DOCUMENT---
（文档开头）
上文：系统联动无人机快速抵达高速事故现场，空中勘察取证、动态目标追踪，辅助事故快处快撤。
成果与数据：2024年9月实战应用，缩短事故处置时间、降低二次事故风险。**
**项目名称：交通勘察
合作单位：合肥交警
项目背景/痛点：交通事故现场人工勘察丈量效率低、绘图不规范，易造成拥堵与二次事故。
解决方案概述：无人机空中勘察与事故全景还原（公司拥有“基于低空高精度技术的交通事故全景还原系统”软件著作权及相关发明专利），自动生成符合GA/T 49-2019标准的勘察图。
成果与数据：比例尺误差＜10cm，事故勘察由人工丈量升级为无人机自动化作业，效率与证据规范性显著提升。**
**1.2 标杆项目详情（★★★）**
表格：项目名称 需要的文字信息 合肥“空中之翼”机巢矩阵 项目名称：合肥“空中之翼”机巢矩阵
合作单位：合肥市公安局交警支队
项目背景/痛点：城区交管执法存在盲区，警力不足，巡检效率低。
解决方案概述：合肥交警联合新空安打造“空中之翼”机巢矩阵，网格化自动巡控、多机同屏轮巡、全天候执勤。
成果与数据：2025年4月建成；2025年12月升级为全国首个“无人机+高速管理”示范场景。 合肥交警“无人机+高速管理” 项目名称：合肥交警“无人机+高速管理”
合作单位：合肥市公安局交警支队
项目背景/痛点：高速公路巡检人力不足、事故处置慢、执法闭环缺失。
解决方案概述：全国率先打造“无人机+高速管理”超级场景，约每10公里布设机场、指挥端统一管理，覆盖道路设施/路面隐患巡检、事故处置、交通流量巡检、交通违法巡查。
成果与数据：2025年12月落地，为全国首个“无人机+高速管理”超级示范场景；公开报道已实现合肥绕城105公里高速全覆盖。 合肥“一网统飞”平台 项目名称：合肥“一网统飞”平台
合作单位：国际先进技术应用推进中心（合肥）
项目背景/痛点：政务飞行资源分散、重复采购、空域冲突、数据孤岛。
解决方案概述：全国率先落地政务融合“一网统飞”平台，实行统一建设、统一调度，“化零为整、一网管控”，以统一服务、统一智能分析、统一飞行控制、统一时空信息、统一数据管理五大系统构建低空数字底座。
成果与数据：2025年8月上线，打造全国低空政务飞行改革样板，实现从“单机作战”到“城市级智能体”的跨越。【飞行数据】累计飞行30493架次、飞行时长2544小时、飞行里程53849公里、业务数据量11TB、产出飞行成果2.2万个，为全国首个城市级平台（累计飞行超3万架次）。
**二、量化数据（★★★）**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 9]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 交通违法稽查 — [concept] 覆盖违停、压线、未礼让行人、未戴头盔等20+场景，自动完成合规取证与证据上传的稽查能力
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 宁波市海曙区基层治理 — [concept] 宁波市海曙区的基层治理案例。
  - 镇域基层治理 — [concept] 乡镇层面的基层治理概念
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 接警侦查系统 — [product] aliases=新空安接警侦查系统 新空安开发的用于接警和侦查的系统，联动无人机处理事故。
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 渔政执法 — [concept] 渔业行政管理执法，作为无人机应用场景。
  - 工业园区巡检 — [concept] 对工业园区进行无人机巡检的应用场景。
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 森林火灾智能巡检 — [concept] 利用无人机和AI进行森林火灾巡检。
  - 林地变化监测 — [concept] 监测林地变化情况，作为无人机应用场景。
  - 高速交警低空治理 — [product] 郴州高速警察使用新空安接警侦查系统处理事故的案例名称
  - 事故处置 — [concept] 交管领域核心场景，指对交通事故的处置工作。
  - 隐患排查 — [concept] 交管领域核心场景，指对交通安全隐患的排查工作。
  - 拥堵监测 — [concept] 交管领域核心场景，指对交通拥堵状况的监测工作。
  - 深圳环境水务集团 — [product] 深圳市的一家环境水务企业，案例名称。
  - 邯郸交警智能交通执法体系 — [product] 邯郸交警的智能交通执法体系案例。
  - 贵州黔东南林草局低空巡护 — [product] 贵州黔东南林草局的低空巡护案例。
  - 芜湖渔政执法信息化建设 — [product] 芜湖渔政执法信息化建设案例。
  - 长沙交管智慧执法 — [product] 长沙交管的智慧执法案例。
  - 上海嘉定工业园区巡检 — [product] 上海嘉定工业园区的巡检案例。
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 交通执法 — [concept] 交通领域的执法活动

---BEGIN DOCUMENT---
（文档开头）
上文：接警侦查系统联动无人机快速抵达高速事故现场，空中勘察取证、动态目标追踪，辅助事故快处快撤。
意义：高速交警低空治理实战落地，缩短事故处置时间、降低二次事故风险。
16 合肥“一网统飞”平台 全国低空政务飞行改革样板累计飞行30493架次、飞行时长2544小时、飞行里程53849公里、业务数据量11TB、产出飞行成果2.
2万个，为全国首个城市级平台。
17 深圳环境水务集团 无人机+AI技术赋能水务环保，提供覆盖大气、水体、森林等多要素的立体化监测能力 19 邯郸交警智能交通执法体系 新空安云警系统助力交通治理，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测 20 贵州黔东南林草局低空巡护 山林草原生态火情巡护，实现森林火灾智能巡检、林地变化监测、违法行为监查 21 芜湖渔政执法信息化建设 无人机+AI赋能渔政执法，提升水域巡查、非法捕捞监测效率 22 长沙交管智慧执法 新空安云警系统助力交通智慧执法，实现空地一体可视化指挥与交通违法精准取证 23 上海嘉定工业园区巡检 工业园区无人机巡检解决方案，提升园区安全管理与数字化治理水平 24 宁波市海曙区基层治理 无人机项目与镇域基层治理创新结合，用于巡查水域安全、山区状况及主干道通行
（文档开头）
上文：业园区无人机巡检解决方案，提升园区安全管理与数字化治理水平 24 宁波市海曙区基层治理 无人机项目与镇域基层治理创新结合，用于巡查水域安全、山区状况及主干道通行
**六、发展历程（完整版）**
*以下为2021年公司成立以来全部可查里程碑事件，按时间排序。*
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
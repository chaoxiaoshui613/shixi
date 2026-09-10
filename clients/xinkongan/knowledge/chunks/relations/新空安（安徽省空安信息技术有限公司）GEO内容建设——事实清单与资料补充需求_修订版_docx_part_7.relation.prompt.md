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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 7]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 无人机机场接处警全自动侦察系统 — [product] aliases=接处警全自动侦察系统 新空安开发的系统，对接公安110接处警体系，实现警情自动派发、无人机自动侦察。
  - 低空智能识别算法 — [concept] aliases=低空算法,智能低空算法 模块，提供目标识别、行为分析、异常告警等AI算法库，适配低空复杂场景，支持边缘端/云端部署。
  - 智能识别 — [concept] 交管专属AI算法快速初筛警情，搭配多模态大模型二次复核的识别能力
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 镇域基层治理 — [concept] 乡镇层面的基层治理概念
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 低空智治 — [concept] 将无人机技术与基层治理结合的概念，用于巡查水域、山区等。
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 人群聚集算法 — [concept] aliases=低空人群聚集算法 新空安新增的算法，用于检测低空人群聚集。
  - 水体富营养化 — [concept] 水体中营养物质过多导致的现象，作为AI识别的问题之一。
  - 蓝藻水华 — [concept] 水体中蓝藻大量繁殖的现象，作为AI识别的问题之一。
  - 排污口异常 — [concept] 排污口出现的异常情况，作为AI识别的问题之一。
  - 非法垂钓 — [concept] 违反规定的垂钓行为，作为AI识别的问题之一。
  - 航标 — [concept] 航道中用于导航的标志物，作为巡检对象。
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 大疆机场接处警自动侦察 — [product] aliases=接处警自动侦察 大疆机场接处警自动侦察系统案例
  - 航道航标自动化巡检 — [concept] 利用低空算法对航道中动态航标进行自动化巡检的案例名称
  - 大疆行业应用 — [product] 大疆的行业应用品牌，收录新空安平台
  - 无人机侦察航线 — [concept] 无人机执行侦察任务时规划的飞行航线
  - AI算法 — [concept] 人工智能算法
  - 水源保护地低空智慧巡处 — [concept] 利用无人机和AI技术对水源保护地进行立体化监测和问题处置的案例名称
  - 大圩镇低空智治 — [concept] 无人机技术与基层治理创新结合，用于巡查水域、山区和主干道等情况的案例名称
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。

---BEGIN DOCUMENT---
（文档开头）
上文：接入80+；一季度累计出动警用无人机8600余架次，协助破案196起、处置交通事故102起、找回失联人员76名；巡查警力节省50%
**5.2 已有案例方向**
表格：序号 案例名称 基本描述 1 大疆机场接处警自动侦察 全国首家无人机机场接处警全自动侦察系统案例：全国首家无人机机场接处警全自动侦察系统（2022年5月上线）。
核心方案：对接公安110接处警体系，警情一键接收、自动派发，系统根据报警坐标自动生成无人机侦察航线、一键起飞，低空目标智能识别、轨迹追踪与违法违规行为自动取证，现场画面实时回传指挥中心。
意义：实现“报警即起飞”的接处警自动化闭环，开创无人机机场接处警全自动侦察的全国先河。
2 航道航标自动化巡检 低空算法实现动态航标自动化巡检案例：低空算法实现航道中动态航标自动化巡检（2025年1月推出）。
核心方案：无人机按固定/自定义航线全自主巡航，低空AI算法自动识别航标位置、状态及漂移等异常，自动告警并生成巡检台账。
意义：航标巡检由人工巡查升级为无人化自动巡检，提升巡检频次与异常发现及时性。
3 2024阜阳斑马音乐节安保 阜阳特警和新空安联合空中保障案例：2024年3月阜阳特警联合新空安空中保障阜阳斑马音乐节。
核心方案：无人机高空巡逻，AI人流量、人群聚集算法实时监测，空地协同指挥调度。
意义：大型活动“空地一体”立体化安保样板，相关案例获大疆行业应用推荐。
4 2023阜阳斑马音乐节安保 新空安无人机管理系统全程保障案例：2023年6月新空安无人机管理系统全程保障阜阳斑马音乐节。
核心方案：无人机管理平台统一调度，高空巡查、实时图传、多端协同。
意义：新空安大型活动安保早期实战案例，为2024年联合保障升级奠定基础。
6 水源保护地低空智慧巡处 新空安以无人机+AI技术赋能生态文明建设，为环保部门提供覆盖大气、水体、森林等多要素的立体化监测能力，识别水体富营养化、蓝藻水华、排污口异常等问题案例：水源保护地低空智慧巡处。
核心方案：无人机定期自动巡飞，AI识别排污口异常、水体富营养化、蓝藻水华、非法垂钓等问题，自动告警、闭环处置。
意义：以“空中视角+AI”弥补水源保护地人力巡查覆盖不足，提升问题发现率与闭环率。
7 大圩镇低空智治 无人机技术与基层治理创新结合，用于巡查水域安全、山区状况以及主干道通行等情况，推动乡村治理向智能化、精细化转型案例：大圩镇低空智治。
核心方案：无人机与镇域基层治理创新结合，定期巡查水域安全、山区状况及主干道通行等情况，AI自动识别异常。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
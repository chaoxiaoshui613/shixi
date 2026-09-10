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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 31]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 镇域基层治理 — [concept] 乡镇层面的基层治理概念
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 巢湖 — [concept] 安徽省的湖泊，巡检对象
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 消防救援 — [concept] 行业应用场景，涵盖火情侦察和应急指挥。
  - 天罗系统 — [product] 河南周口市消防救援支队使用新空安布局大疆机场打造的系统名称
  - 低空智治 — [concept] 将无人机技术与基层治理结合的概念，用于巡查水域、山区等。
  - 数字乡村建设 — [concept] 利用无人机等低空数字化应用推动乡村转型的概念。
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 红外热成像 — [concept] 用于穿透烟雾定位火源的技术。
  - 水体富营养化 — [concept] 水体中营养物质过多导致的现象，作为AI识别的问题之一。
  - 蓝藻水华 — [concept] 水体中蓝藻大量繁殖的现象，作为AI识别的问题之一。
  - 排污口异常 — [concept] 排污口出现的异常情况，作为AI识别的问题之一。
  - 非法垂钓 — [concept] 违反规定的垂钓行为，作为AI识别的问题之一。
  - 生态环境检察取证 — [concept] aliases=蚌埠生态环境检察取证 无人机加AI为生态环境检察提供空中取证手段的案例名称
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 守护巢湖 — [product] 新空安与合肥消防合作的防汛/湿地巡检项目名称。
  - 大疆行业应用 — [product] 大疆的行业应用品牌，收录新空安平台
  - AI算法 — [concept] 人工智能算法
  - 大圩镇低空智治 — [concept] 无人机技术与基层治理创新结合，用于巡查水域、山区和主干道等情况的案例名称
  - 实战消防接警侦察 — [concept] 消防接警联动无人机机场进行火情侦察的案例名称
  - 数字乡村 — [concept] 利用数字化技术推动乡村治理和建设的模式
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 低空数字化应用场景 — [concept] 低空领域数字化技术的应用场景
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970

---BEGIN DOCUMENT---
（文档开头）
上文：识别排污口异常、水体富营养化、蓝藻水华、非法垂钓等问题，自动告警、闭环处置。意义：以“空中视角+AI”弥补水源保护地人力巡查覆盖不足，提升问题发现率与闭环率。。
序号为7；案例名称为大圩镇低空智治；基本描述为无人机技术与基层治理创新结合，用于巡查水域安全、山区状况以及主干道通行等情况，推动乡村治理向智能化、精细化转型案例：大圩镇低空智治。核心方案：无人机与镇域基层治理创新结合，定期巡查水域安全、山区状况及主干道通行等情况，AI自动识别异常。意义：科技赋能乡村治理向智能化、精细化转型的低空智治样板。。
序号为8；案例名称为小岗村“无人机+”数字乡村建设；基本描述为为小岗村乡镇综合安全治理带来低空数字化应用场景案例：小岗村探索“无人机+”数字乡村建设（2024年8月）。核心方案：为乡镇综合安全治理提供低空数字化应用，开展安全巡查、应急处置、宣传警示等。意义：“中国农村改革第一村”以“无人机+”推动传统乡村向数字乡村转型的示范。。
序号为9；案例名称为蚌埠生态环境检察取证；基本描述为无人机+AI为生态环境检察取证提供空中视角，支持排污监测、违建取证等场景案例：蚌埠生态环境检察取证。核心方案：无人机高空航拍结合AI识别，对排污、违建、破坏生态等行为进行空中取证，影像数据自动存档。意义：为生态环境检察监督提供高效空中取证手段。。
序号为10；案例名称为守护巢湖（防汛/湿地）；基本描述为新空安巢湖防汛案例获大疆行业应用推荐案例：新空安无人机管理平台携手大疆机场守护巢湖沿岸（防汛/湿地）。核心方案：大疆机场自动化巡检，汛期高频次监测水位变化、堤坝渗漏、滑坡隐患，AI算法自动分析影像并推送预警。意义：解决地面巡检力量不足，提高水域管理数字化科技化水平；2024年8月获大疆行业应用推荐。。
序号为11；案例名称为实战消防接警侦察；基本描述为河南周口市消防救援支队使用新空安布局大疆机场，打造天罗系统案例：2024年11月河南周口市消防救援支队使用新空安无人机管理平台布局大疆机场，打造“天罗系统”。核心方案：消防接警联动无人机机场，无人机快速飞抵现场侦察，红外热成像穿透烟雾精准定位火源位置与蔓延方向，实时图传辅助指挥决策。意义：消防接处警“空地一体”实战化应用，提升火情侦察与应急指挥效率。。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
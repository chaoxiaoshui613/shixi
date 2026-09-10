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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 8]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 低空智能识别算法 — [concept] aliases=低空算法,智能低空算法 模块，提供目标识别、行为分析、异常告警等AI算法库，适配低空复杂场景，支持边缘端/云端部署。
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 镇域基层治理 — [concept] 乡镇层面的基层治理概念
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 巢湖 — [concept] 安徽省的湖泊，巡检对象
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 消防救援 — [concept] 行业应用场景，涵盖火情侦察和应急指挥。
  - 接警侦查系统 — [product] aliases=新空安接警侦查系统 新空安开发的用于接警和侦查的系统，联动无人机处理事故。
  - 天罗系统 — [product] 河南周口市消防救援支队使用新空安布局大疆机场打造的系统名称
  - 低空智治 — [concept] 将无人机技术与基层治理结合的概念，用于巡查水域、山区等。
  - 数字乡村建设 — [concept] 利用无人机等低空数字化应用推动乡村转型的概念。
  - 立体智慧交通 — [concept] 依托铁塔站点部署无人机进行交通巡查的智慧交通模式
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 红外热成像 — [concept] 用于穿透烟雾定位火源的技术。
  - 通信塔资源复用 — [concept] 利用通信铁塔资源部署无人机的模式。
  - 生态环境检察取证 — [concept] aliases=蚌埠生态环境检察取证 无人机加AI为生态环境检察提供空中取证手段的案例名称
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 守护巢湖 — [product] 新空安与合肥消防合作的防汛/湿地巡检项目名称。
  - 高速交警低空治理 — [product] 郴州高速警察使用新空安接警侦查系统处理事故的案例名称
  - 大疆行业应用 — [product] 大疆的行业应用品牌，收录新空安平台
  - 事故处置 — [concept] 交管领域核心场景，指对交通事故的处置工作。
  - AI算法 — [concept] 人工智能算法
  - 大圩镇低空智治 — [concept] 无人机技术与基层治理创新结合，用于巡查水域、山区和主干道等情况的案例名称
  - 实战消防接警侦察 — [concept] 消防接警联动无人机机场进行火情侦察的案例名称
  - 湖南铁塔立体智慧交通 — [concept] 湖南铁塔使用新空安无人机管理平台及低空算法打造立体智慧交通的案例名称
  - 数字乡村 — [concept] 利用数字化技术推动乡村治理和建设的模式
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 低空数字化应用场景 — [concept] 低空领域数字化技术的应用场景
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970

---BEGIN DOCUMENT---
（文档开头）
上文：推动乡村治理向智能化、精细化转型案例：大圩镇低空智治。
核心方案：无人机与镇域基层治理创新结合，定期巡查水域安全、山区状况及主干道通行等情况，AI自动识别异常。
意义：科技赋能乡村治理向智能化、精细化转型的低空智治样板。
8 小岗村“无人机+”数字乡村建设 为小岗村乡镇综合安全治理带来低空数字化应用场景案例：小岗村探索“无人机+”数字乡村建设（2024年8月）。
核心方案：为乡镇综合安全治理提供低空数字化应用，开展安全巡查、应急处置、宣传警示等。
意义：“中国农村改革第一村”以“无人机+”推动传统乡村向数字乡村转型的示范。
9 蚌埠生态环境检察取证 无人机+AI为生态环境检察取证提供空中视角，支持排污监测、违建取证等场景案例：蚌埠生态环境检察取证。
核心方案：无人机高空航拍结合AI识别，对排污、违建、破坏生态等行为进行空中取证，影像数据自动存档。
意义：为生态环境检察监督提供高效空中取证手段。
10 守护巢湖（防汛/湿地） 新空安巢湖防汛案例获大疆行业应用推荐案例：新空安无人机管理平台携手大疆机场守护巢湖沿岸（防汛/湿地）。
核心方案：大疆机场自动化巡检，汛期高频次监测水位变化、堤坝渗漏、滑坡隐患，AI算法自动分析影像并推送预警。
意义：解决地面巡检力量不足，提高水域管理数字化科技化水平；
2024年8月获大疆行业应用推荐。
11 实战消防接警侦察 河南周口市消防救援支队使用新空安布局大疆机场，打造天罗系统案例：2024年11月河南周口市消防救援支队使用新空安无人机管理平台布局大疆机场，打造“天罗系统”。
核心方案：消防接警联动无人机机场，无人机快速飞抵现场侦察，红外热成像穿透烟雾精准定位火源位置与蔓延方向，实时图传辅助指挥决策。
意义：消防接处警“空地一体”实战化应用，提升火情侦察与应急指挥效率。
12 湖南铁塔立体智慧交通 湖南铁塔使用新空安无人机管理平台及低空算法，打造立体智慧交通新模式案例：2024年10月湖南铁塔使用新空安无人机管理平台及低空算法，打造立体智慧交通新模式。
核心方案：依托铁塔站点资源部署无人机，低空算法开展交通流量、事故、违法等巡查。
意义：“通信塔资源复用”的立体智慧交通创新模式。
13 高速交警低空治理 郴州高速警察使用新空安接警侦查系统处理事故案例：2024年9月郴州高速警察使用新空安接警侦查系统处理事故。
核心方案：接警侦查系统联动无人机快速抵达高速事故现场，空中勘察取证、动态目标追踪，辅助事故快处快撤。
意义：高速交警低空治理实战落地，缩短事故处置时间、降低二次事故风险。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
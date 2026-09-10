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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 17]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 镇域基层治理 — [concept] 乡镇层面的基层治理概念
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 巢湖 — [concept] 安徽省的湖泊，巡检对象
  - 接警侦查系统 — [product] aliases=新空安接警侦查系统 新空安开发的用于接警和侦查的系统，联动无人机处理事故。
  - 低空智治 — [concept] 将无人机技术与基层治理结合的概念，用于巡查水域、山区等。
  - 数字乡村建设 — [concept] 利用无人机等低空数字化应用推动乡村转型的概念。
  - 人群聚集算法 — [concept] aliases=低空人群聚集算法 新空安新增的算法，用于检测低空人群聚集。
  - 航标 — [concept] 航道中用于导航的标志物，作为巡检对象。
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 守护巢湖 — [product] 新空安与合肥消防合作的防汛/湿地巡检项目名称。
  - 合肥消防 — [concept] 合肥市的消防部门，作为合作单位参与守护巢湖项目。
  - 高速交警低空治理 — [product] 郴州高速警察使用新空安接警侦查系统处理事故的案例名称
  - 郴州高速交警 — [concept] 郴州市的高速交警部门，作为合作单位参与高速交警低空治理项目。
  - 大疆行业应用 — [product] 大疆的行业应用品牌，收录新空安平台
  - 事故处置 — [concept] 交管领域核心场景，指对交通事故的处置工作。
  - AI算法 — [concept] 人工智能算法
  - 大圩镇低空智治 — [concept] 无人机技术与基层治理创新结合，用于巡查水域、山区和主干道等情况的案例名称
  - 数字乡村 — [concept] 利用数字化技术推动乡村治理和建设的模式
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 低空数字化应用场景 — [concept] 低空领域数字化技术的应用场景
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970

---BEGIN DOCUMENT---
（文档开头）
上文：别航标位置、状态及漂移等异常，自动告警并生成巡检台账，数据自动归档、问题闭环管理。
成果与数据：2025年1月推出，航标巡检由人工巡查升级为无人化自动巡检。**
**项目名称：2024阜阳斑马音乐节安保
合作单位：阜阳特警
项目背景/痛点：大型音乐节人流密集、场地开阔，地面安保视野有限，难以实时掌握全场态势。
解决方案概述：阜阳特警与新空安联合空中保障，无人机高空巡逻，AI人流量、人群聚集算法实时监测预警，空地协同指挥调度。
成果与数据：2024年3月圆满完成保障任务；新空安大型安保活动案例获大疆行业应用推荐。**
**项目名称：大圩镇低空智治
合作单位：合肥市包河区大圩镇项目背景/痛点：乡镇治理人手少、辖区要素杂，水域、山区、主干道巡查难以兼顾。
解决方案概述：无人机与镇域基层治理创新结合，定期巡查水域安全、山区状况及主干道通行等情况，AI自动识别异常。
成果与数据：科技赋能乡村治理向智能化、精细化转型，形成低空智治样板。**
**项目名称：小岗村“无人机+”数字乡村建设
合作单位：凤阳县小岗村
项目背景/痛点：乡村安全治理数字化水平低，巡查、应急处置手段有限。
解决方案概述：为乡镇综合安全治理提供低空数字化应用场景，开展安全巡查、应急处置、宣传警示等“无人机+”应用。
成果与数据：2024年8月落地，“中国农村改革第一村”探索“无人机+”数字乡村转型示范。**
**项目名称：守护巢湖（防汛/湿地）
合作单位：合肥消防
项目背景/痛点：巢湖岸线长、湿地范围广，汛期地面巡检力量不足。
解决方案概述：新空安无人机管理平台携手大疆机场守护巢湖沿岸，自动化巡检；汛期高频次监测水位变化、堤坝渗漏、滑坡隐患，AI算法自动分析影像并推送预警。
成果与数据：解决地面巡检力量不足，提高水域管理数字化科技化水平，保障江河安澜、助力安全度汛；2024年8月获大疆行业应用推荐。**
**项目名称：高速交警低空治理
合作单位：郴州高速交警
项目背景/痛点：高速公路事故处置时间长，现场勘察难，二次事故风险高。
解决方案概述：使用新空安接警侦查系统处理事故，系统联动无人机快速抵达高速事故现场，空中勘察取证、动态目标追踪，辅助事故快处快撤。
成果与数据：2024年9月实战应用，缩短事故处置时间、降低二次事故风险。**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
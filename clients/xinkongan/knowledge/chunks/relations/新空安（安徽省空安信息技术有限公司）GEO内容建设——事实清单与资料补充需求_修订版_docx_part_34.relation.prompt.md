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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 34]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 低空智能识别算法 — [concept] aliases=低空算法,智能低空算法 模块，提供目标识别、行为分析、异常告警等AI算法库，适配低空复杂场景，支持边缘端/云端部署。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 反制设备 — [concept] 反制设备是用于反制无人机等目标的设备。
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 巢湖 — [concept] 安徽省的湖泊，巡检对象
  - 城市管理 — [concept] 行业应用场景，涵盖违建巡查和市容监控。
  - 无人机交通快处新模式 — [concept] 合肥交警联合新空安研发的无人机参与交通快速处置的新模式
  - 接警侦查系统 — [product] aliases=新空安接警侦查系统 新空安开发的用于接警和侦查的系统，联动无人机处理事故。
  - 立体智慧交通 — [concept] 依托铁塔站点部署无人机进行交通巡查的智慧交通模式
  - 人群聚集算法 — [concept] aliases=低空人群聚集算法 新空安新增的算法，用于检测低空人群聚集。
  - 低空车流量算法 — [concept] 新空安新增的算法，用于检测低空车流量。
  - 低空牛羊识别算法 — [concept] 新空安新增的算法，用于识别低空下的牛羊。
  - 交通事故检测算法 — [concept] 新空安新增的算法，用于检测交通事故。
  - 低空船舶识别算法 — [concept] 新空安新增的算法，用于识别低空下的船舶。
  - 低空安全帽巡查算法 — [concept] 新空安新增的算法，用于巡查安全帽佩戴情况。
  - 航点喊话功能 — [product] 新空安新增的功能，用于在航点进行喊话。
  - 低空水体物检测算法 — [concept] 新空安新增的算法，用于检测低空水体中的物体。
  - 低空违建对比检测算法 — [concept] 新空安新增的算法，用于对比检测低空违建。
  - 地面垃圾检测算法 — [concept] aliases=垃圾检测算法 新空安新增的算法，用于检测地面垃圾。
  - 合肥市低空经济产业重点企业 — [concept] 合肥市认定的低空经济产业重点企业称号
  - 合肥交警 — [concept] 合肥市的交警部门，作为合作单位参与交通勘察等项目。
  - 大疆行业应用 — [product] 大疆的行业应用品牌，收录新空安平台
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 低空数字化应用场景 — [concept] 低空领域数字化技术的应用场景

---BEGIN DOCUMENT---
（文档开头）
上文：流量算法。
时间为2024年3月；事件为太和县联合新空安开辟智慧城市管理新模式。
时间为2024年3月；事件为阜阳启用首台无人机机场，以智慧化建设赋能城市管理。
时间为2024年3月；事件为阜阳特警和新空安联合空中保障2024阜阳斑马音乐节。
时间为2024年3月；事件为汉中油菜花节保障。
时间为2024年4月；事件为新增低空车流量算法。
时间为2024年5月；事件为入选合肥市低空经济产业重点企业。
时间为2024年5月；事件为参展2024第八届世界无人机大会暨国际低空经济与无人系统博览会。
时间为2024年5月；事件为新增低空牛羊识别算法。
时间为2024年6月；事件为长春市各部局调研团考察新空安。
时间为2024年6月；事件为新增低空算法：车速检测。
时间为2024年6月；事件为新空安在政务综合飞行中的案例获得大疆行业应用推荐。
时间为2024年7月；事件为央视报道合肥交警和新空安研发的无人机交通快处新模式。
时间为2024年7月；事件为吴江经济技术开发区调研新空安低空应用场景。
时间为2024年7月；事件为新增交通事故检测算法。
时间为2024年7月；事件为合肥市应急协会“道路桥梁灾害预警研讨”在新空安成功举行。
时间为2024年8月；事件为新增低空人群聚集算法。
时间为2024年8月；事件为新增低空船舶识别算法。
时间为2024年8月；事件为新空安的巢湖防汛案例获得大疆行业应用推荐。
时间为2024年8月；事件为新空安为小岗村乡镇综合安全治理带来低空数字化应用场景。
时间为2024年9月；事件为惠州市发展和改革局调研新空安。
时间为2024年9月；事件为新空安无人机管理平台融合反制设备，一套系统融合“矛”与“盾”。
时间为2024年9月；事件为铜川市耀州区林业局使用新空安无人机管理系统实现林场全覆盖常态化巡查。
时间为2024年9月；事件为新增低空安全帽巡查算法。
时间为2024年9月；事件为新空安无人机管理平台在大型安保活动的案例获得大疆行业应用推荐。
时间为2024年9月；事件为新增航点喊话功能。
时间为2024年9月；事件为郴州高速警察使用新空安接警侦查系统处理事故。
时间为2024年10月；事件为新增低空水体物检测算法。
时间为2024年10月；事件为新增低空违建对比检测算法。
时间为2024年10月；事件为新增地面垃圾检测算法。
时间为2024年10月；事件为湖南铁塔使用新空安无人机管理平台及低空算法，打造立体智慧交通新模式。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
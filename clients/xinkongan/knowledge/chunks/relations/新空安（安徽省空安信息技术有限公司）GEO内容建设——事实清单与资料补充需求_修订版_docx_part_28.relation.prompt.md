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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 28]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 电子沙盘 — [concept] 电子沙盘是一种数字化的沙盘工具，用于态势展示和指挥。
  - 国际先进技术应用推进中心合肥 — [concept] 合肥的国际先进技术应用推进中心，作为合作单位参与一网统飞平台项目。
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 城市级智能体 — [concept] 城市级别的智能化系统概念
  - 无人机交通快处新模式 — [concept] 合肥交警联合新空安研发的无人机参与交通快速处置的新模式
  - 一平台三中心 — [concept] 浙江衢州市某县构建的综合体系，包含一个平台和三个中心
  - 浙里快处 — [product] 浙江省的快速处置应用，用于交通事故等快速处理
  - 快勘 — [product] 快速勘查应用，用于现场勘查
  - 空地一体化智慧飞治体系 — [concept] 上海市某区打造的低空治理体系，结合无人机机场、集群、5G与AI算法
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 合肥交警 — [concept] 合肥市的交警部门，作为合作单位参与交通勘察等项目。
  - 5G — [acronym] 第五代移动通信技术
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。

---BEGIN DOCUMENT---
（文档开头）
上文：锁定目标制作抓捕预案；电子沙盘现场态势实时变化、科学动态指挥；预案调整实时下发；多端实时呈现与共享。
项目为价值主张；内容为助力行动协同高效，筑起空中护林长城。
表格8：
列包括：项目、内容。
项目为时间；内容为2024年7月央视报道。
项目为核心方案；内容为合肥交警联合新空安研发无人机交通快处新模式。
项目为意义；内容为开创无人机参与交通快速处置的全国标杆。
表格9：
列包括：项目、内容。
项目为合作单位；内容为合肥市（依托国际先进技术应用推进中心（合肥））。
项目为核心方案；内容为创新打造合肥市低空政务“一网统飞”平台，实行统一建设、统一调度，“化零为整、一网管控”，畅通政务飞行“堵点”。
项目为建设目标；内容为实现低空经济与城市治理的有效结合，从“单机作战”到“城市级智能体”，以“一网统飞”重构空域管理新模式。
项目为成果数据；内容为全国首个城市级平台：累计飞行30493架次、飞行时长2544小时、飞行里程53849公里、业务数据量11TB、产出飞行成果2.2万个。
表格10：
列包括：项目、内容。
项目为合作单位；内容为浙江省衢州市某县（紧贴公安、应急、环保等一线部门需求）。
项目为核心方案；内容为构建“一平台三中心”综合体系，硬件部署初步实现县域约90%低空覆盖；实现首个无人机+浙里快处、快勘应用落地。
项目为核心能力；内容为低空赋能智慧城市场景，以精准招育、场景开放、产业基金等多元手段培育完整低空经济产业生态。
项目为成果数据；内容为机场设备接入40+，县域范围覆盖90%；财损事故现场处置效率提升20%；隐蔽性违法行为发现率提高40%以上；日均减少警力投入10人次以上。
表格11：
列包括：项目、内容。
项目为合作单位；内容为上海市某区。
项目为核心方案；内容为打造空地一体化智慧飞治体系，依托无人机机场、无人机集群、5G与AI算法，实现辖区全域全天候智能巡检。
项目为核心能力；内容为自动识别违建、垃圾偷倒、河道污染、消防隐患等各类问题，联动消防、网格人员快速处置。
项目为成果数据；内容为区域覆盖72平方公里；巡查效率10倍于人工；问题处置时效大幅提升，水域、消防安全治理成效突出；成为上海低空治理标杆范例。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
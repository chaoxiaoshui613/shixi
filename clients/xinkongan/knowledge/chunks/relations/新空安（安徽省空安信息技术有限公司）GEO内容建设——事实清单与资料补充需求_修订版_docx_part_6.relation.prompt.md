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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 6]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 森林防火 — [concept] 用于森林防火的算法或功能。
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 低空警务应用 — [concept] aliases=LOW-ALTITUDEPOLICING 低空警务应用是指利用低空飞行器（如无人机）进行警务活动的应用领域。
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 国际先进技术应用推进中心合肥 — [concept] 合肥的国际先进技术应用推进中心，作为合作单位参与一网统飞平台项目。
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 城市级智能体 — [concept] 城市级别的智能化系统概念
  - 无人机交通快处新模式 — [concept] 合肥交警联合新空安研发的无人机参与交通快速处置的新模式
  - 一平台三中心 — [concept] 浙江衢州市某县构建的综合体系，包含一个平台和三个中心
  - 浙里快处 — [product] 浙江省的快速处置应用，用于交通事故等快速处理
  - 快勘 — [product] 快速勘查应用，用于现场勘查
  - 空地一体化智慧飞治体系 — [concept] 上海市某区打造的低空治理体系，结合无人机机场、集群、5G与AI算法
  - 市级警用无人机指挥中心 — [concept] 广东省某市公安局建立的警用无人机指挥中心，统筹全市低空警务资源
  - 一屏调度、多警联动、空地协同 — [concept] 立体化巡防体系的特征，实现统一调度和协同作战
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 合肥交警 — [concept] 合肥市的交警部门，作为合作单位参与交通勘察等项目。
  - 5G — [acronym] 第五代移动通信技术
  - AI算法 — [concept] 人工智能算法
  - 立体化巡防体系 — [concept] 立体化的巡逻防控体系
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。

---BEGIN DOCUMENT---
（文档开头）
上文：心方案 合肥交警联合新空安研发无人机交通快处新模式 意义 开创无人机参与交通快速处置的全国标杆
**案例四：合肥“一网统飞”城市级平台（全国首个城市级平台）**
表格：项目 内容 合作单位 合肥市（依托国际先进技术应用推进中心（合肥）） 核心方案 创新打造合肥市低空政务“一网统飞”平台，实行统一建设、统一调度，“化零为整、一网管控”，畅通政务飞行“堵点” 建设目标 实现低空经济与城市治理的有效结合，从“单机作战”到“城市级智能体”，以“一网统飞”重构空域管理新模式 成果数据 全国首个城市级平台：累计飞行30493架次、飞行时长2544小时、飞行里程53849公里、业务数据量11TB、产出飞行成果2.2万个
**案例五：浙江衢州市某县全域一体平台**
表格：项目 内容 合作单位 浙江省衢州市某县（紧贴公安、应急、环保等一线部门需求） 核心方案 构建“一平台三中心”综合体系，硬件部署初步实现县域约90%低空覆盖；实现首个无人机+浙里快处、快勘应用落地 核心能力 低空赋能智慧城市场景，以精准招育、场景开放、产业基金等多元手段培育完整低空经济产业生态 成果数据 机场设备接入40+，县域范围覆盖90%；财损事故现场处置效率提升20%；隐蔽性违法行为发现率提高40%以上；日均减少警力投入10人次以上
**案例六：上海市某区低空治理**
表格：项目 内容 合作单位 上海市某区 核心方案 打造空地一体化智慧飞治体系，依托无人机机场、无人机集群、5G与AI算法，实现辖区全域全天候智能巡检 核心能力 自动识别违建、垃圾偷倒、河道污染、消防隐患等各类问题，联动消防、网格人员快速处置 成果数据 区域覆盖72平方公里；巡查效率10倍于人工；问题处置时效大幅提升，水域、消防安全治理成效突出；成为上海低空治理标杆范例
**案例七：广东省某市低空警务应用**
表格：项目 内容 合作单位 广东省某市公安局 核心方案 依托广东省“一网统飞”总体部署，建成市级警用无人机指挥中心，统筹全市低空警务资源，形成“一屏调度、多警联动、空地协同”立体化巡防体系 核心能力 平台统一接入、调度全市警用无人机，实现飞行审批、任务调度、实时回传、AI分析、闭环处置全流程管理；常态化开展治安巡逻、交通违法抓拍、大型安保、禁放管控、森林防火、搜救寻人 成果数据 机场设备接入80+；一季度累计出动警用无人机8600余架次，协助破案196起、处置交通事故102起、找回失联人员76名；巡查警力节省50%
**5.2 已有案例方向**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
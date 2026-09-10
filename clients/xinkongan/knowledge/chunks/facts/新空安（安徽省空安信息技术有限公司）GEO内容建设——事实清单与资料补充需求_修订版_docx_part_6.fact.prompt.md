You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

Use these predicate types:
- has_attribute   — 具有静态属性、指标或描述
- has_event       — 发生带时间锚点的事件或状态变化
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like. The only exception is has_event: its object is a concise event name and the pipeline will materialize an event node after validating the evidence.
3. Choose the representation that matches the assertion, not the document title or domain:
   - has_event: a real action, state transition, achievement, release, approval, failure, or other occurrence with an explicit temporal anchor. The object is the short event name WITHOUT the date; the context must retain the exact date/period and event wording.
   - has_attribute: a static property, metric, literal value, description, contact detail, or other fact that should remain attached to the subject rather than becoming a node.
   - Other predicates: a supported semantic relation. Do not select part_of, depends_on, uses, or has_capability merely because entities occur in the same dated list or table row.
   - Record metadata alone (certificate number, patent number, application/issue/expiry date, model number, report field) is not an event. Keep it as has_attribute evidence unless the source explicitly states a real change or achievement.
4. confidence: high = explicitly stated, medium = clearly implied, low = inferred
5. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
6. Use has_contact only for a real public contact endpoint: a phone, email, website, or similar reachable entry paired with a contact label such as phone, hotline, email, website, or customer service. Keep the label and exact value together as the object; contact endpoints may become entities. A generic 'label: value' pattern is not contact. Dates, people, certificate/patent/report numbers, model numbers, addresses in records, and arbitrary table fields must never use has_contact.
   Only a real explicit public contact endpoint may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities. A dated achievement is still allowed as has_event; the metric belongs in that event's evidence.
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
7. Only extract facts with clear supporting text — don't invent
8. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "has_event|has_attribute|provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "event|attribute|capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 6]

Known glossary terms (reference these as subjects):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 等保三级 — [concept] 信息安全等级保护三级认证。
  - 低空智能识别算法 — [concept] aliases=低空算法,智能低空算法 模块，提供目标识别、行为分析、异常告警等AI算法库，适配低空复杂场景，支持边缘端/云端部署。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 目标检测 — [concept] AI算法模块，用于识别目标。
  - 行为分析 — [concept] AI算法模块，用于分析行为。
  - 一网多用 — [concept] 一种多部门共享资源和服务的模式，实现跨部门信息互联互通。
  - 一飞多用 — [concept] 在一次飞行任务中划分不同航段，配置不同算法，实现多种数据采集。
  - 一机多用 — [concept] 同一机场在不同时间段执行多种任务，提高设备使用效能。
  - 森林防火 — [concept] 用于森林防火的算法或功能。
  - 智能识别 — [concept] 交管专属AI算法快速初筛警情，搭配多模态大模型二次复核的识别能力
  - AIAgent低空智能助手 — [product] aliases=AIAgent,AIAgentAssistant,低空智能Agent助手,智能Agent 基于大模型的智能对话助手，支持自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成。
  - 飞轮效应 — [concept] 算法精度随实战数据持续迭代优化，形成越用越准的良性循环效应
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 统一飞行控制 — [concept] 无人机飞行调度的中枢大脑
  - 统一数据管理 — [concept] 低空数据的处理与分发中枢
  - 统一智能分析 — [concept] 低空智能分析的核心引擎
  - 统一时空信息 — [concept] 平台空间数据支撑底座
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 分级权限 — [concept] 分级权限是指按级别划分的访问权限。
  - 数据隔离 — [concept] 数据隔离是指将不同数据隔离开来，保证安全。
  - 电子沙盘 — [concept] 电子沙盘是一种数字化的沙盘工具，用于态势展示和指挥。
  - 反制设备 — [concept] 反制设备是用于反制无人机等目标的设备。
  - GNSS诱骗 — [concept] aliases=GNSS欺骗 一种通过伪造卫星信号干扰无人机导航的反制技术。
  - 定向打击 — [concept] 针对特定目标进行精确反制的处置模式。
  - 宽频打击 — [concept] 在指定频段范围内进行干扰的反制模式。
  - 双网双平台 — [concept] 公安网与移动警务网双网络双平台的架构，实现安全合规与业务协同。
  - 伊春森工 — [concept] 伊春森工集团，森林防火应用案例中的主体
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 新空安智能巡检平台 — [product] aliases=新空安智能巡检系统 新空安公司提供的智能巡检平台，用于无人机巡检任务
  - 国际先进技术应用推进中心合肥 — [concept] 合肥的国际先进技术应用推进中心，作为合作单位参与一网统飞平台项目。
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 城市级智能体 — [concept] 城市级别的智能化系统概念
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 多元共享 — [concept] 平台功能概念，指多源共享
  - 大模型 — [concept] 平台核心能力之一
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 视频专网 — [concept] 网络环境类型
  - 智能接警侦察 — [concept] 模块，实现警情一键接收、自动派发与闭环处置，低空目标智能识别与轨迹追踪，适配公安110接警体系。
  - 低空智能巡检作业 — [concept] 模块，支持固定/自定义航线全自主巡检，异常自动识别与告警，7×24小时不间断巡检。
  - 多部门协同指挥 — [concept] 模块，实现跨警种跨部门资源统一调度、实时态势共享与多端协同指挥。
  - 二三维空间数字建模 — [concept] 模块，利用低空航测数据自动处理生成高精度二三维模型，支持倾斜摄影/LiDAR多源融合。
  - 多网段安全适配 — [concept] 模块，支持跨网段跨网络部署，适配公安双网双平台架构，符合公安等保三级要求。
  - 低空侦测反制设备融合 — [concept] aliases=低空侦测反制融合 模块，实现空域侦测、反制设备联动，黑飞目标自动识别与反制，多厂商多类型设备统一接入、统一管控。
  - 多端设备统一接入管理 — [concept] 模块，支持多品牌多机型无人机、地面终端统一接入，兼容大疆主流机型，设备全生命周期管理。
  - 原生共享底座 — [concept] 模块，提供统一用户权限、组织架构、数据字典、流程引擎底座，云原生架构，多租户，支持区县到省市规模部署。
  - 公安警务 — [concept] 行业应用场景，涵盖治安巡逻、接警侦查、联合抓捕、大型活动安保。
  - 交通管理 — [concept] 行业应用场景，涵盖违法巡查、事故勘查、拥堵监测、高速公路巡检。
  - 消防救援 — [concept] 行业应用场景，涵盖火情侦察和应急指挥。
  - 应急管理 — [concept] 行业应用场景，涵盖突发事件处置和灾害评估。
  - 水利水务 — [concept] 行业应用场景，涵盖河道巡查、水利监测、堤坝监测。
  - 生态环保 — [concept] 行业应用场景，涵盖排污监测和空气质量检测。
  - 城市管理 — [concept] 行业应用场景，涵盖违建巡查和市容监控。
  - 林业巡护 — [concept] 行业应用场景，涵盖森林防火和资源巡查。
  - 无人机交通快处新模式 — [concept] 合肥交警联合新空安研发的无人机参与交通快速处置的新模式
  - 一平台三中心 — [concept] 浙江衢州市某县构建的综合体系，包含一个平台和三个中心
  - 浙里快处 — [product] 浙江省的快速处置应用，用于交通事故等快速处理
  - 快勘 — [product] 快速勘查应用，用于现场勘查
  - 空地一体化智慧飞治体系 — [concept] 上海市某区打造的低空治理体系，结合无人机机场、集群、5G与AI算法
  - 市级警用无人机指挥中心 — [concept] 广东省某市公安局建立的警用无人机指挥中心，统筹全市低空警务资源
  - 一屏调度、多警联动、空地协同 — [concept] 立体化巡防体系的特征，实现统一调度和协同作战
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 红外热成像 — [concept] 用于穿透烟雾定位火源的技术。
  - 合肥交警 — [concept] 合肥市的交警部门，作为合作单位参与交通勘察等项目。
  - 低空数字底座 — [concept] 由五大系统构建的低空数字化基础设施。
  - 公安等保三级 — [concept] 公安信息安全等级保护三级要求，多网段安全适配模块符合该要求。
  - 拥堵监测 — [concept] 交管领域核心场景，指对交通拥堵状况的监测工作。
  - 黑飞目标 — [concept] 低空安全领域概念，指未经许可的无人机飞行目标，需要自动识别与反制。
  - 接处警系统 — [concept] 用于接收和处理警情的系统
  - 无人机侦察航线 — [concept] 无人机执行侦察任务时规划的飞行航线
  - 5G — [acronym] 第五代移动通信技术
  - AI算法 — [concept] 人工智能算法
  - 立体化巡防体系 — [concept] 立体化的巡逻防控体系
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 带岭林业局公司 (primary) — [concept] 伊春森工下属的林业局公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
上文：为打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法在实战中持续学习、自主优化，形成“越用越准”的飞轮效应，适配各类复杂低空实战场景。
表格4：
列包括：模块名称、核心功能、技术亮点。
模块名称为智能接警侦察；核心功能为警情一键接收、自动派发与闭环处置；低空目标智能识别与轨迹追踪；技术亮点为适配公安110接警体系，警情与低空任务自动联动。
模块名称为低空智能巡检作业；核心功能为固定/自定义航线全自主巡检；异常自动识别与告警；技术亮点为7×24小时不间断巡检，多机型统一调度。
模块名称为多部门协同指挥；核心功能为跨警种跨部门资源统一调度；实时态势共享与多端协同；技术亮点为打破部门数据壁垒，多端同步指挥。
模块名称为二三维空间数字建模；核心功能为低空航测数据自动处理生成高精度二三维模型；技术亮点为倾斜摄影/LiDAR多源融合，厘米级精度。
模块名称为智能低空算法；核心功能为目标识别、行为分析、异常告警等AI算法库；技术亮点为适配低空复杂场景，支持边缘端/云端部署。
模块名称为多网段安全适配；核心功能为跨网段跨网络部署；适配公安双网双平台架构；技术亮点为独创跨网数据安全交换技术，符合公安等保三级要求。
模块名称为低空侦测反制设备融合；核心功能为空域侦测、反制设备联动，黑飞目标自动识别与反制；技术亮点为多厂商多类型设备统一接入、统一管控。
模块名称为低空智能Agent助手；核心功能为基于大模型的智能对话助手，支持业务咨询、任务规划；技术亮点为深度适配低空警务、交管业务场景。
模块名称为多端设备统一接入管理；核心功能为多品牌多机型无人机、地面终端统一接入；技术亮点为兼容大疆主流机型，设备全生命周期管理。
模块名称为原生共享底座；核心功能为统一用户权限、组织架构、数据字典、流程引擎底座；技术亮点为云原生架构，多租户，支持区县到省市规模部署。
模块名称为低空侦测反制融合；核心功能为空域侦测、反制设备联动，黑飞目标自动识别与反制；构建探测-识别-评估-处置-存证全链路可视化防控体系；技术亮点为多厂商多类型设备统一接入、统一管控；支持白名单自动放行、黑名单分级响应、定向打击/宽频打击/GNSS诱骗等多种处置模式。
表格5：
列包括：行业领域、核心场景、技术支撑。
行业领域为一网统飞（政务低空治理）；核心场景为政府主导的统一化、智能化无人机管理体系；跨部门政务飞行统一建设、统一调度，“化零为整、一网管控”；一网多用、一机多用、一飞多用、多元共享；城市精细化治理低空数字底座；技术支撑为统一服务/统一智能分析/统一飞行控制/统一时空信息/统一数据管理五大系统；适配政务外网、视频专网、系统内网多网络环境，分级权限与数据隔离；60+低空智能场景方案、100+小类AI算法与30+定制化场景算法。
行业领域为公安警务；核心场景为治安巡逻、接警侦查、联合抓捕、大型活动安保；技术支撑为高空视角、红外热成像、AI人员识别。
行业领域为交通管理；核心场景为违法巡查、事故勘查、拥堵监测、高速公路巡检；技术支撑为AI违停识别、动态目标追踪、车速检测。
行业领域为消防救援；核心场景为火情侦察、应急指挥；技术支撑为热成像、自动航线、实时图传。
行业领域为应急管理；核心场景为突发事件处置、灾害评估；技术支撑为快速响应、三维建模。
行业领域为水利水务；核心场景为河道巡查、水利监测、堤坝监测；技术支撑为定期巡检、数据上报。
行业领域为生态环保；核心场景为排污监测、空气质量检测；技术支撑为多光谱感知、数据自动上报。
行业领域为城市管理；核心场景为违建巡查、市容监控；技术支撑为自动识别、取证存档。
行业领域为林业巡护；核心场景为森林防火、资源巡查；技术支撑为烟雾识别、火点检测。
表格6：
列包括：项目、内容。
项目为合作单位；内容为杭州市萧山区。
项目为核心方案；内容为引入大疆机场和新空安无人机管理平台。
项目为建设目标；内容为探索城市管理新方式，跨多职能部门综合联动。
项目为核心能力；内容为融合接处警系统，自动根据报警坐标生成无人机侦察航线，一键起飞，利用空中优势快速展开现场侦察，给指挥中心和地面人员同步现场画面，快速展开部署预案，空地多部门协同。
表格7：
列包括：项目、内容。
项目为合作单位；内容为伊春森工带岭林业局。
项目为部署规模；内容为9台大疆机场及新空安智能巡检平台。
项目为核心能力；内容为无人机空中隐蔽侦查；锁定目标制作抓捕预案；电子沙盘现场态势实时变化、科学动态指挥；预案调整实时下发；多端实时呈现与共享。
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
表格12：
列包括：项目、内容。
项目为合作单位；内容为广东省某市公安局。
项目为核心方案；内容为依托广东省“一网统飞”总体部署，建成市级警用无人机指挥中心，统筹全市低空警务资源，形成“一屏调度、多警联动、空地协同”立体化巡防体系。
项目为核心能力；内容为平台统一接入、调度全市警用无人机，实现飞行审批、任务调度、实时回传、AI分析、闭环处置全流程管理；常态化开展治安巡逻、交通违法抓拍、大型安保、禁放管控、森林防火、搜救寻人。
项目为成果数据；内容为机场设备接入80+；一季度累计出动警用无人机8600余架次，协助破案196起、处置交通事故102起、找回失联人员76名；巡查警力节省50%。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
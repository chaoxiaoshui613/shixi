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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 2]

Known glossary terms (reference these as subjects):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 无人机机场接处警全自动侦察系统 — [product] aliases=接处警全自动侦察系统 新空安开发的系统，对接公安110接处警体系，实现警情自动派发、无人机自动侦察。
  - 低空智能识别算法 — [concept] aliases=低空算法,智能低空算法 模块，提供目标识别、行为分析、异常告警等AI算法库，适配低空复杂场景，支持边缘端/云端部署。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 森林防火 — [concept] 用于森林防火的算法或功能。
  - 智能识别 — [concept] 交管专属AI算法快速初筛警情，搭配多模态大模型二次复核的识别能力
  - 交通违法稽查 — [concept] 覆盖违停、压线、未礼让行人、未戴头盔等20+场景，自动完成合规取证与证据上传的稽查能力
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 低空警务应用 — [concept] aliases=LOW-ALTITUDEPOLICING 低空警务应用是指利用低空飞行器（如无人机）进行警务活动的应用领域。
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 宁波市海曙区基层治理 — [concept] 宁波市海曙区的基层治理案例。
  - 镇域基层治理 — [concept] 乡镇层面的基层治理概念
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 巢湖 — [concept] 安徽省的湖泊，巡检对象
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 消防救援 — [concept] 行业应用场景，涵盖火情侦察和应急指挥。
  - 市级警用无人机指挥中心 — [concept] 广东省某市公安局建立的警用无人机指挥中心，统筹全市低空警务资源
  - 一屏调度、多警联动、空地协同 — [concept] 立体化巡防体系的特征，实现统一调度和协同作战
  - 接警侦查系统 — [product] aliases=新空安接警侦查系统 新空安开发的用于接警和侦查的系统，联动无人机处理事故。
  - 天罗系统 — [product] 河南周口市消防救援支队使用新空安布局大疆机场打造的系统名称
  - 低空智治 — [concept] 将无人机技术与基层治理结合的概念，用于巡查水域、山区等。
  - 数字乡村建设 — [concept] 利用无人机等低空数字化应用推动乡村转型的概念。
  - 立体智慧交通 — [concept] 依托铁塔站点部署无人机进行交通巡查的智慧交通模式
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 红外热成像 — [concept] 用于穿透烟雾定位火源的技术。
  - 人群聚集算法 — [concept] aliases=低空人群聚集算法 新空安新增的算法，用于检测低空人群聚集。
  - 水体富营养化 — [concept] 水体中营养物质过多导致的现象，作为AI识别的问题之一。
  - 蓝藻水华 — [concept] 水体中蓝藻大量繁殖的现象，作为AI识别的问题之一。
  - 排污口异常 — [concept] 排污口出现的异常情况，作为AI识别的问题之一。
  - 非法垂钓 — [concept] 违反规定的垂钓行为，作为AI识别的问题之一。
  - 航标 — [concept] 航道中用于导航的标志物，作为巡检对象。
  - 通信塔资源复用 — [concept] 利用通信铁塔资源部署无人机的模式。
  - 生态环境检察取证 — [concept] aliases=蚌埠生态环境检察取证 无人机加AI为生态环境检察提供空中取证手段的案例名称
  - 渔政执法 — [concept] 渔业行政管理执法，作为无人机应用场景。
  - 工业园区巡检 — [concept] 对工业园区进行无人机巡检的应用场景。
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 森林火灾智能巡检 — [concept] 利用无人机和AI进行森林火灾巡检。
  - 林地变化监测 — [concept] 监测林地变化情况，作为无人机应用场景。
  - 大疆机场接处警自动侦察 — [product] aliases=接处警自动侦察 大疆机场接处警自动侦察系统案例
  - 航道航标自动化巡检 — [concept] 利用低空算法对航道中动态航标进行自动化巡检的案例名称
  - 守护巢湖 — [product] 新空安与合肥消防合作的防汛/湿地巡检项目名称。
  - 高速交警低空治理 — [product] 郴州高速警察使用新空安接警侦查系统处理事故的案例名称
  - 大疆行业应用 — [product] 大疆的行业应用品牌，收录新空安平台
  - 事故处置 — [concept] 交管领域核心场景，指对交通事故的处置工作。
  - 隐患排查 — [concept] 交管领域核心场景，指对交通安全隐患的排查工作。
  - 拥堵监测 — [concept] 交管领域核心场景，指对交通拥堵状况的监测工作。
  - 无人机侦察航线 — [concept] 无人机执行侦察任务时规划的飞行航线
  - AI算法 — [concept] 人工智能算法
  - 立体化巡防体系 — [concept] 立体化的巡逻防控体系
  - 水源保护地低空智慧巡处 — [concept] 利用无人机和AI技术对水源保护地进行立体化监测和问题处置的案例名称
  - 大圩镇低空智治 — [concept] 无人机技术与基层治理创新结合，用于巡查水域、山区和主干道等情况的案例名称
  - 实战消防接警侦察 — [concept] 消防接警联动无人机机场进行火情侦察的案例名称
  - 湖南铁塔立体智慧交通 — [concept] 湖南铁塔使用新空安无人机管理平台及低空算法打造立体智慧交通的案例名称
  - 数字乡村 — [concept] 利用数字化技术推动乡村治理和建设的模式
  - 深圳环境水务集团 — [product] 深圳市的一家环境水务企业，案例名称。
  - 邯郸交警智能交通执法体系 — [product] 邯郸交警的智能交通执法体系案例。
  - 贵州黔东南林草局低空巡护 — [product] 贵州黔东南林草局的低空巡护案例。
  - 芜湖渔政执法信息化建设 — [product] 芜湖渔政执法信息化建设案例。
  - 长沙交管智慧执法 — [product] 长沙交管的智慧执法案例。
  - 上海嘉定工业园区巡检 — [product] 上海嘉定工业园区的巡检案例。
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 低空数字化应用场景 — [concept] 低空领域数字化技术的应用场景
  - 交通执法 — [concept] 交通领域的执法活动
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970
  - 带岭林业局公司 (primary) — [concept] 伊春森工下属的林业局公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
上文：区域覆盖72平方公里；巡查效率10倍于人工；问题处置时效大幅提升，水域、消防安全治理成效突出；成为上海低空治理标杆范例
**案例七：广东省某市低空警务应用**
表格：项目 内容 合作单位 广东省某市公安局 核心方案 依托广东省“一网统飞”总体部署，建成市级警用无人机指挥中心，统筹全市低空警务资源，形成“一屏调度、多警联动、空地协同”立体化巡防体系 核心能力 平台统一接入、调度全市警用无人机，实现飞行审批、任务调度、实时回传、AI分析、闭环处置全流程管理；常态化开展治安巡逻、交通违法抓拍、大型安保、禁放管控、森林防火、搜救寻人 成果数据 机场设备接入80+；一季度累计出动警用无人机8600余架次，协助破案196起、处置交通事故102起、找回失联人员76名；巡查警力节省50%
**5.2 已有案例方向**
表格：序号 案例名称 基本描述 1 大疆机场接处警自动侦察 全国首家无人机机场接处警全自动侦察系统案例：全国首家无人机机场接处警全自动侦察系统（2022年5月上线）。核心方案：对接公安110接处警体系，警情一键接收、自动派发，系统根据报警坐标自动生成无人机侦察航线、一键起飞，低空目标智能识别、轨迹追踪与违法违规行为自动取证，现场画面实时回传指挥中心。意义：实现“报警即起飞”的接处警自动化闭环，开创无人机机场接处警全自动侦察的全国先河。 2 航道航标自动化巡检 低空算法实现动态航标自动化巡检案例：低空算法实现航道中动态航标自动化巡检（2025年1月推出）。核心方案：无人机按固定/自定义航线全自主巡航，低空AI算法自动识别航标位置、状态及漂移等异常，自动告警并生成巡检台账。意义：航标巡检由人工巡查升级为无人化自动巡检，提升巡检频次与异常发现及时性。 3 2024阜阳斑马音乐节安保 阜阳特警和新空安联合空中保障案例：2024年3月阜阳特警联合新空安空中保障阜阳斑马音乐节。核心方案：无人机高空巡逻，AI人流量、人群聚集算法实时监测，空地协同指挥调度。意义：大型活动“空地一体”立体化安保样板，相关案例获大疆行业应用推荐。 4 2023阜阳斑马音乐节安保 新空安无人机管理系统全程保障案例：2023年6月新空安无人机管理系统全程保障阜阳斑马音乐节。核心方案：无人机管理平台统一调度，高空巡查、实时图传、多端协同。意义：新空安大型活动安保早期实战案例，为2024年联合保障升级奠定基础。 6 水源保护地低空智慧巡处 新空安以无人机+AI技术赋能生态文明建设，为环保部门提供覆盖大气、水体、森林等多要素的立体化监测能力，识别水体富营养化、蓝藻水华、排污口异常等问题案例：水源保护地低空智慧巡处。核心方案：无人机定期自动巡飞，AI识别排污口异常、水体富营养化、蓝藻水华、非法垂钓等问题，自动告警、闭环处置。意义：以“空中视角+AI”弥补水源保护地人力巡查覆盖不足，提升问题发现率与闭环率。 7 大圩镇低空智治 无人机技术与基层治理创新结合，用于巡查水域安全、山区状况以及主干道通行等情况，推动乡村治理向智能化、精细化转型案例：大圩镇低空智治。核心方案：无人机与镇域基层治理创新结合，定期巡查水域安全、山区状况及主干道通行等情况，AI自动识别异常。意义：科技赋能乡村治理向智能化、精细化转型的低空智治样板。 8 小岗村“无人机+”数字乡村建设 为小岗村乡镇综合安全治理带来低空数字化应用场景案例：小岗村探索“无人机+”数字乡村建设（2024年8月）。核心方案：为乡镇综合安全治理提供低空数字化应用，开展安全巡查、应急处置、宣传警示等。意义：“中国农村改革第一村”以“无人机+”推动传统乡村向数字乡村转型的示范。 9 蚌埠生态环境检察取证 无人机+AI为生态环境检察取证提供空中视角，支持排污监测、违建取证等场景案例：蚌埠生态环境检察取证。核心方案：无人机高空航拍结合AI识别，对排污、违建、破坏生态等行为进行空中取证，影像数据自动存档。意义：为生态环境检察监督提供高效空中取证手段。 10 守护巢湖（防汛/湿地） 新空安巢湖防汛案例获大疆行业应用推荐案例：新空安无人机管理平台携手大疆机场守护巢湖沿岸（防汛/湿地）。核心方案：大疆机场自动化巡检，汛期高频次监测水位变化、堤坝渗漏、滑坡隐患，AI算法自动分析影像并推送预警。意义：解决地面巡检力量不足，提高水域管理数字化科技化水平；2024年8月获大疆行业应用推荐。 11 实战消防接警侦察 河南周口市消防救援支队使用新空安布局大疆机场，打造天罗系统案例：2024年11月河南周口市消防救援支队使用新空安无人机管理平台布局大疆机场，打造“天罗系统”。核心方案：消防接警联动无人机机场，无人机快速飞抵现场侦察，红外热成像穿透烟雾精准定位火源位置与蔓延方向，实时图传辅助指挥决策。意义：消防接处警“空地一体”实战化应用，提升火情侦察与应急指挥效率。 12 湖南铁塔立体智慧交通 湖南铁塔使用新空安无人机管理平台及低空算法，打造立体智慧交通新模式案例：2024年10月湖南铁塔使用新空安无人机管理平台及低空算法，打造立体智慧交通新模式。核心方案：依托铁塔站点资源部署无人机，低空算法开展交通流量、事故、违法等巡查。意义：“通信塔资源复用”的立体智慧交通创新模式。 13 高速交警低空治理 郴州高速警察使用新空安接警侦查系统处理事故案例：2024年9月郴州高速警察使用新空安接警侦查系统处理事故。核心方案：接警侦查系统联动无人机快速抵达高速事故现场，空中勘察取证、动态目标追踪，辅助事故快处快撤。意义：高速交警低空治理实战落地，缩短事故处置时间、降低二次事故风险。 16 合肥“一网统飞”平台 全国低空政务飞行改革样板累计飞行30493架次、飞行时长2544小时、飞行里程53849公里、业务数据量11TB、产出飞行成果2.2万个，为全国首个城市级平台。 17 深圳环境水务集团 无人机+AI技术赋能水务环保，提供覆盖大气、水体、森林等多要素的立体化监测能力 19 邯郸交警智能交通执法体系 新空安云警系统助力交通治理，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测 20 贵州黔东南林草局低空巡护 山林草原生态火情巡护，实现森林火灾智能巡检、林地变化监测、违法行为监查 21 芜湖渔政执法信息化建设 无人机+AI赋能渔政执法，提升水域巡查、非法捕捞监测效率 22 长沙交管智慧执法 新空安云警系统助力交通智慧执法，实现空地一体可视化指挥与交通违法精准取证 23 上海嘉定工业园区巡检 工业园区无人机巡检解决方案，提升园区安全管理与数字化治理水平 24 宁波市海曙区基层治理 无人机项目与镇域基层治理创新结合，用于巡查水域安全、山区状况及主干道通行
**六、发展历程（完整版）**
*以下为2021年公司成立以来全部可查里程碑事件，按时间排序。*
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
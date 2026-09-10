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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 4]

Known glossary terms (reference these as subjects):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 无人机机场接处警全自动侦察系统 — [product] aliases=接处警全自动侦察系统 新空安开发的系统，对接公安110接处警体系，实现警情自动派发、无人机自动侦察。
  - 华为鲲鹏兼容性认证 — [concept] aliases=华为鲲鹏兼容认证 华为针对其鲲鹏处理器平台的产品兼容性认证
  - 空中之翼 — [product] 合肥交警联合新空安打造的无人机应用
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 智能识别 — [concept] 交管专属AI算法快速初筛警情，搭配多模态大模型二次复核的识别能力
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 统一飞行控制 — [concept] 无人机飞行调度的中枢大脑
  - 统一数据管理 — [concept] 低空数据的处理与分发中枢
  - 统一智能分析 — [concept] 低空智能分析的核心引擎
  - 统一时空信息 — [concept] 平台空间数据支撑底座
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 机巢 — [concept] 机巢是无人机的停放和充电设施。
  - 低空安全能力底座 — [concept] aliases=低空安全底座 低空安全能力底座是提供低空安全能力的底层支撑。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 镇域基层治理 — [concept] 乡镇层面的基层治理概念
  - 国际先进技术应用推进中心合肥 — [concept] 合肥的国际先进技术应用推进中心，作为合作单位参与一网统飞平台项目。
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 城市级智能体 — [concept] 城市级别的智能化系统概念
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 巢湖 — [concept] 安徽省的湖泊，巡检对象
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 接警侦查系统 — [product] aliases=新空安接警侦查系统 新空安开发的用于接警和侦查的系统，联动无人机处理事故。
  - 低空智治 — [concept] 将无人机技术与基层治理结合的概念，用于巡查水域、山区等。
  - 数字乡村建设 — [concept] 利用无人机等低空数字化应用推动乡村转型的概念。
  - 立体智慧交通 — [concept] 依托铁塔站点部署无人机进行交通巡查的智慧交通模式
  - 人群聚集算法 — [concept] aliases=低空人群聚集算法 新空安新增的算法，用于检测低空人群聚集。
  - 航标 — [concept] 航道中用于导航的标志物，作为巡检对象。
  - 生态环境检察取证 — [concept] aliases=蚌埠生态环境检察取证 无人机加AI为生态环境检察提供空中取证手段的案例名称
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 通用航空企业经营许可证 — [concept] 民航局颁发的许可证，允许企业从事通用航空经营活动。
  - 软件著作权 — [concept] 软件著作权，一种知识产权保护形式
  - 质量管理体系认证ISO9001 — [concept] aliases=ISO9001,质量管理体系认证 ISO9001质量管理体系认证，属于国际标准认证。
  - 软件产品证书 — [concept] 软件产品认证证书，证明软件产品的合法性和质量。
  - 警用无人机管控 — [concept] 警用无人机管控业务领域
  - 政务航空 — [concept] 政务领域的航空业务
  - 大疆机场接处警自动侦察 — [product] aliases=接处警自动侦察 大疆机场接处警自动侦察系统案例
  - 航道航标自动化巡检 — [concept] 利用低空算法对航道中动态航标进行自动化巡检的案例名称
  - 守护巢湖 — [product] 新空安与合肥消防合作的防汛/湿地巡检项目名称。
  - 合肥消防 — [concept] 合肥市的消防部门，作为合作单位参与守护巢湖项目。
  - 高速交警低空治理 — [product] 郴州高速警察使用新空安接警侦查系统处理事故的案例名称
  - 郴州高速交警 — [concept] 郴州市的高速交警部门，作为合作单位参与高速交警低空治理项目。
  - 交通勘察 — [product] 新空安与合肥交警合作的交通勘察项目名称。
  - 合肥交警 — [concept] 合肥市的交警部门，作为合作单位参与交通勘察等项目。
  - 基于低空高精度技术的交通事故全景还原系统 — [product] 基于低空高精度技术还原交通事故全景的系统软件。
  - 合肥市公安局交警支队 — [concept] 合肥市公安局下属的交警支队，作为合作单位参与多个项目。
  - 无人机+高速管理 — [concept] 一种将无人机应用于高速管理的模式或场景。
  - 低空数字底座 — [concept] 由五大系统构建的低空数字化基础设施。
  - ISO体系认证 — [concept] 国际标准化组织制定的管理体系认证
  - ISO9001 — [acronym] 国际标准化组织制定的质量管理体系标准
  - 大疆行业应用 — [product] 大疆的行业应用品牌，收录新空安平台
  - 事故处置 — [concept] 交管领域核心场景，指对交通事故的处置工作。
  - AI算法 — [concept] 人工智能算法
  - 水源保护地低空智慧巡处 — [concept] 利用无人机和AI技术对水源保护地进行立体化监测和问题处置的案例名称
  - 大圩镇低空智治 — [concept] 无人机技术与基层治理创新结合，用于巡查水域、山区和主干道等情况的案例名称
  - 实战消防接警侦察 — [concept] 消防接警联动无人机机场进行火情侦察的案例名称
  - 湖南铁塔立体智慧交通 — [concept] 湖南铁塔使用新空安无人机管理平台及低空算法打造立体智慧交通的案例名称
  - 数字乡村 — [concept] 利用数字化技术推动乡村治理和建设的模式
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 低空数字化应用场景 — [concept] 低空领域数字化技术的应用场景
  - M4系列 — [product] 大疆首台具有机载算力的无人机系列
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970
  - 官网:www.xinkongan.cn — [contact] aliases=官网 公开联系方式：官网=www.xinkongan.cn
  - 带岭林业局公司 (primary) — [concept] 伊春森工下属的林业局公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
上文：5中国低空经济标杆企业 竞争领域 警用无人机管控、政务航空、低空安全底座
**九、关键性能与能力锚点**
*以下数据可直接用于技术长文中的性能对比和实力佐证。*
表格：能力类别 数值 对应产品/场景 无人机起飞响应 30秒内起飞 新空安低空数智平台 抵达现场时间 3分钟内 新空安低空数智平台 政企客户覆盖 320+政企客户 新空安低空数智平台 用户规模 320+政企客户 新空安低空数智平台 场景化解决方案 60+ 新空安低空数智平台 自研AI算法 100+小类AI算法与20+定制化场景算法 新空安低空数智平台 软件著作权 29项 全公司 大疆机场适配 机场1/2/3全系列及M4系列等主流机型 新空安低空数智平台
**第二部分：需要您补充的文字资料**
**一、案例详细文字（★★★）**
**1.1 以下案例在官网为视频形式，请提供文字描述**
表格：序号 案例名称 建议提供的信息维度 1 大疆机场接处警自动侦察 项目背景、上线时间、业务流程、成果数据 2 航道航标自动化巡检 巡检对象、算法类型、效率对比 3 2024阜阳斑马音乐节安保 活动规模、出动资源、安保成果 4 水源保护地低空智慧巡处 保护地规模、巡查频次、问题闭环率 5 大圩镇低空智治 覆盖场景、治理成效 6 小岗村“无人机+”数字乡村建设 具体场景、部署规模、基层反馈 7 蚌埠生态环境检察取证 取证类型、是否作为司法证据 8 守护巢湖（防汛/湿地） 监测面积、监测指标、预警案例 9 实战消防接警侦察 对接系统、响应时间、实战案例 10 湖南铁塔立体智慧交通 合作模式、部署规模、覆盖路段 11 高速交警低空治理 违法类型、查处数量、事故数据 12 交通勘察 处理效率、对比传统优势
**项目名称：大疆机场接处警自动侦察
合作单位：消防119接处警体系
项目背景/痛点：传统接处警依赖警力到场，指挥中心难以第一时间掌握现场态势，响应慢、取证难。
解决方案概述：全国首家无人机机场接处警全自动侦察系统：消防警情一键接收、自动派发，系统根据报警坐标自动生成侦察航线、一键起飞，低空目标智能识别、轨迹追踪与违法违规行为自动取证，现场画面实时回传指挥中心。
成果与数据：2022年5月全国首家上线，实现“报警即起飞”的接处警自动化闭环；30秒内起飞、3分钟内抵达现场。**
**项目名称：航道航标自动化巡检
合作单位：芜湖长江航道处
项目背景/痛点：航道航标依靠人工船巡，频次低、成本高，航标漂移、损坏等异常发现滞后。
解决方案概述：无人机按固定/自定义航线全自主巡航，低空AI算法自动识别航标位置、状态及漂移等异常，自动告警并生成巡检台账，数据自动归档、问题闭环管理。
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
**项目名称：交通勘察
合作单位：合肥交警
项目背景/痛点：交通事故现场人工勘察丈量效率低、绘图不规范，易造成拥堵与二次事故。
解决方案概述：无人机空中勘察与事故全景还原（公司拥有“基于低空高精度技术的交通事故全景还原系统”软件著作权及相关发明专利），自动生成符合GA/T 49-2019标准的勘察图。
成果与数据：比例尺误差＜10cm，事故勘察由人工丈量升级为无人机自动化作业，效率与证据规范性显著提升。**
**1.2 标杆项目详情（★★★）**
表格：项目名称 需要的文字信息 合肥“空中之翼”机巢矩阵 项目名称：合肥“空中之翼”机巢矩阵
合作单位：合肥市公安局交警支队
项目背景/痛点：城区交管执法存在盲区，警力不足，巡检效率低。
解决方案概述：合肥交警联合新空安打造“空中之翼”机巢矩阵，网格化自动巡控、多机同屏轮巡、全天候执勤。
成果与数据：2025年4月建成；2025年12月升级为全国首个“无人机+高速管理”示范场景。 合肥交警“无人机+高速管理” 项目名称：合肥交警“无人机+高速管理”
合作单位：合肥市公安局交警支队
项目背景/痛点：高速公路巡检人力不足、事故处置慢、执法闭环缺失。
解决方案概述：全国率先打造“无人机+高速管理”超级场景，约每10公里布设机场、指挥端统一管理，覆盖道路设施/路面隐患巡检、事故处置、交通流量巡检、交通违法巡查。
成果与数据：2025年12月落地，为全国首个“无人机+高速管理”超级示范场景；公开报道已实现合肥绕城105公里高速全覆盖。 合肥“一网统飞”平台 项目名称：合肥“一网统飞”平台
合作单位：国际先进技术应用推进中心（合肥）
项目背景/痛点：政务飞行资源分散、重复采购、空域冲突、数据孤岛。
解决方案概述：全国率先落地政务融合“一网统飞”平台，实行统一建设、统一调度，“化零为整、一网管控”，以统一服务、统一智能分析、统一飞行控制、统一时空信息、统一数据管理五大系统构建低空数字底座。
成果与数据：2025年8月上线，打造全国低空政务飞行改革样板，实现从“单机作战”到“城市级智能体”的跨越。【飞行数据】累计飞行30493架次、飞行时长2544小时、飞行里程53849公里、业务数据量11TB、产出飞行成果2.2万个，为全国首个城市级平台（累计飞行超3万架次）。
**二、量化数据（★★★）**
**请提供以下数据的文字版本：**
1. 城市覆盖数据：覆盖32省级行政区，100余地市。
2. 用户构成数据：服务全国320+政企客户，以政府客户（公安、交警、消防、城管、水利、林业、数据资源管理等政务部门）为主体，
3. 机场管理数据：平台兼容大疆机场1/2/3全系列，已经接入管理机场数量1200+。
4. 飞行数据：平台累计调度飞行总架次45000+架次，累计总时长14000+小时，累计飞行里程超15万公里。
**三、证书资质文字信息（★★）**
*不需要提供证书扫描件，请将以下文字字段直接粘贴到文档中即可。*
**需要补充的证书文字信息：**
表格：序号 证书名称 需要填写的字段 1 国家高新技术企业 证书编号：GR202334002398；发证日期：2023-10-16（有效期至2026-10-16）；发证机关：安徽省科学技术厅、安徽省财政厅、国家税务总局安徽省税务局联合认定 3 华为鲲鹏兼容性认证 证书编号：K202310H0178 认证日期：2023年10月19日 4 通用航空企业经营许可证 发证机关：中国民用航空华东地区管理局2，022年4月获颁 5 ISO体系认证（如有） 质量管理体系认证（ISO9001）： 标准GB/T 19001-2016/ISO9001:2015；证书编号NOA2508922；2025-11-24颁证，有效期至2028-11-23；认证范围：无人机应用软件开发、无人机搭载第三方负载电子设备的销售。软件产品证书：皖RC-2021-0630、皖RC-2021-0631（2021-10-26颁发，有效期至2026-10-26）
请注意 ：如果某项证书信息暂时不便提供，在字段处填写“暂不公开”即可，不影响其他内容的整理。
**四、知识产权清单（★★）**
29项软件著作权的完整清单（**不需要证书扫描件**，提供以下文字信息即可）：
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
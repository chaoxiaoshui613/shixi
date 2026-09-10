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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 9]

Known glossary terms (reference these as subjects):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 风云系统 — [product] aliases=风云 新空安平台发布的三大系统之一，用于多部门多设备跨区域联合行动。
  - 雷电系统 — [product] aliases=雷电 公司2021年发布的三大核心系统之一。
  - 华为鲲鹏兼容性认证 — [concept] aliases=华为鲲鹏兼容认证 华为针对其鲲鹏处理器平台的产品兼容性认证
  - 低空智能识别算法 — [concept] aliases=低空算法,智能低空算法 模块，提供目标识别、行为分析、异常告警等AI算法库，适配低空复杂场景，支持边缘端/云端部署。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 多模态大模型 — [concept] 用于二次复核警情，精准过滤误报的大模型
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 态势感知 — [concept] 态势感知是指对现场状况、设备状态等进行实时感知和监控。
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 低空安全能力底座 — [concept] aliases=低空安全底座 低空安全能力底座是提供低空安全能力的底层支撑。
  - 联合行动 — [concept] 一种协同处置模式，可关联反制设备并支持一键反制。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 巢湖 — [concept] 安徽省的湖泊，巡检对象
  - 大模型 — [concept] 平台核心能力之一
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 城市管理 — [concept] 行业应用场景，涵盖违建巡查和市容监控。
  - 低空智治 — [concept] 将无人机技术与基层治理结合的概念，用于巡查水域、山区等。
  - 数字乡村建设 — [concept] 利用无人机等低空数字化应用推动乡村转型的概念。
  - 立体智慧交通 — [concept] 依托铁塔站点部署无人机进行交通巡查的智慧交通模式
  - 航标 — [concept] 航道中用于导航的标志物，作为巡检对象。
  - 生态环境检察取证 — [concept] aliases=蚌埠生态环境检察取证 无人机加AI为生态环境检察提供空中取证手段的案例名称
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 新空安智能巡查取证系统软件 — [product] aliases=智能巡查取证系统 新空安推出的全国上线系统，用于智能巡查和取证。
  - 通用航空企业经营许可证 — [concept] 民航局颁发的许可证，允许企业从事通用航空经营活动。
  - 软件著作权 — [concept] 软件著作权，一种知识产权保护形式
  - 质量管理体系认证ISO9001 — [concept] aliases=ISO9001,质量管理体系认证 ISO9001质量管理体系认证，属于国际标准认证。
  - 软件产品证书 — [concept] 软件产品认证证书，证明软件产品的合法性和质量。
  - 天机星 — [product] aliases=天机星低空数字管理平台 低空数字管理平台名称
  - 北斗网格化时空基座 — [concept] 基于北斗的网格化时空技术底座
  - 三维空域网格编码 — [concept] 对三维空域进行网格化编码的技术
  - 八个统一 — [concept] aliases=八个统一管控体系 管控体系名称
  - 低空载荷 — [product] 低空设备所搭载的载荷产品
  - 低空智慧管理平台 — [product] 低空领域的智慧管理平台
  - 低空管理 — [concept] 低空领域的管理业务
  - 安防侦测 — [concept] 安全防范与侦测业务
  - 能源巡检 — [concept] 能源领域的巡检业务
  - 应急救援 — [concept] 应急情况下的救援业务
  - 低空数字化管理平台 — [product] 低空领域的数字化管理平台
  - 警用无人机管控系统 — [product] 用于警用无人机管控的系统
  - 公安无人机防御反制集成应用平台 — [product] 公安领域无人机防御反制的集成应用平台
  - 平台-网络-硬件 — [concept] 技术联动模式
  - 浙江省专精特新中小企业 — [concept] 浙江省认定的专精特新中小企业资质
  - 浙江省企业研究院 — [concept] 浙江省认定的企业研究院资质
  - 警用无人机管控 — [concept] 警用无人机管控业务领域
  - 政务航空 — [concept] 政务领域的航空业务
  - 大疆机场接处警自动侦察 — [product] aliases=接处警自动侦察 大疆机场接处警自动侦察系统案例
  - 航道航标自动化巡检 — [concept] 利用低空算法对航道中动态航标进行自动化巡检的案例名称
  - 守护巢湖 — [product] 新空安与合肥消防合作的防汛/湿地巡检项目名称。
  - 高速交警低空治理 — [product] 郴州高速警察使用新空安接警侦查系统处理事故的案例名称
  - 交通勘察 — [product] 新空安与合肥交警合作的交通勘察项目名称。
  - 基于低空高精度技术的交通事故全景还原系统 — [product] 基于低空高精度技术还原交通事故全景的系统软件。
  - ISO体系认证 — [concept] 国际标准化组织制定的管理体系认证
  - ISO9001 — [acronym] 国际标准化组织制定的质量管理体系标准
  - 融合多模态大模型的异常检测处置平台 — [product] 融合多模态大模型进行异常检测与处置的平台软件。
  - 基于多机场共享协作的空域协同管理系统 — [product] 基于多机场共享协作的空域协同管理系统软件
  - 基于跨组织数据共享的低空资源管控系统 — [product] 基于跨组织数据共享的低空资源管控系统软件
  - 基于空中指挥调度的交通勤务管理系统 — [product] 基于空中指挥调度的交通勤务管理系统软件
  - 基于智能航拍技术的交通违规取证执法平台 — [product] 基于智能航拍技术进行交通违规取证执法的平台软件。
  - 新空安堤坝管涌识别系统 — [product] 新空安公司用于识别堤坝管涌的系统软件。
  - 新空安基于无人机图像识别技术的船舶识别算法软件 — [product] 新空安公司基于无人机图像识别技术进行船舶识别的算法软件。
  - 新空安基于无人机图像识别技术的人员识别算法软件 — [product] 新空安公司基于无人机图像识别技术进行人员识别的算法软件。
  - 新空安基于MQTT协议的航线管理系统 — [product] 新空安公司基于MQTT协议进行航线管理的系统软件。
  - 新空安基于国标GB28181协议的设备管理系统 — [product] 新空安公司基于国标GB28181协议进行设备管理的系统软件。
  - 新空安基于RABC模型的人员管理系统 — [product] 新空安公司基于RABC模型进行人员管理的系统软件。
  - 新空安基于无人机图像识别技术的车辆识别算法软件 — [product] 新空安公司基于无人机图像识别技术进行车辆识别的算法软件。
  - 新空安基于无人机图像识别技术的目标识别平台 — [product] 新空安公司基于无人机图像识别技术进行目标识别的平台软件。
  - 新空安基于无人机图像识别技术的烟火识别算法软件 — [product] 新空安公司基于无人机图像识别技术进行烟火识别的算法软件。
  - 新空安无人机管理联合行动-风云SE平台 — [product] 新空安公司无人机管理联合行动的风云SE平台软件。
  - 新空安无人机管理联合行动-风云政企平台 — [product] 新空安公司无人机管理联合行动的风云政企平台软件。
  - 新空安无人机管理接警侦查-雷电系统 — [product] 新空安公司无人机管理接警侦查的雷电系统软件。
  - 新空安无人机管理智能巡检-智飞系统 — [product] 新空安公司无人机管理智能巡检的智飞系统软件。
  - 新空安无人机联合行动人员APP — [product] 新空安公司无人机联合行动的人员APP软件。
  - 新空安无人机联合行动软件 — [product] 新空安公司的无人机联合行动软件。
  - 新空安无人机特勤协作APP — [product] 新空安公司无人机特勤协作的APP软件。
  - 新空安无人机接警侦查软件 — [product] 新空安公司的无人机接警侦查软件。
  - 新空安无人机飞行服务管理软件 — [product] 新空安公司的无人机飞行服务管理软件。
  - 新空安无人机飞行服务采购软件 — [product] 新空安公司的无人机飞行服务采购软件。
  - 新空安无人机飞行服务审批软件 — [product] 新空安公司的无人机飞行服务审批软件。
  - 风筝线 — [product] aliases=大翼航空 竞品之一，大翼航空旗下，强在低空监视与侦测反制
  - AI算法 — [concept] 人工智能算法
  - 水源保护地低空智慧巡处 — [concept] 利用无人机和AI技术对水源保护地进行立体化监测和问题处置的案例名称
  - 大圩镇低空智治 — [concept] 无人机技术与基层治理创新结合，用于巡查水域、山区和主干道等情况的案例名称
  - 实战消防接警侦察 — [concept] 消防接警联动无人机机场进行火情侦察的案例名称
  - 湖南铁塔立体智慧交通 — [concept] 湖南铁塔使用新空安无人机管理平台及低空算法打造立体智慧交通的案例名称
  - 数字乡村 — [concept] 利用数字化技术推动乡村治理和建设的模式
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 智飞系统 — [product] 新空安推出的智能巡检系统。
  - M4系列 — [product] 大疆首台具有机载算力的无人机系列
  - 烟火 — [concept] 烟火检测
  - 新空安无人机音视频推流安卓系统软件 — [product] 新空安公司的一款无人机音视频推流安卓系统软件，已登记软件著作权。
  - 新空安无人机飞手端安卓系统协同软件 — [product] 新空安公司的一款无人机飞手端安卓系统协同软件，已登记软件著作权。
  - 新空安无人机PC客户端综合管理系统软件 — [product] 新空安公司的一款无人机PC客户端综合管理系统软件，已登记软件著作权。
  - 新空安无人机飞手端安卓系统软件 — [product] 新空安公司的一款无人机飞手端安卓系统软件，已登记软件著作权。
  - 带岭林业局公司 (primary) — [concept] 伊春森工下属的林业局公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
上文：；79个应用场景。
项目为资质荣誉；内容为国家高新技术企业、浙江省创新型中小企业、浙江省专精特新中小企业。
项目为竞争领域；内容为城市管理、基层治理无人机巡检。
表格18：
列包括：项目、内容。
项目为产品起步；内容为2016年。
项目为所在地；内容为南京。
项目为核心产品；内容为大翼风筝线无人机管理系统、大翼飞驳空地协同系统、KiteAware无人机感知系统。
项目为技术特色；内容为低空监视、无人机管理、侦测设备；融合无线电探测、频谱感知、雷达与光电多源技术。
项目为研发实力；内容为超60名技术人员，19项软著、3项国内发明专利、1项美国发明专利、18项实用新型。
项目为资质荣誉；内容为南京市低空智联网工程研究中心、高新技术企业、双软企业。
项目为竞争领域；内容为低空安防、无人机管控、侦测反制。
表格19：
列包括：项目、内容。
项目为所在地；内容为浙江省杭州市余杭区。
项目为法定代表人；内容为石乔木。
项目为核心产品；内容为“旌旗”全球态势感知系统、“牍术”无人装备指控引擎、“望楼”智能哨兵防御系统、“谛听”智能情报研判工具。
项目为技术特色；内容为全域异构无人装备接入与统一调度；基于大模型与智能体技术。
项目为融资情况；内容为累计融资额超过两亿元。
项目为资质荣誉；内容为浙江省“种子独角兽”企业。
项目为合作伙伴；内容为与景嘉微合作共建“人工智能+国防”能力体系。
项目为竞争领域；内容为低空安防、无人机管控、态势感知、智能指控。
表格20：
列包括：项目、内容。
项目为所在地；内容为山东济南。
项目为核心产品；内容为“一网统飞”数字监管服务平台、“天机星”低空数字管理平台。
项目为技术特色；内容为北斗网格化时空基座，三维空域网格编码；“八个统一”管控体系。
项目为产品线；内容为20余款低空载荷、低空智慧管理平台及50余种低空算法。
项目为知识产权；内容为发明专利8项、实用新型26项、软件著作权49项。
项目为荣誉奖项；内容为日内瓦国际发明展金奖、山东省人工智能协会科学技术奖。
项目为竞争领域；内容为低空管理、安防侦测、能源巡检、应急救援。
表格21：
列包括：项目、内容。
项目为成立时间；内容为2016年。
项目为所在地；内容为浙江省杭州市临平区。
项目为核心产品；内容为低空数字化管理平台、警用无人机管控系统、公安无人机防御反制集成应用平台。
项目为业务覆盖；内容为14个省市级区域，累计交付150+项目。
项目为技术特色；内容为“平台-网络-硬件”联动；覆盖交通安全、社会治安、城市治理、生态环境、消防应急等多场景。
项目为资质荣誉；内容为国家高新技术企业、浙江省专精特新中小企业、浙江省企业研究院、2025中国低空经济标杆企业。
项目为竞争领域；内容为警用无人机管控、政务航空、低空安全底座。
表格22：
列包括：能力类别、数值、对应产品/场景。
能力类别为无人机起飞响应；数值为30秒内起飞；对应产品/场景为新空安低空数智平台。
能力类别为抵达现场时间；数值为3分钟内；对应产品/场景为新空安低空数智平台。
能力类别为政企客户覆盖；数值为320+政企客户；对应产品/场景为新空安低空数智平台。
能力类别为用户规模；数值为320+政企客户；对应产品/场景为新空安低空数智平台。
能力类别为场景化解决方案；数值为60+；对应产品/场景为新空安低空数智平台。
能力类别为自研AI算法；数值为100+小类AI算法与20+定制化场景算法；对应产品/场景为新空安低空数智平台。
能力类别为软件著作权；数值为29项；对应产品/场景为全公司。
能力类别为大疆机场适配；数值为机场1/2/3全系列及M4系列等主流机型；对应产品/场景为新空安低空数智平台。
表格23：
列包括：序号、案例名称、建议提供的信息维度。
序号为1；案例名称为大疆机场接处警自动侦察；建议提供的信息维度为项目背景、上线时间、业务流程、成果数据。
序号为2；案例名称为航道航标自动化巡检；建议提供的信息维度为巡检对象、算法类型、效率对比。
序号为3；案例名称为2024阜阳斑马音乐节安保；建议提供的信息维度为活动规模、出动资源、安保成果。
序号为4；案例名称为水源保护地低空智慧巡处；建议提供的信息维度为保护地规模、巡查频次、问题闭环率。
序号为5；案例名称为大圩镇低空智治；建议提供的信息维度为覆盖场景、治理成效。
序号为6；案例名称为小岗村“无人机+”数字乡村建设；建议提供的信息维度为具体场景、部署规模、基层反馈。
序号为7；案例名称为蚌埠生态环境检察取证；建议提供的信息维度为取证类型、是否作为司法证据。
序号为8；案例名称为守护巢湖（防汛/湿地）；建议提供的信息维度为监测面积、监测指标、预警案例。
序号为9；案例名称为实战消防接警侦察；建议提供的信息维度为对接系统、响应时间、实战案例。
序号为10；案例名称为湖南铁塔立体智慧交通；建议提供的信息维度为合作模式、部署规模、覆盖路段。
序号为11；案例名称为高速交警低空治理；建议提供的信息维度为违法类型、查处数量、事故数据。
序号为12；案例名称为交通勘察；建议提供的信息维度为处理效率、对比传统优势。
表格25：
列包括：序号、证书名称、需要填写的字段。
序号为1；证书名称为国家高新技术企业；需要填写的字段为证书编号：GR202334002398；发证日期：2023-10-16（有效期至2026-10-16）；发证机关：安徽省科学技术厅、安徽省财政厅、国家税务总局安徽省税务局联合认定。
序号为3；证书名称为华为鲲鹏兼容性认证；需要填写的字段为证书编号：K202310H0178 认证日期：2023年10月19日。
序号为4；证书名称为通用航空企业经营许可证；需要填写的字段为发证机关：中国民用航空华东地区管理局2，022年4月获颁。
序号为5；证书名称为ISO体系认证（如有）；需要填写的字段为质量管理体系认证（ISO9001）： 标准GB/T 19001-2016/ISO9001:2015；证书编号NOA2508922；2025-11-24颁证，有效期至2028-11-23；认证范围：无人机应用软件开发、无人机搭载第三方负载电子设备的销售。软件产品证书：皖RC-2021-0630、皖RC-2021-0631（2021-10-26颁发，有效期至2026-10-26）。
表格26：
列包括：序号、软件全称、登记号、开发完成日期。
序号为1；软件全称为新空安云警系统；登记号为2026SR0610851；开发完成日期为2026-05-20。
序号为2；软件全称为融合多模态大模型的异常检测处置平台；登记号为2025SR1927750；开发完成日期为2025-10-09。
序号为3；软件全称为基于多机场共享协作的空域协同管理系统；登记号为2025SR1927367；开发完成日期为2025-10-09。
序号为4；软件全称为基于跨组织数据共享的低空资源管控系统；登记号为2025SR1927748；开发完成日期为2025-10-09。
序号为5；软件全称为新空安低空数智平台；登记号为2025SR1256062；开发完成日期为2025-07-15。
序号为6；软件全称为基于空中指挥调度的交通勤务管理系统；登记号为2025SR0169108；开发完成日期为2025-01-24。
序号为7；软件全称为基于智能航拍技术的交通违规取证执法平台；登记号为2025SR0159508；开发完成日期为2025-01-23。
序号为8；软件全称为基于低空高精度技术的交通事故全景还原系统；登记号为2025SR0159499；开发完成日期为2025-01-23。
序号为9；软件全称为新空安堤坝管涌识别系统；登记号为2025SR0127578；开发完成日期为2025-01-20。
序号为10；软件全称为新空安基于无人机图像识别技术的船舶识别算法软件；登记号为2024SR1882008；开发完成日期为2024-11-25。
序号为11；软件全称为新空安基于无人机图像识别技术的人员识别算法软件；登记号为2024SR1878687；开发完成日期为2024-11-25。
序号为12；软件全称为新空安基于MQTT协议的航线管理系统；登记号为2024SR1487232；开发完成日期为2024-10-10。
序号为13；软件全称为新空安基于国标GB28181协议的设备管理系统；登记号为2024SR1487242；开发完成日期为2024-10-10。
序号为14；软件全称为新空安基于RABC模型的人员管理系统；登记号为2024SR1483638；开发完成日期为2024-10-09。
序号为15；软件全称为新空安基于无人机图像识别技术的车辆识别算法软件；登记号为2024SR1461112；开发完成日期为2024-09-30。
序号为16；软件全称为新空安基于无人机图像识别技术的目标识别平台；登记号为2024SR1455593；开发完成日期为2024-09-29。
序号为17；软件全称为新空安基于无人机图像识别技术的烟火识别算法软件；登记号为2024SR1430963；开发完成日期为2024-09-26。
序号为18；软件全称为新空安无人机管理系统；登记号为2023SR1285817；开发完成日期为2023-10-24。
序号为19；软件全称为新空安无人机管理联合行动-风云SE平台；登记号为2023SR0818886；开发完成日期为2023-07-06。
序号为20；软件全称为新空安无人机管理联合行动-风云政企平台；登记号为2023SR0818885；开发完成日期为2023-07-06。
序号为21；软件全称为新空安无人机管理接警侦查-雷电系统；登记号为2023SR0796749；开发完成日期为2023-07-04。
序号为22；软件全称为新空安无人机管理智能巡检-智飞系统；登记号为2023SR0796752；开发完成日期为2023-07-04。
序号为23；软件全称为新空安无人机联合行动人员APP；登记号为2023SR0153524；开发完成日期为2023-01-29。
序号为24；软件全称为新空安无人机联合行动软件；登记号为2023SR0153525；开发完成日期为2023-01-29。
序号为25；软件全称为新空安无人机特勤协作APP；登记号为2023SR0153522；开发完成日期为2023-01-29。
序号为26；软件全称为新空安无人机接警侦查软件；登记号为2023SR0142088；开发完成日期为2023-01-28。
序号为27；软件全称为新空安无人机飞行服务管理软件；登记号为2022SR0846095；开发完成日期为2022-06-24。
序号为28；软件全称为新空安无人机飞行服务采购软件；登记号为2022SR0813464；开发完成日期为2022-06-22。
序号为29；软件全称为新空安无人机飞行服务审批软件；登记号为2022SR0795444；开发完成日期为2022-06-21。
序号为30；软件全称为新空安智能巡查取证系统软件；登记号为2022SR0789338；开发完成日期为2022-06-20。
序号为31；软件全称为新空安无人机音视频推流安卓系统软件；登记号为2021SR1818632；开发完成日期为2021-11-22。
序号为32；软件全称为新空安无人机飞手端安卓系统协同软件；登记号为2021SR1818581；开发完成日期为2021-11-22。
序号为33；软件全称为新空安无人机PC客户端综合管理系统软件；登记号为2021SR0938971；开发完成日期为2021-06-23。
序号为34；软件全称为新空安无人机飞手端安卓系统软件；登记号为2021SR0882894；开发完成日期为2021-06-11。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
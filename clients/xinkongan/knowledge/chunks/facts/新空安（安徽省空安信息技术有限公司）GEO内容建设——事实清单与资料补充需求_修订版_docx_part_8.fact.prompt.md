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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 8]

Known glossary terms (reference these as subjects):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 风云系统 — [product] aliases=风云 新空安平台发布的三大系统之一，用于多部门多设备跨区域联合行动。
  - 雷电系统 — [product] aliases=雷电 公司2021年发布的三大核心系统之一。
  - 磐石系统 — [product] aliases=磐石 公司2021年发布的三大核心系统之一。
  - 大疆生态 — [concept] 大疆的合作伙伴生态系统，公司于2022年加入。
  - 无人机机场接处警全自动侦察系统 — [product] aliases=接处警全自动侦察系统 新空安开发的系统，对接公安110接处警体系，实现警情自动派发、无人机自动侦察。
  - 民用无人驾驶航空器运营合格证 — [concept] aliases=无人驾驶航空器运营合格证 中国民用航空局颁发的证书，允许运营民用无人驾驶航空器。
  - 低空智能识别算法 — [concept] aliases=低空算法,智能低空算法 模块，提供目标识别、行为分析、异常告警等AI算法库，适配低空复杂场景，支持边缘端/云端部署。
  - 长三角低空经济智库 — [concept] aliases=长三角低空经济专家智库 长三角地区的低空经济智库，公司专家成为其成员。
  - 第三代低空数智平台 — [product] 公司迭代的第三代平台。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 空中之翼 — [product] 合肥交警联合新空安打造的无人机应用
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 车流量检测 — [concept] aliases=车流量监测 监测车流量的算法或功能。
  - 应急车道占用 — [concept] 检测应急车道被占用的算法或功能。
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 机巢 — [concept] 机巢是无人机的停放和充电设施。
  - 反制设备 — [concept] 反制设备是用于反制无人机等目标的设备。
  - 联合行动 — [concept] 一种协同处置模式，可关联反制设备并支持一键反制。
  - 伊春森工 — [concept] 伊春森工集团，森林防火应用案例中的主体
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 新空安智能巡检平台 — [product] aliases=新空安智能巡检系统 新空安公司提供的智能巡检平台，用于无人机巡检任务
  - 宁波市海曙区基层治理 — [concept] 宁波市海曙区的基层治理案例。
  - 镇域基层治理 — [concept] 乡镇层面的基层治理概念
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 巢湖 — [concept] 安徽省的湖泊，巡检对象
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 消防救援 — [concept] 行业应用场景，涵盖火情侦察和应急指挥。
  - 城市管理 — [concept] 行业应用场景，涵盖违建巡查和市容监控。
  - 无人机交通快处新模式 — [concept] 合肥交警联合新空安研发的无人机参与交通快速处置的新模式
  - 接警侦查系统 — [product] aliases=新空安接警侦查系统 新空安开发的用于接警和侦查的系统，联动无人机处理事故。
  - 天罗系统 — [product] 河南周口市消防救援支队使用新空安布局大疆机场打造的系统名称
  - 立体智慧交通 — [concept] 依托铁塔站点部署无人机进行交通巡查的智慧交通模式
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 人群聚集算法 — [concept] aliases=低空人群聚集算法 新空安新增的算法，用于检测低空人群聚集。
  - 航标 — [concept] 航道中用于导航的标志物，作为巡检对象。
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 新空安智能巡查取证系统软件 — [product] aliases=智能巡查取证系统 新空安推出的全国上线系统，用于智能巡查和取证。
  - 通用航空企业经营许可证 — [concept] 民航局颁发的许可证，允许企业从事通用航空经营活动。
  - 联合行动系统 — [product] 风云系统升级后的功能，支持多部门多设备跨区域联合行动。
  - 大疆机场智能巡检·智飞系统 — [product] 新空安推出的针对大疆机场的智能巡检和智飞系统。
  - 大疆机场远程控制功能 — [product] 新空安全网首发的功能，用于远程控制大疆机场。
  - 网络安全等级保护三级认证 — [concept] 中国网络安全等级保护体系中的三级认证，表明系统安全能力。
  - 大疆运载机FC30 — [product] aliases=FC30 大疆的运载无人机型号，新空安发布其吊载大疆机场2的执飞教程。
  - 人流量算法 — [concept] 新空安新增的算法，用于检测人流量。
  - 低空车流量算法 — [concept] 新空安新增的算法，用于检测低空车流量。
  - 低空牛羊识别算法 — [concept] 新空安新增的算法，用于识别低空下的牛羊。
  - 交通事故检测算法 — [concept] 新空安新增的算法，用于检测交通事故。
  - 低空船舶识别算法 — [concept] 新空安新增的算法，用于识别低空下的船舶。
  - 低空安全帽巡查算法 — [concept] 新空安新增的算法，用于巡查安全帽佩戴情况。
  - 航点喊话功能 — [product] 新空安新增的功能，用于在航点进行喊话。
  - 低空水体物检测算法 — [concept] 新空安新增的算法，用于检测低空水体中的物体。
  - 低空违建对比检测算法 — [concept] 新空安新增的算法，用于对比检测低空违建。
  - 地面垃圾检测算法 — [concept] aliases=垃圾检测算法 新空安新增的算法，用于检测地面垃圾。
  - 挖掘机算法 — [concept] 新空安新增的算法，用于识别挖掘机。
  - 合肥市低空经济产业重点企业 — [concept] 合肥市认定的低空经济产业重点企业称号
  - 大疆官方生态合作伙伴 — [concept] 大疆官方认定的生态合作伙伴身份
  - 软件著作权 — [concept] 软件著作权，一种知识产权保护形式
  - 安徽创新馆参展证书 — [concept] 安徽创新馆颁发的参展证书，属于企业资质荣誉。
  - 安全应急解决方案TOP50 — [concept] aliases=2024安全应急解决方案TOP50 德本智库评选的安全应急解决方案行业排名榜单。
  - 公安领域机器人典型应用 — [concept] aliases=公安领域机器人典型应用场景 公安部与工信部联合评选的公安领域机器人典型应用场景。
  - 质量管理体系认证ISO9001 — [concept] aliases=ISO9001,质量管理体系认证 ISO9001质量管理体系认证，属于国际标准认证。
  - 软件产品证书 — [concept] 软件产品认证证书，证明软件产品的合法性和质量。
  - 3A级信用企业认证 — [concept] 企业信用等级认证，3A级为最高等级。
  - 华为昇腾技术认证 — [concept] 华为昇腾技术相关的认证，表明产品与华为昇腾平台兼容。
  - 大数据企业认证 — [concept] 大数据企业资质认证。
  - 车辆检测 — [concept] 检测车辆的低空AI算法
  - 红外车辆检测 — [concept] 基于红外技术的车辆检测算法。
  - 工程车辆检测 — [concept] 用于检测工程车辆的算法。
  - 车速异常检测 — [concept] 用于检测车速异常的算法。
  - 高速应急车道占用检测 — [concept] 用于检测高速应急车道被占用的算法。
  - 高速抛洒物检测 — [concept] 用于检测高速路面抛洒物的算法。
  - 高速路面缺陷检测 — [concept] 用于检测高速路面缺陷的算法。
  - 高速非机动车检测 — [concept] 用于检测高速上非机动车的算法。
  - 电瓶车安全检测 — [concept] 用于检测电瓶车安全状况的算法。
  - 车牌识别检测 — [concept] 用于识别车牌的算法。
  - 车辆压线检测 — [concept] 用于检测车辆压线行为的算法。
  - 车辆违停检测 — [concept] 用于检测车辆违停行为的算法。
  - 高速施工安全检测 — [concept] 用于检测高速施工安全的算法。
  - 浙江省专精特新中小企业 — [concept] 浙江省认定的专精特新中小企业资质
  - 航道航标自动化巡检 — [concept] 利用低空算法对航道中动态航标进行自动化巡检的案例名称
  - 合肥交警 — [concept] 合肥市的交警部门，作为合作单位参与交通勘察等项目。
  - 无人机+高速管理 — [concept] 一种将无人机应用于高速管理的模式或场景。
  - ISO9001 — [acronym] 国际标准化组织制定的质量管理体系标准
  - 黄超超 — [concept] 新空安公司的核心技术带头人，信息工程专业博士，国家科技进步二等奖获得者，长三角低空经济专家智库专家。
  - 顾正海 — [concept] 新空安公司的核心技术带头人，国防科大网络工程专业硕士，军队科技进步一等奖获得者，长三角低空经济专家智库专家。
  - 大疆行业应用 — [product] 大疆的行业应用品牌，收录新空安平台
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 智飞系统 — [product] 新空安推出的智能巡检系统。
  - 低空数字化应用场景 — [concept] 低空领域数字化技术的应用场景
  - 机载算力无人机 — [concept] 具有机载算力的无人机
  - M4系列 — [product] 大疆首台具有机载算力的无人机系列
  - 交通执法 — [concept] 交通领域的执法活动
  - 事故绘制应用场景 — [concept] 用于事故绘制的应用场景
  - 河道漂浮物检测算法 — [concept] 用于检测河道漂浮物的算法
  - 流动摊贩检测算法 — [concept] 用于检测流动摊贩的算法
  - 落水人员检测算法 — [concept] 用于检测落水人员的算法
  - 高速应急车道 — [concept] 高速公路应急车道
  - 抛洒物 — [concept] 道路上抛洒的物体
  - 锥桶 — [concept] 交通锥桶
  - 机载算法 — [concept] 运行在无人机机载设备上的算法
  - 水体异常 — [concept] 水体异常情况
  - 烟火 — [concept] 烟火检测
  - 交通警务无人机 — [concept] 用于交通警务的无人机
  - 基于无人机的高速公路智能巡检及异常状态处理方法 — [concept] 一项发明专利，涉及无人机高速公路巡检
  - 一种基于无人机协同交通安全智能化引导方法 — [concept] 一项发明专利，涉及无人机协同交通安全引导
  - 空地一体化交管执法方案 — [concept] 空地一体化的交通管理执法方案
  - 安徽低空经济领域重点创新成果 — [concept] 安徽省评选的低空经济领域重点创新成果，属于省级荣誉。
  - 交管垂直方案 — [product] 新空安公司针对交通管理领域的垂直解决方案。
  - 国产化认证 — [concept] 针对国产化软硬件环境的认证，包括统信、海光、麒麟等。
  - 流动摊位检测 — [concept] 用于检测流动摊位的算法。
  - 事故监测 — [concept] 用于监测事故的算法。
  - 红外事故监测 — [concept] 基于红外技术的事故监测算法。
  - 带岭林业局公司 (primary) — [concept] 伊春森工下属的林业局公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
上文：园区安全管理与数字化治理水平。
序号为24；案例名称为宁波市海曙区基层治理；基本描述为无人机项目与镇域基层治理创新结合，用于巡查水域安全、山区状况及主干道通行。
表格14：
列包括：时间、事件。
时间为2021年。
时间为2021年2月；事件为安徽省空安信息技术有限公司正式成立。
时间为2021年3月；事件为新空安平台「风云」、「雷电」、「磐石」三大系统发布。
时间为2021年9月；事件为加入大疆生态企业，成为首批测试平台。
时间为2022年。
时间为2022年3月；事件为《智能巡查取证系统》全国上线。
时间为2022年4月；事件为获民航局颁发《通用航空企业经营许可证》。
时间为2022年5月；事件为全国首家无人机机场接处警全自动侦察系统上线。
时间为2022年9月；事件为新空安风云系统全新升级——多部门多设备跨区域“联合行动系统”。
时间为2022年11月；事件为推出大疆机场智能巡检·智飞系统。
时间为2023年。
时间为2023年1月；事件为推出大疆机场智能巡检·智飞系统。
时间为2023年4月；事件为全网首发大疆机场远程控制功能。
时间为2023年4月；事件为获得华为鲲鹏920互相兼容认证。
时间为2023年5月；事件为获得网络安全等级保护三级认证。
时间为2023年6月；事件为伊春森工带岭林业局启用9台大疆机场及新空安智能巡检平台。
时间为2023年6月；事件为斑马音乐节保障。
时间为2023年9月；事件为新空安无人机管理系统全新改版，三大模块融合无人机应用场景。
时间为2023年9月；事件为融合系统上线。
时间为2023年10月；事件为公司乔迁至高新区天智路27号独栋小楼。
时间为2023年10月；事件为新空安成为国家级高新技术企业。
时间为2023年10月；事件为大疆机场2发布，新空安系统已适配。
时间为2023年11月；事件为参加“警校无人机教科研建设与发展论坛”，展示多场景解决方案。
时间为2023年12月；事件为深圳市无人机协会会长杨金才到访新空安。
时间为2023年12月；事件为获得民用无人驾驶航空器运营合格证。
时间为2024年。
时间为2024年1月；事件为合肥市发改委一行领导调研新空安，将新空安作为重点服务对象。
时间为2024年1月；事件为全网首发大疆运载机FC30吊载大疆机场2执飞教程。
时间为2024年2月；事件为新增人流量算法。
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
时间为2024年11月；事件为河南周口市消防救援支队使用新空安无人机管理平台布局大疆机场，打造天罗系统。
时间为2024年11月；事件为新空安创新成果亮相安徽创新馆，荣获2024参展证书。
时间为2024年12月；事件为平度市城市开发集团有限公司调研新空安。
时间为2024年12月；事件为联合创始人 黄超超、顾正海 荣任长三角低空经济专家智库专业领域专家。
时间为2025年。
时间为2025年1月；事件为适配大疆首台具有机载算力无人机M4系列，发布自研算法。
时间为2025年1月；事件为增加挖掘机算法。
时间为2025年1月；事件为推出航道航标自动化巡检。
时间为2025年2月；事件为新空安适配大疆机场3。
时间为2025年3月；事件为推出交通执法、事故绘制应用场景功能。
时间为2025年3月；事件为参加大疆新品推介会，并发布行业应用解决方案主题演讲。
时间为2025年3月；事件为新增河道漂浮物检测算法、流动摊贩检测算法、垃圾检测算法、落水人员检测算法。
时间为2025年4月；事件为合肥交警联合新空安打造“空中之翼”。
时间为2025年4月；事件为新增低空算法：高速应急车道、抛洒物、锥桶等检测。
时间为2025年5月；事件为全国首家创新高速公路巡处分离的机群协同应用方案。
时间为2025年5月；事件为新增机载算法：水体异常、烟火。
时间为2025年5月；事件为新空安受邀参展2025警博会，并在大疆展台上发表主题演讲。
时间为2025年5月；事件为参展2025世界无人机大会，在警用创新、县域低空应用的专项论坛上获得嘉宾肯定。
时间为2025年6月；事件为推出第三代低空数智平台。
时间为2025年7月；事件为北京航空航天大学济南干部班一行考察公司。
时间为2025年8月；事件为湖南交管总队一行探访新空安。
时间为2025年8月；事件为合肥上线“一网统飞”平台，打造全国低空政务飞行改革样板。
时间为2025年9月；事件为进行中国电信低空经济生态合作伙伴战略签约。
时间为2025年10月；事件为新空安亮相道路交通安全论坛。
时间为2025年11月；事件为推出交通警务无人机应用“新空安云警系统”。
时间为2025年11月；事件为国家发改委中宏创新研究部考察。
时间为2025年12月；事件为继4月“空中之翼”探索后，与合肥交警在全国率先打造“无人机+高速管理”示范场景。
时间为2026年。
时间为2026年2月；事件为两项发明专利：基于无人机的高速公路智能巡检及异常状态处理方法、一种基于无人机协同交通安全智能化引导方法。
时间为2026年4月；事件为产品入选安徽低空经济领域重点创新成果（交警行业应用唯一入选）。
时间为2026年4月；事件为携“云警系统+大疆机场”空地一体化交管执法方案亮相南京第十六届交博会。
时间为2026年5月；事件为“新空安云警系统”软件著作权。
表格15：
列包括：序号、证书/资质名称、备注。
序号为1；证书/资质名称为国家级高新技术企业；备注为2023年10月获得。
序号为2；证书/资质名称为网络安全等级保护三级认证；备注为2023年5月获得。
序号为3；证书/资质名称为华为鲲鹏920互相兼容认证；备注为2023年4月获得。
序号为4；证书/资质名称为民用无人驾驶航空器运营合格证；备注为2023年12月获得。
序号为5；证书/资质名称为通用航空企业经营许可证；备注为2022年4月获得。
序号为6；证书/资质名称为合肥市低空经济产业重点企业；备注为2024年5月入选。
序号为7；证书/资质名称为大疆官方生态合作伙伴；备注为2021年9月加入。
序号为8；证书/资质名称为软件著作权；备注为累计29项。
序号为9；证书/资质名称为安徽创新馆参展证书；备注为2024年11月获得。
序号为11；证书/资质名称为产品方案在2024安全应急解决方案TOP50中排行第6名；备注为2024年德本智库评选安全应急解决方案TOP50，行业级荣誉。
序号为12；证书/资质名称为产品应用场景获公安部与工信部联合颁发的公安领域机器人典型应用前10名；备注为国家级荣誉；公安部、工信部2024年4月联合开展公安领域机器人典型应用场景遴选。
序号为13；证书/资质名称为产品入选安徽低空经济领域重点创新成果（交警行业应用唯一入选）；备注为2026年4月入选，省级荣誉；“新空安低空数智平台+交管垂直方案”为交警行业应用唯一入选。
序号为14；证书/资质名称为质量管理体系认证（ISO9001）；备注为证书编号NOA2508922，依据GB/T 19001-2016/ISO9001:2015，2025-11-24颁证，有效期至2028-11-23；认证范围：无人机应用软件开发、无人机搭载第三方负载电子设备的销售；。
序号为15；证书/资质名称为软件产品证书（2项）；备注为皖RC-2021-0630、皖RC-2021-0631，2021-10-26颁发。
序号为16；证书/资质名称为3A级信用企业认证、华为昇腾技术认证、大数据企业认证、统信/海光/麒麟等国产化认证。
表格16：
列包括：序号、算法名称、类别。
序号为1；算法名称为车辆检测；类别为交通道路类。
序号为2；算法名称为红外车辆检测。
序号为3；算法名称为车流量检测。
序号为4；算法名称为工程车辆检测。
序号为5；算法名称为车速异常检测。
序号为6；算法名称为高速应急车道占用检测。
序号为7；算法名称为高速抛洒物检测。
序号为8；算法名称为高速路面缺陷检测。
序号为9；算法名称为高速非机动车检测。
序号为10；算法名称为电瓶车安全检测。
序号为11；算法名称为车牌识别检测。
序号为12；算法名称为车辆压线检测。
序号为13；算法名称为车辆违停检测。
序号为14；算法名称为高速施工安全检测。
序号为15；算法名称为流动摊位检测。
序号为16；算法名称为事故监测。
序号为17；算法名称为红外事故监测。
序号为18；算法名称为人员检测；类别为公共安全类。
序号为19；算法名称为红外人员检测。
序号为20；算法名称为游泳检测。
序号为21；算法名称为钓鱼检测。
序号为22；算法名称为人流量检测。
序号为23；算法名称为人群聚集检测。
序号为24；算法名称为人脸检测。
序号为25；算法名称为烟火检测；类别为综合治理类。
序号为26；算法名称为河道漂浮物检测。
序号为27；算法名称为垃圾检测。
序号为28；算法名称为工地安全帽检测。
序号为29；算法名称为违建检测。
序号为30；算法名称为船只检测。
序号为31；算法名称为牛羊检测。
表格17：
列包括：项目、内容。
项目为成立时间；内容为2020年8月4日。
项目为所在地；内容为浙江省衢州市。
项目为核心产品；内容为“综合飞一次”应用。
项目为技术特色；内容为无人机影像智能分析、智能飞行。
项目为落地规模；内容为浙江地区54台无人机机巢；79个应用场景。
项目为资质荣誉；内容为国家高新技术企业、浙江省创新型中小企业、浙江省专精特新中小企业。
项目为竞争领域；内容为城市管理、基层治理无人机巡检。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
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

Document: 新空安画册.pdf [part 3]

Known glossary terms (reference these as subjects):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 森林防火 — [concept] 用于森林防火的算法或功能。
  - 工地监管 — [concept] 对工地施工进行监管的算法或功能。
  - 低空业务 — [concept] 面向低空全业务场景的业务领域
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 统一指挥调度 — [concept] 统一指挥调度是指通过指挥中心一键发起协同任务。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 反制设备 — [concept] 反制设备是用于反制无人机等目标的设备。
  - 联合行动 — [concept] 一种协同处置模式，可关联反制设备并支持一键反制。
  - 双网双平台 — [concept] 公安网与移动警务网双网络双平台的架构，实现安全合规与业务协同。
  - 公安网 — [concept] 公安系统内部使用的专用网络。
  - 移动警务网 — [concept] 面向移动警务应用的网络。
  - 安全网闸 — [concept] 用于实现物理隔离、数据同步与指令转发的安全设备。
  - 移动作业平台 — [product] 对接无人机与智能机场，提供前端作业能力的平台。
  - 智能机场 — [product] 用于无人机自动起降和管理的智能化设施。
  - 电子围栏 — [concept] 用于限制无人机飞行区域的技术。
  - 算法中台 — [product] 支撑前端AI识别和数据处理的算法平台。
  - 数据平台 — [product] 用于数据采集、回传和支撑的平台。
  - 指挥调度中心 — [product] 负责任务规划、空域管理等统一指挥调度的中心。
  - 应急无人机解决方案 — [product] 面向应急救援场景的无人机整体方案。
  - 红外热成像无人机 — [product] 搭载红外热成像设备的无人机，用于火源定位等。
  - 空中城管 — [product] 面向城市管理场景的无人机解决方案。
  - AI自动比对 — [concept] 利用人工智能进行自动图像比对的技术。
  - 气体传感器 — [concept] 用于检测大气污染物的传感器。
  - 河道三维数字档案 — [concept] 通过无人机采集建立的河道三维数字化档案。
  - 防汛巡查 — [concept] 汛期对水位、堤坝等风险点进行巡查的作业场景
  - 非法采砂监管 — [concept] 对非法采砂行为进行监管的作业场景
  - 红外巡查 — [concept] 使用红外设备进行的巡查方式
  - 矿山管道 — [concept] 矿山中的管道设施，作为巡检对象
  - 工矿安全 — [concept] 工矿领域的安全保障概念
  - 固定机库 — [product] 固定部署的无人机机库
  - 高频巡飞 — [concept] 高频次自动飞行巡检方式
  - 管道基础墩沉降 — [concept] 管道基础墩沉降这一巡检场景
  - 支架倾斜 — [concept] 支架倾斜这一巡检场景
  - 异常识别派单 — [concept] 识别异常并派发工单的流程环节
  - 处置回溯 — [concept] 对处置过程进行回溯的流程环节
  - 伊春森工 — [concept] 伊春森工集团，森林防火应用案例中的主体
  - 带岭林业局公司 (primary) — [concept] 伊春森工下属的林业局公司
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 新空安智能巡检平台 — [product] aliases=新空安智能巡检系统 新空安公司提供的智能巡检平台，用于无人机巡检任务
  - 森林防火数字化巡护 — [concept] 数字化的森林防火巡护模式
  - 宁波市海曙区基层治理 — [concept] 宁波市海曙区的基层治理案例。
  - 鄞江镇 — [concept] 宁波市海曙区下辖的镇
  - 镇域基层治理 — [concept] 乡镇层面的基层治理概念
  - 国际先进技术应用推进中心合肥 — [concept] 合肥的国际先进技术应用推进中心，作为合作单位参与一网统飞平台项目。
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 城市级智能体 — [concept] 城市级别的智能化系统概念
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 巢湖 — [concept] 安徽省的湖泊，巡检对象
  - 小岗村智慧乡村建设 — [concept] 小岗村的智慧乡村建设案例
  - SaaS — [acronym] 软件即服务模式
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 应急管理 — [concept] 行业应用场景，涵盖突发事件处置和灾害评估。
  - 水利水务 — [concept] 行业应用场景，涵盖河道巡查、水利监测、堤坝监测。
  - 生态环保 — [concept] 行业应用场景，涵盖排污监测和空气质量检测。
  - 城市管理 — [concept] 行业应用场景，涵盖违建巡查和市容监控。
  - 数字乡村建设 — [concept] 利用无人机等低空数字化应用推动乡村转型的概念。
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 红外热成像 — [concept] 用于穿透烟雾定位火源的技术。
  - 水体富营养化 — [concept] 水体中营养物质过多导致的现象，作为AI识别的问题之一。
  - 蓝藻水华 — [concept] 水体中蓝藻大量繁殖的现象，作为AI识别的问题之一。
  - 排污口异常 — [concept] 排污口出现的异常情况，作为AI识别的问题之一。
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 森林火灾智能巡检 — [concept] 利用无人机和AI进行森林火灾巡检。
  - 林地变化监测 — [concept] 监测林地变化情况，作为无人机应用场景。
  - 应急救援 — [concept] 应急情况下的救援业务
  - 守护巢湖 — [product] 新空安与合肥消防合作的防汛/湿地巡检项目名称。
  - 事故处置 — [concept] 交管领域核心场景，指对交通事故的处置工作。
  - AI算法 — [concept] 人工智能算法
  - 数字乡村 — [concept] 利用数字化技术推动乡村治理和建设的模式
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 黑、白名单智能管理
支持将合规无人机、单位/个人登记信息纳入白名单，系统自动放行，保障正常作业不受影响。将违规高风险目标纳入黑名单，触发自动告警，目标出现即启动分级响应，实现精准防控。
## 联合行动协同处置
联合行动可直接关联反制设备，在行动指挥页面中展示设备状态、覆盖范围与目标信息，并支持现场一键发起反制，实现空地协同作战。
## 警务合规 - 双网双平台
为满足公安体系严格的网络安全与数据合规要求，平台创新构建 “公安网 + 移动警务网” 双网双平台架构 ，通过安全网闸实现物理隔离、数据同步与指令转发，在保障安全合规的前提下，实现 “一套体系、两网运行、业务协同”，彻底解决传统方案 “两套系统、数据割裂、无法联动”的痛点。
## 移动作业平台
对接无人机与智能机场，实现设备管理、实时图传、航线下发、AI 识别、直播推流、电子围栏等前端作业能力。
## 算法中台与数据平台
支撑前端 AI 识别、数据采集与回传，为公安网侧提供现场数据支撑。
## 指挥调度中心
负责全平台任务规划、空域管理、航迹监控、告警处置与远程控制，实现对无人机的统一指挥调度。
## 综合管控与数据中台
整合航迹、空域、任务、告警等全维度数据，支撑公安业务闭环管理；同时提供第三方系统接入能力，无缝对接接处警、GIS 平台等业务系统。
## 应急管理·空地一体救援
面向自然灾害、事故灾难等突发事件的应急救援场景，新空安提供"侦察—通信—投送—评估"全流程的应急无人机解决方案。灾害发生后，无人机可快速飞抵灾区上空，实时回传灾情影像，辅助指挥部门制定救援方案。在通信中断的情况下，无人机可搭载通信中继设备，快速恢复灾区通信网络。此外，无人机还可执行物资投送、搜救定位等任务，极大提升应急救援效率和成功率。
在消防灭火场景中，红外热成像无人机可穿透烟雾，精准定位火源位置和蔓延方向，实时监测火势发展态势，为消防指挥员制定灭火方案提供关键数据支撑。在化工泄漏等危险品事故中，无人机可替代人员进入危险区域进行侦察，确保人员安全的同时获取第一手现场信息。
## 城市管理·精细化治理助手
针对违建巡查、工地监管、市容环境等城市精细化管理需求，新空安提供"空中城管"解决方案。通过定期飞行巡查和AI自动比对，系统可及时发现违章搭建、施工扬尘、裸土未覆盖、建筑垃圾乱堆等问题，并自动生成工单推送城管部门。相比传统人工巡查，无人机巡查效率提升10倍以上，且不受地面交通和地形限制，实现城市管理的"全覆盖、无死角"。
## 高速公路·千里通途守护者
通过每隔约10公里布设机场，覆盖区域路段，由指挥端统一管理，实现无人化、自动化、智能化巡检，提升隐患识别率覆盖高速道路设施 / 路面隐患巡检、事故处置、交通流量巡检、交通违法巡查等场景，实现隐患发现、取证、处置等功能。
## 农业农村·乡村振兴空中力量
针对违建巡查、工地监管、市容环境等城市精细化管理需求，新空安提供"空中城管"解决方案。通过定期飞行巡查和AI自动比对，系统可及时发现违章搭建、施工扬尘、裸土未覆盖、建筑垃圾乱堆等问题，并自动生成工单推送城管部门。相比传统人工巡查，无人机巡查效率提升10倍以上，且不受地面交通和地形限制，实现城市管理的"全覆盖、无死角"。
## 生态环保·绿水青山守护者
新空安以无人机+AI技术赋能生态文明建设，为环保部门提供覆盖大气、水体、森林等多要素的立体化监测能力。
在大气监测方面，无人机搭载气体传感器，可对PM2.5、SO2、NOx等污染物进行空间分布监测，精准定位污染源。在水体监测方面，通过多光谱成像技术，可识别水体富营养化、蓝藻水华、排污口异常等问题。在森林防火方面，红外热成像无人机可实现大范围、高频次的火情监测，实现"打早、打小、打了"。
## 山林草原·生态火情巡护尖兵
解决森林火灾频发、非法砍伐盗猎、林地变化监测难等问题，应用于森林火灾智能巡检、自然灾害应急救援、林地变化监测、违法行为监查、林区管理宣传警示，提升林草管理效率与安全性。
## 水利水务·江河安澜空中眼
新空安为水利部门提供覆盖河道巡检、排污口识别、非法采砂监测、防汛巡查等场景的无人机解决方案。通过定期自动飞行和高清影像采集，系统可建立河道三维数字档案，实现从"平面管理"到"立体管控"的升级。
在防汛巡查方面，汛期高频次自动飞行可实时监测水位变化、堤坝渗漏、滑坡隐患等风险点，AI算法自动分析影像并推送预警信息。在非法采砂监管方面，无人机可夜间执行红外巡查，有效打击非法采砂行为，保护河道生态。
## 矿山管道·工矿安全空中卫士
聚焦矿山管道人工巡检效率低、数据信息化不足等问题，通过固定机库部署，实现全天候高频巡飞，覆盖管道基础墩沉降、支架倾斜等重点巡检场景。应用流程涵盖选址、航线规划、任务执行、异常识别派单及处置回溯全链条，提升巡检效能与数据治理能力。
## 更多行业应用方案
关注新空安微信公众号
## 伊春森工筑起森林防火长城
伊春森工带岭林业局公司使用大疆机场和新空安智能巡检系统，实现了“人机协同，空地互补”的森林防火数字化巡护模式，有效保护野生动物和森林资源。
## 宁波市海曙区基层治理
鄞江镇将无人机项目与镇域基层治理进行了创新结合，以科技力量赋能乡村治理模式，向智能化、精细化转型升级。用于巡查水域安全，山区状况以及主干道通行等情况。
## 合肥市一网统飞
合肥市依托国际先进技术应用推进中心（合肥），全国率先落地政务融合“一网统飞”平台，实行统一建设、统一调度，“化零为整、一网管控”，畅通政务飞行“堵点”，实现低空经济与城市治理的有效结合。从“单机作战”到“城市级智能体”，合肥正以“一网统飞”重构空域管理新模式。
## 新空安助力巢湖巡检工作
新空安无人机管理平台携手大疆机场守护巢湖沿岸，自动化巡检，解决地面巡检力量不足，提高水域管理数字化科技化水平。保障江河安澜、助力安全度汛！
## 小岗村智慧乡村建设
小岗村积极探索无人机技术，推动传统乡村向数字乡村的转型，通过“无人机+”为乡镇综合治理提供了强有力的技术支持，展现了数字乡村建设的巨大潜力。
32省级行政区覆盖
320+客户项目落地
1600+SaaS平台用户
4000+合作渠道商
1200+无人机智能化机场
覆盖全国的渠道合作伙伴成熟完善的服务体系帮助客户拓展低空业务
低空数智 服务百业
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
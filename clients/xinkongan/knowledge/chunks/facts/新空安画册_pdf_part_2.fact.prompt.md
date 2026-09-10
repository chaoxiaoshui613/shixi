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

Document: 新空安画册.pdf [part 2]

Known glossary terms (reference these as subjects):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 目标检测 — [concept] AI算法模块，用于识别目标。
  - 一飞多用 — [concept] 在一次飞行任务中划分不同航段，配置不同算法，实现多种数据采集。
  - 算法自进化平台 — [product] aliases=AlgorithmSelf-Evolution AI算法自进化能力平台，打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法持续学习与自主优化。
  - 应急车道占用 — [concept] 检测应急车道被占用的算法或功能。
  - 自进化引擎 — [concept] 算法自进化平台内置的自动化闭环能力组件，实现数据采集-标注-训练-发布全链路自动化
  - 智能识别 — [concept] 交管专属AI算法快速初筛警情，搭配多模态大模型二次复核的识别能力
  - 全链路数据打通 — [concept] 无缝对接交管集指平台，数据实时同步，支持本地私有化部署的能力
  - AIAgent低空智能助手 — [product] aliases=AIAgent,AIAgentAssistant,低空智能Agent助手,智能Agent 基于大模型的智能对话助手，支持自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成。
  - 功能操作智能指引 — [concept] 以问答形式提供全场景操作教学、流程指引、功能答疑的能力
  - 交管集指平台 — [product] 交管集成指挥平台，用于数据实时同步对接
  - 飞轮效应 — [concept] 算法精度随实战数据持续迭代优化，形成越用越准的良性循环效应
  - 低空业务 — [concept] 面向低空全业务场景的业务领域
  - 统计报表自动生成 — [concept] 系统自动生成可视化统计报表的功能模块
  - 人工标注驱动 — [concept] 第一阶段，通过人工标注数据来驱动模型训练
  - 自动采集驱动 — [concept] 第二阶段，通过自动采集数据来驱动模型训练
  - 内网专属标注工具 — [product] 在内网环境中使用的专用数据标注工具
  - 自动化训练流水线 — [concept] 自动化的模型训练流程
  - 模型评测体系 — [concept] 用于评估模型性能的体系
  - 智能数据筛选 — [concept] 自动筛选有效训练样本的功能
  - 灰度发布机制 — [concept] 小范围试点验证后全量发布的机制
  - AI辅助自动标注 — [concept] 利用AI辅助进行自动标注的功能
  - 增量训练能力 — [concept] 在原有模型基础上持续训练的能力
  - 全流程无人值守 — [concept] 整个流程无需人工干预的特性
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 统筹中枢 — [concept] 统一服务系统，实现平台资源集中管控
  - 统一飞行控制 — [concept] 无人机飞行调度的中枢大脑
  - 统一数据管理 — [concept] 低空数据的处理与分发中枢
  - 统一智能分析 — [concept] 低空智能分析的核心引擎
  - 统一时空信息 — [concept] 平台空间数据支撑底座
  - GIS引擎 — [concept] aliases=二三维GIS引擎 地理信息系统引擎，用于空间分析
  - 智能中枢 — [concept] 赋能平台，提供智能场景方案和算法
  - 共享架构 — [concept] 实现资源跨部门共享复用的架构
  - 全链路安全保障 — [concept] 保障飞行、数据、系统全环节安全的能力
  - 三级等保认证 — [concept] 国家信息安全等级保护三级认证
  - 低空警务应用 — [concept] aliases=LOW-ALTITUDEPOLICING 低空警务应用是指利用低空飞行器（如无人机）进行警务活动的应用领域。
  - 空地一体立体化巡逻 — [concept] 空地一体立体化巡逻是一种结合空中和地面力量的巡逻模式。
  - 可视化接处警 — [concept] 可视化接处警是指通过无人机等设备实现可视化接警和处置的流程。
  - 交通巡逻 — [concept] 交通巡逻是指利用无人机进行交通管理相关的巡逻活动。
  - 重点区域布控 — [concept] 重点区域布控是指对特定重点区域进行常态化巡逻和防控。
  - 专题宣传 — [concept] 专题宣传是指利用无人机进行特定主题的宣传活动。
  - 态势感知 — [concept] 态势感知是指对现场状况、设备状态等进行实时感知和监控。
  - 信息共享 — [concept] 信息共享是指将现场态势等信息在多方之间实时同步共享。
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 多端设备一体化接入 — [concept] 多端设备一体化接入是指将多种设备统一接入平台并协同调度。
  - 统一指挥调度 — [concept] 统一指挥调度是指通过指挥中心一键发起协同任务。
  - 空地态势一张图 — [concept] 空地态势一张图是指将所有设备实时信息汇聚到一张图上进行可视化。
  - 设备联动互补 — [concept] 设备联动互补是指多种设备协同工作，互补效能。
  - 飞行作业+反制监测一体化解决方案 — [product] 飞行作业+反制监测一体化解决方案是结合飞行作业和反制监测的完整方案。
  - 警情一键创建 — [concept] 警情一键创建是指侦测到飞手后一键创建警情。
  - 全流程证据固化 — [concept] 全流程证据固化是指对证据进行全流程的固定和保存。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 机巢 — [concept] 机巢是无人机的停放和充电设施。
  - 低空业务服务器群 — [concept] 低空业务服务器群是用于低空业务的服务器集群。
  - 多部门子系统 — [concept] 多部门子系统是指多个部门的子系统。
  - 分级权限 — [concept] 分级权限是指按级别划分的访问权限。
  - 数据隔离 — [concept] 数据隔离是指将不同数据隔离开来，保证安全。
  - 政务低空治理模式 — [concept] 政务低空治理模式是指政务领域的低空治理模式。
  - 电子沙盘 — [concept] 电子沙盘是一种数字化的沙盘工具，用于态势展示和指挥。
  - 反制设备 — [concept] 反制设备是用于反制无人机等目标的设备。
  - 机器狗 — [product] 机器狗是一种四足机器人，用于地面侦察等任务。
  - 无人车 — [product] 无人车是一种无人驾驶的车辆。
  - 低空安全能力底座 — [concept] aliases=低空安全底座 低空安全能力底座是提供低空安全能力的底层支撑。
  - SN — [concept] 无人机的序列号，用于唯一标识设备。
  - GNSS诱骗 — [concept] aliases=GNSS欺骗 一种通过伪造卫星信号干扰无人机导航的反制技术。
  - 定向打击 — [concept] 针对特定目标进行精确反制的处置模式。
  - 宽频打击 — [concept] 在指定频段范围内进行干扰的反制模式。
  - 态势大屏 — [product] 用于集中展示反制设备、目标等信息的可视化大屏。
  - 联合行动 — [concept] 一种协同处置模式，可关联反制设备并支持一键反制。
  - 公安网 — [concept] 公安系统内部使用的专用网络。
  - 私有化部署 — [concept] 部署模式
  - 大模型 — [concept] 平台核心能力之一
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 政务网 — [concept] 网络环境类型
  - 视频专网 — [concept] 网络环境类型
  - 交通管理 — [concept] 行业应用场景，涵盖违法巡查、事故勘查、拥堵监测、高速公路巡检。
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 低空数字底座 — [concept] 由五大系统构建的低空数字化基础设施。
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 带岭林业局公司 (primary) — [concept] 伊春森工下属的林业局公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 全链路数据打通
无缝对接交管集指平台，数据实时同步，支持本地私有化部署，全面适配国产化系统要求。
## AI Agent Assistant
AI Agent 依托大模型自然语言交互能力，面向低空全业务场景打造智能专属助手。无需复杂手动操作，通过对话式指令，即可自主完成航线任务调度、算法匹配分析、数据报表统计、远程飞行操控、操作流程指引等全链路自动化工作，把繁琐操作交给 AI 代理，大幅降低使用门槛，提升低空业务作业效率。
## 算法自进化平台
打破传统算法固化困境，内置自进化引擎，实现数据采集-标注-训练-发布全链路自动化，形成 “越用越准” 的飞轮效应；算法精度随实战数据持续迭代优化，适配各类复杂实战场景，精准捕捉每一个目标，解决传统算法对复杂环境适配差的痛点。
## Algorithm Self-Evolution
传统低空 AI 算法普遍存在 “出厂即固化” 的痛点：部署后无法适配本地复杂场景，准确率随环境变化持续下降，且依赖厂商定期更新模型，迭代周期长、响应慢。新空安创新打造算法自进化平台，内置全流程自动化闭环能力，打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，让目标检测算法在实战中持续学习、自主优化，形成越用越准、越飞越稳的长效飞轮效应，彻底打破算法固化瓶颈，全面适配公安、城管、交通、应急等各类复杂低空实战场景。
## 任务与算法智能联动
依托语言交互下达指令，AI Agent 自动理解业务需求，自主规划航线、创建任务、智能排期下发；
同时根据场景自动匹配加载对应 AI 识别算法，无需人工手动选配，实现 “一句话发任务、自动配算法、多场景分析”；
全程自主监控任务进度，异常自动感知、及时提醒，全程无人值守也能稳妥落地。
## 功能操作智能指引
以问答形式，提供全场景操作教学、流程指引、功能答疑；用户有任何操作疑问，直接向 AI Agent 提问，即可获得步骤式精准引导，覆盖任务创建、设备调度、远程操控、数据查看等全部流程；
新手无需学习繁杂菜单，随问随教、即学即用，大幅降低系统上手和培训成本。
## 统计报表自动生成
只需用对话方式提出查询需求，AI Agent 自动汇总飞行记录、识别告警、设备状态、任务台账等全维度数据；
自主做多维度汇总、智能分析，自动生成可视化统计报表，支持按部门、时段、业务场景快速筛选导出；
省去人工整理、Excel 制表流程，按需一问一得，直接为业务复盘、工作汇报提供标准数据支撑。
## 飞行操控及多模态识别
通过自然语言下发远控指令，AI Agent 联动实现飞行姿态控
制、航线微调、应急接管、一键返航等飞行操作；
同时智能操控云台角度、变焦追踪，大模型实时解析现场画面，自动锁定重点目标、抓拍留存；
全程语音 / 文字交互即可完成专业级远程操控，不用手动逐键
操作，应急处置更快速、更智能、更省心。
解决通用模型在特定场景准确率不足的问题
实现算法迭代自动化 无需依赖厂商更新
## 第一阶段：人工标注驱动
飞行任务采集现场数据 → 用户在公安网等内网环境内使用专用标注工具手动标注 → 系统自动化训练与模型优化 → 模型精度自动评测与验证 → 一键灰度发布至各算法节点
## 用户价值
基于本地真实场景数据，快速打造专属定制化识别模型，彻底解决通用算法在本地环境不准、不稳、不适用的问题，大幅提升实战识别效果。
## 第二阶段：自动采集驱动
飞行任务自动采集海量真实数据 → 系统智能筛选有效样本 →AI 辅助自动标注与纠错 → 自动化增量训练与模型优化 → 自动评测与对比验证 → 全自动发布上线
## 用户价值
实现零人工、零等待、零门槛的算法自主进化，算法精度随飞行时长持续提升，长期稳定适配复杂场景、极端天气、特殊环境，真正做到越用越准、越飞越智能。
内网专属标注工具
自动化训练流水线
模型评测体系
智能数据筛选
灰度发布机制
形成数据-算法-业务的正向飞轮适配各类复杂实战场景
AI 辅助自动标注
增量训练能力
A/B 测试验证
全流程无人值守
在内网环境独立运行，数据不出域、安全合规，支持框选、分类、打点等多元标注方式。
无需专业算法工程师操作，系统自动完成数据清洗、模型训练、参数调优。
自动输出准确率、召回率、误报率等指标，直观展示模型提升效果。
支持小范围试点验证，稳定后再全量推送，保障业务不间断、无风险。
自动过滤模糊、逆光、无效画面，只保留高价值训练样本。
大模型自动完成目标识别、框选、分类，大幅减少人工工作量。
不丢失原有模型能力，只在新数据上持续优化，越训越准。
新老模型自动对比，确保新版本更稳、更准再发布。
从采集到发布全程自动化，无需人工干预、无需算法专家。
# LOW-ALTITUDE GOVERNANCE
一网统飞政务低空治理应用
随着城市治理对空中视角的需求激增，传统无人机应用普遍面临资源分散、重复采购、空域冲突、数据孤岛等痛点。依托低空数智平台打造的 “一网统飞” 应用，以 “一网统飞、一机多飞、一飞多用”为核心理念，构建政府主导的统一化、智能化无人机管理体系，实现跨部门协同调度与高效治理，成为支撑城市精细化治理的低空数字底座。
## 统筹中枢 统一服务系统
全场景统一入口与服务中枢，实现平台资源集中管控与标准化服务输出。提供统一门户、权限认证、地图与信息服务，打破部门间信息壁垒，支撑跨业务协同。
## 系统核心 统一飞行控制
无人机飞行调度的中枢大脑，支撑全场景飞行任务高效执行。支持任务规划、态势监控与数据全链路管理，兼容多机型多机场，适配巡检、应急等多类场景。
## 应用中枢统一数据管理
低空数据（视频、图像）的处理与分发中枢，为上层业务提供稳定数据支撑。实现多源数据汇聚、存储、处理与按需转发，支持分级推送与权限管控，适配多部门业务需求。
## 统一智能分析
低空智能分析的核心引擎，为场景研判提供全流程算法支撑。
支持智能识别配置、模型训练与迭代优化，实现目标识别、异常告警与结果研判，适配复杂实战场景。
## 空间底座统一时空信息
平台空间数据支撑底座，为低空业务提供可视化与空间分析能力。内置二三维GIS引擎与制图建模组件，提供实景建模、图传增强服务，保障空间数据稳定支撑。
## 智能中枢赋能
搭载平台60+低空智能场景方案，融合100+小类 A算法与20+定制化场景算法，实现从识别、研判到处置的全流程智能闭环；支持直播自定义识别与结果智能复检，适配政务场景复杂多变的研判需求。
## 共享架构落地
依托平台原生共享能力，实现机场、设备、数据资源跨部门、跨层级共享复用，支持统建、共建、融合共享多种建设模式，从根源破解资源分散与重复建设难题。
## 全链路安全保障
继承平台三级等保认证、全链路数据加密、分级权限管控能力，适配政务网、视频专网等多网络环境，保障飞行、数据、系统全环节安全合规。
前端：设备统筹兼容并蓄降成本
依托平台强大的设备兼容能力，实现主流设备统筹部署，支持多型号无人机与机巢无缝接入；可复用派出所、电网充电站等现有具备网络条件的点位，无需大规模新建基建，大幅降低设备采购与部署成本，快速形成全域覆盖能力。
## 中端：分层服务按需适配集约用
针对不同部门的业务需求，依托平台的调度与共享能力，打造三类适配服务模式，实现资源按需流转，最大化提升使用效率，依托平台的数据沉淀与共享能力，即保留业务自主性与快速响应能力，支持跨部门联合任务、远程操控，大幅降低人力成本，快速支撑业务分析与报告输出。
后端：数据统合多网结合保安全
依托平台的多网络适配与数据安全能力，打通政务外网、视频专网、系统内网等多网络环境，构建 “低空业务服务器群+多部门子系统” 的一体化架构。实现交通、特警、城管等各委办局子系统的数据互通，构建分级权限与数据隔离机制，实现数据 “谁用归谁、安全可控”，打破信息壁垒，推动跨部门协作效率提升。
## 优化财政绩效
通过资源共享与复用，避免重复采购与低效运维，实现降本增效，显著提升财政资金使用效率。
## 推动制度改革
构建标准化制度体系，形成可复制、可推广的政务低空治理模式，为全国低空政务应用提供标杆范本
## 带动产业发展
依托平台数据沉淀，带动无人机、AI算法、实景三维数据等上下游产业协同发展，培育低空经济新生态。
## 升级城市治理
以低空视角赋能多领域治理，实现问题早发现、早处置，推动治理模式向精细化、智能化转型。
## LOW-ALTITUDE POLICING
低空警务应用
空地一体立体化巡逻
## 应用场景
侦查
·接警侦查 ·刑事侦查
联合行动
巡逻 监控
·重点区域和边界巡逻·禁渔执法
·立体化安保 ·应急处突
·防溺水管控 ·防偷钓
多无人机与多部门人员跨区协同行动
## 可视化接处警
接警后，无人机机场0时差响应，自动起飞前往侦察，快速定位。不惧路面拥堵，第一时间快速抵达：实时画面回传，可分享给指挥中心平台、合侦快破中心、交警指挥中心和现场侦办民警，现场无人机可打开爆闪灯以及空中喊话，震慑现场。
## 交通巡逻
搭载车流量、应急车道占用、违法停车、违规驾驶等算法，实现 事故快处快撤，违法违停取证，事故现场报告，缓解路面拥堵等 功能。
搜救 搜捕
交通管理
应急搜救 搜捕罪犯
高速巡查移动卡口
执法 取证
踏查罂粟 抓赌
·事故处理 ·路政巡查
·人/车流量统计·交通疏导
## 重点区域布控
常态化巡逻防控：通过规划好的航线，对辖区内重点区域开展巡逻，重点目标定期拍照，进行日检，时检. 
对地面巡逻车辆及人员进行巡航，实现巡逻防控全方位，构建立体巡查模式。
## 专题宣传
利用无人机移动速度快、覆盖区域广等优势，在各居民区、集市等人流较密集的区域开展反诈等专题宣传。可导入航线，实现无人机重复复飞，周期性覆盖宣传。
## 组织行动人员
灵活选配：跨区域、多小组联合行动
制定预案责任分割、划区域联合行动
## 预案制定、信息分发
快速制定行动预案/区域划分，资源布置/行动制定，人员关联
行动部署选择行动人员选择行动区域关联预案
## 态势感知
视频直播现场状况 
无人机状态 
飞机、设备、人员分布
行动指挥实时调整方案远程控制电子沙盘策略
## 信息共享、空地协同
实时同步/现场态势全员共享多通路、多终端、低延时
飞手飞行控制特勤执行行动
## 多端设备一体化接入
平台打破设备壁垒，实现无人机、机场设备、无人车、机器狗、反制设备的统一接入与协同调度，构建“空-地-网”立体化感知网络，实现全域态势的无缝覆盖。
## 统一指挥调度一键联合行动
指挥中心可一键发起空地协同任务，自动调度多类设备联动作业，实现从空中侦察到地面处置的全流程闭环，大幅提升应急响应与处置效率。
## 空地态势一张图指挥可视化
所有设备的实时画面、位置、状态统一汇聚至指挥大屏，叠加 AI 分析结果，实现 “一屏统管、一键指挥”，辅助快速研判与决策。
## 设备联动互补处置效能倍增
无人机负责高空大范围侦察，无人车、机器狗负责近距离抵近取证，反制设备按需启动处置，形成“发现-研判-处置”的完整作战链条。
## 飞行作业+反制监测一体化解决方案
构建探测 - 识别 - 评估 - 处置 - 存证全链路可视化防控体系，实现从目标发现到闭环处置的全流程管控，形成可追溯、可审计的低空安全能力底座。不只是反制设备，而是嵌入指挥体系的低空安全闭环能力。
## 设备列表与地图可视化
态势大屏中展示反制设备列表、覆盖范围，实时呈现区域内侦测到的无人机、飞手位置与飞行轨迹，实现目标态势一张图管控。
## 警情一键创建
侦测到飞手即可一键创建警情，快速联动处置流程，实现从发现到响应的无缝衔接。
## 全流程证据固化
实时展示无人机 SN、飞行高度、位置等关键信息，支持定向打击、宽频打击（指定频段范围）与GNSS 诱骗等多种处置模式，按需启动反制措施。
态势大屏中展示反制设备列表、覆盖范围，实时呈现区域内侦测到的无人机、飞手位置与飞行轨迹，实现目标态势一张图管控。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 1]

Known glossary terms (reference these as subjects):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 合肥空天产业链 — [concept] 合肥市空天产业相关的产业链，公司为核心企业。
  - 无人机平台大数据采集 — [concept] 公司业务方向，指对无人机平台产生的大数据进行采集。
  - 信息提取 — [concept] 公司业务方向，指从数据中提取有用信息。
  - 智能决策 — [concept] 公司业务方向，指基于数据做出智能决策。
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 大疆生态 — [concept] 大疆的合作伙伴生态系统，公司于2022年加入。
  - 等保三级 — [concept] 信息安全等级保护三级认证。
  - 低空智能识别算法 — [concept] aliases=低空算法,智能低空算法 模块，提供目标识别、行为分析、异常告警等AI算法库，适配低空复杂场景，支持边缘端/云端部署。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - AI低空智能算法仓库 — [concept] aliases=AI智能算法仓库 新空安自研的算法集合，包含30多种AI识别算法，覆盖多个领域。
  - 目标检测 — [concept] AI算法模块，用于识别目标。
  - 行为分析 — [concept] AI算法模块，用于分析行为。
  - 环境识别 — [concept] AI算法模块，用于识别环境。
  - 一网多用 — [concept] 一种多部门共享资源和服务的模式，实现跨部门信息互联互通。
  - 一飞多用 — [concept] 在一次飞行任务中划分不同航段，配置不同算法，实现多种数据采集。
  - 一机多用 — [concept] 同一机场在不同时间段执行多种任务，提高设备使用效能。
  - 算法自进化平台 — [product] aliases=AlgorithmSelf-Evolution AI算法自进化能力平台，打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法持续学习与自主优化。
  - 森林防火 — [concept] 用于森林防火的算法或功能。
  - 智能识别 — [concept] 交管专属AI算法快速初筛警情，搭配多模态大模型二次复核的识别能力
  - AIAgent低空智能助手 — [product] aliases=AIAgent,AIAgentAssistant,低空智能Agent助手,智能Agent 基于大模型的智能对话助手，支持自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成。
  - 飞轮效应 — [concept] 算法精度随实战数据持续迭代优化，形成越用越准的良性循环效应
  - 交通违法稽查 — [concept] 覆盖违停、压线、未礼让行人、未戴头盔等20+场景，自动完成合规取证与证据上传的稽查能力
  - 统计报表自动生成 — [concept] 系统自动生成可视化统计报表的功能模块
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 统一飞行控制 — [concept] 无人机飞行调度的中枢大脑
  - 统一数据管理 — [concept] 低空数据的处理与分发中枢
  - 统一智能分析 — [concept] 低空智能分析的核心引擎
  - 统一时空信息 — [concept] 平台空间数据支撑底座
  - 低空警务应用 — [concept] aliases=LOW-ALTITUDEPOLICING 低空警务应用是指利用低空飞行器（如无人机）进行警务活动的应用领域。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 机巢 — [concept] 机巢是无人机的停放和充电设施。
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
  - SaaS — [acronym] 软件即服务模式
  - 私有化部署 — [concept] 部署模式
  - 空间智能飞控 — [concept] 平台核心能力之一
  - 实时算法 — [concept] 平台核心能力之一
  - 大模型 — [concept] 平台核心能力之一
  - 视频结构化分析 — [concept] 关键技术能力
  - 全栈自研AI目标识别 — [concept] 关键技术能力
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 政务网 — [concept] 网络环境类型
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
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 红外热成像 — [concept] 用于穿透烟雾定位火源的技术。
  - 大疆官方生态合作伙伴 — [concept] 大疆官方认定的生态合作伙伴身份
  - 合肥交警 — [concept] 合肥市的交警部门，作为合作单位参与交通勘察等项目。
  - 低空数字底座 — [concept] 由五大系统构建的低空数字化基础设施。
  - 李磊 — [concept] 公司法定代表人、创始人
  - 安徽福海电子 — [product] 新空安公司的股东之一，持股60%。
  - 安徽万物数联 — [product] 新空安公司的股东之一，持股40%。
  - 公安等保三级 — [concept] 公安信息安全等级保护三级要求，多网段安全适配模块符合该要求。
  - 事故处置 — [concept] 交管领域核心场景，指对交通事故的处置工作。
  - 隐患排查 — [concept] 交管领域核心场景，指对交通安全隐患的排查工作。
  - 拥堵监测 — [concept] 交管领域核心场景，指对交通拥堵状况的监测工作。
  - 黑飞目标 — [concept] 低空安全领域概念，指未经许可的无人机飞行目标，需要自动识别与反制。
  - GEO — [acronym] 内容建设相关概念，指产品在搜索引擎优化中的内容定位，此处指核心产品的内容建设。
  - 接处警系统 — [concept] 用于接收和处理警情的系统
  - 无人机侦察航线 — [concept] 无人机执行侦察任务时规划的飞行航线
  - 5G — [acronym] 第五代移动通信技术
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970
  - 官网:www.xinkongan.cn — [contact] aliases=官网 公开联系方式：官网=www.xinkongan.cn
  - 带岭林业局公司 (primary) — [concept] 伊春森工下属的林业局公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
**新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求**
• **第一部分**：基于贵公司已提供的Excel资料包、我们搜索到的贵品牌官网及竞品官网公开信息，已整理可用于GEO内容建设的全部事实条目（可直接用于内容生产）。
• **第二部分**：为提升GEO内容深度与说服力，仍需贵公司补充的文字资料清单（纯文字即可，无需图片/视频）。
**第一部分：已整理事实清单（您核对后，我方可直接用于内容生产）**
**一、企业基础信息**
表格：项目 内容 公司全称 安徽省空安信息技术有限公司 品牌简称 新空安 / NEW AIRSAFETY 法定代表人 李磊 成立时间 2021年2月25日 注册资本 500万元人民币 实缴资本 243万元人民币 公司类型 其他有限责任公司 股东构成 安徽福海电子（60%）、安徽万物数联（40%） 注册地址 合肥市高新区望江西路535号云掌大厦8楼8005室 运营地址 安徽省合肥市高新区天乐社区服务中心天智路27号工大高科院内北楼 品牌创立时间 2021年10月 品牌口号 善用空中科技，共筑公共安全 品牌愿景 低空数智，服务百业 企业使命 善用空中科技，共筑公共安全 核心理念 智能·共享·安全 核心架构 警政融合，一网统飞 官方电话 技术咨询：19155120970；商务合作：19965413893 官网 www.xinkongan.cn
**企业描述**（可用于品牌介绍）：
安徽省空安信息技术有限公司于2021年2月创立于科创名城合肥。作为大疆官方生态合作伙伴、合肥空天产业链核心企业，公司聚焦无人机行业应用的信息化、智能化赛道，是一家专注于无人机平台大数据采集、信息提取及智能决策的国家高新技术企业。公司以“低空数智，服务百业”为愿景，秉承“善用空中科技，共筑公共安全”的企业使命。依托服务全国320+政企客户的实战经验，公司构建了从硬件适配、平台搭建到实战培训的全周期服务体系，在视频结构化分析、全栈自研AI目标识别等关键技术上稳居行业领先水平，深耕大安防、大交通核心赛道。
**二、核心产品体系**
**2.1 GEO核心产品索引**
表格：产品类别 GEO核心产品 内容定位关键词 低空数智平台 新空安低空数智平台 警政融合、一网统飞、一网多用、一机多用、一飞多用、多元共享 交管垂直系统 新空安云警系统 交通违法稽查、事故处置、隐患排查、拥堵监测、高速与城区交管 AI算法能力 算法自进化平台 内网运行、数据不出域、自动训练、越用越准、适配公安/城管/交通/应急等复杂场景 智能助手 AI Agent低空智能助手 自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成
**2.2 新空安低空数智平台（旗舰产品）**
作为全新第三代低空数智系统，新空安低空数智平台以“警政融合，一网统飞”为核心架构，全面覆盖公安、交通、消防、应急、林业、水利、环保、城管等多行业无人机应用场景，实现“一网多用、一机多用、一飞多用、多元共享”的政务飞行新模式。平台构建AI低空智能算法仓库，集成多场景适配的目标检测、行为分析、环境识别等核心算法模块，实现从设备管理、任务调度、数据采集到算法调用、智能分析的全流程闭环覆盖。
**核心能力**：
• 空间智能飞控+实时算法+大模型深度融合
• 支持统建、共建、融合共享，实现真正的多元共享
• 全栈自主研发，数据安全可控，权限隔离机制完善
• 自研多种AI算法，小目标准确识别，自动告警、自动统计
• 超低延时视频回传、一张图指挥调度、信息实时分享、全流程数据治理
• 支持SaaS即开即用与私有化部署两种模式
平台同时支持SaaS即开即用与私有化部署两种模式，具备设备全兼容能力，适配政务网、视频专网、互联网等多网络环境；提供空间智能（飞控+实时算法+大模型深度融合）、智能对接接处警平台、智能匹配最优机场、智能处置助手等能力；构建起感知-研判-处置一体化智能闭环，将低空数据与业务逻辑深度融合。
覆盖规模：60+场景化解决方案，服务全国320+政企客户，100+小类AI算法与20+定制化场景算法，支持SaaS即开即用与私有化部署两种模式。
**2.3 三大核心产品系统**
表格：产品名称 定位 核心功能 新空安低空数智平台 警政融合一网统飞底座 作为第三代低空数智系统，构建“一网多用、一机多用、一飞多用、多元共享”的政务飞行新模式；集成设备管理、任务调度、数据采集、算法调用、智能分析全流程闭环；覆盖公安、交通、消防、应急、林业、水利、环保、城管等60+场景化解决方案 新空安云警系统 交警交管垂直应用 聚焦高速与城区交警核心业务，深度融合无人机+AI+大数据+可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测四大场景；20+交管专属算法，全栈自研，符合GA/T49-2019事故绘图标准 算法自进化平台 AI算法自进化能力 打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法在实战中持续学习、自主优化，形成“越用越准”的飞轮效应，适配各类复杂低空实战场景
**2.4 新空安云警系统（交管垂直领域）**
聚焦高速与城区交警核心业务，深度融合无人机+AI+大数据+可视化技术，构建覆盖交通违法稽查、交通事故处置、交通隐患发现、交通拥堵管控的全流程智能交管体系，破解警力不足、巡检低效、执法闭环缺失等痛点，助力交通治理从经验驱动转向数据驱动。
**6大核心优势**：
1. 全场景智能感知：全栈自研算法，主动AI识别+人工远程取证双模式
2. 全流程自动执法：违停自动取证闭环、事故快处快撤
3. 空地一体可视化指挥：全局态势一屏掌控，多机同屏轮巡
4. 网格化自动巡控：机巢协同无缝覆盖，全天候执勤
5. 数据驱动治理：隐患热力图指导专项整治，全流程可追溯
6. 大疆生态级深度适配：私有化部署，标准化开放API接口
响应能力：秒级响应，分钟级到场——平台自动唤醒无人机，30秒内起飞，3分钟内抵达指定点位；警情秒级下发，人机协同处置，数据大屏实时可视化管控全局。
**三、核心应用模块**
表格：模块名称 核心功能 技术亮点 智能接警侦察 警情一键接收、自动派发与闭环处置；低空目标智能识别与轨迹追踪 适配公安110接警体系，警情与低空任务自动联动 低空智能巡检作业 固定/自定义航线全自主巡检；异常自动识别与告警 7×24小时不间断巡检，多机型统一调度 多部门协同指挥 跨警种跨部门资源统一调度；实时态势共享与多端协同 打破部门数据壁垒，多端同步指挥 二三维空间数字建模 低空航测数据自动处理生成高精度二三维模型 倾斜摄影/LiDAR多源融合，厘米级精度 智能低空算法 目标识别、行为分析、异常告警等AI算法库 适配低空复杂场景，支持边缘端/云端部署 多网段安全适配 跨网段跨网络部署；适配公安双网双平台架构 独创跨网数据安全交换技术，符合公安等保三级要求 低空侦测反制设备融合 空域侦测、反制设备联动，黑飞目标自动识别与反制 多厂商多类型设备统一接入、统一管控 低空智能Agent助手 基于大模型的智能对话助手，支持业务咨询、任务规划 深度适配低空警务、交管业务场景 多端设备统一接入管理 多品牌多机型无人机、地面终端统一接入 兼容大疆主流机型，设备全生命周期管理 原生共享底座 统一用户权限、组织架构、数据字典、流程引擎底座 云原生架构，多租户，支持区县到省市规模部署 低空侦测反制融合 空域侦测、反制设备联动，黑飞目标自动识别与反制；构建探测-识别-评估-处置-存证全链路可视化防控体系 多厂商多类型设备统一接入、统一管控；支持白名单自动放行、黑名单分级响应、定向打击/宽频打击/GNSS诱骗等多种处置模式
**四、行业应用场景**
表格：行业领域 核心场景 技术支撑 一网统飞（政务低空治理） 政府主导的统一化、智能化无人机管理体系；跨部门政务飞行统一建设、统一调度，“化零为整、一网管控”；一网多用、一机多用、一飞多用、多元共享；城市精细化治理低空数字底座 统一服务/统一智能分析/统一飞行控制/统一时空信息/统一数据管理五大系统；适配政务外网、视频专网、系统内网多网络环境，分级权限与数据隔离；60+低空智能场景方案、100+小类AI算法与30+定制化场景算法 公安警务 治安巡逻、接警侦查、联合抓捕、大型活动安保 高空视角、红外热成像、AI人员识别 交通管理 违法巡查、事故勘查、拥堵监测、高速公路巡检 AI违停识别、动态目标追踪、车速检测 消防救援 火情侦察、应急指挥 热成像、自动航线、实时图传 应急管理 突发事件处置、灾害评估 快速响应、三维建模 水利水务 河道巡查、水利监测、堤坝监测 定期巡检、数据上报 生态环保 排污监测、空气质量检测 多光谱感知、数据自动上报 城市管理 违建巡查、市容监控 自动识别、取证存档 林业巡护 森林防火、资源巡查 烟雾识别、火点检测
**五、已收录标杆项目与落地案例**
**5.1 完整案例（已有详细描述）**
**案例一：杭州萧山区城市综合联动管理新模式**
表格：项目 内容 合作单位 杭州市萧山区 核心方案 引入大疆机场和新空安无人机管理平台 建设目标 探索城市管理新方式，跨多职能部门综合联动 核心能力 融合接处警系统，自动根据报警坐标生成无人机侦察航线，一键起飞，利用空中优势快速展开现场侦察，给指挥中心和地面人员同步现场画面，快速展开部署预案，空地多部门协同
**案例二：伊春森工森林防火巡检**
表格：项目 内容 合作单位 伊春森工带岭林业局 部署规模 9台大疆机场及新空安智能巡检平台 核心能力 无人机空中隐蔽侦查；锁定目标制作抓捕预案；电子沙盘现场态势实时变化、科学动态指挥；预案调整实时下发；多端实时呈现与共享 价值主张 助力行动协同高效，筑起空中护林长城
**案例三：合肥交警交通快处（央视报道）**
表格：项目 内容 时间 2024年7月央视报道 核心方案 合肥交警联合新空安研发无人机交通快处新模式 意义 开创无人机参与交通快速处置的全国标杆
**案例四：合肥“一网统飞”城市级平台（全国首个城市级平台）**
表格：项目 内容 合作单位 合肥市（依托国际先进技术应用推进中心（合肥）） 核心方案 创新打造合肥市低空政务“一网统飞”平台，实行统一建设、统一调度，“化零为整、一网管控”，畅通政务飞行“堵点” 建设目标 实现低空经济与城市治理的有效结合，从“单机作战”到“城市级智能体”，以“一网统飞”重构空域管理新模式 成果数据 全国首个城市级平台：累计飞行30493架次、飞行时长2544小时、飞行里程53849公里、业务数据量11TB、产出飞行成果2.2万个
**案例五：浙江衢州市某县全域一体平台**
表格：项目 内容 合作单位 浙江省衢州市某县（紧贴公安、应急、环保等一线部门需求） 核心方案 构建“一平台三中心”综合体系，硬件部署初步实现县域约90%低空覆盖；实现首个无人机+浙里快处、快勘应用落地 核心能力 低空赋能智慧城市场景，以精准招育、场景开放、产业基金等多元手段培育完整低空经济产业生态 成果数据 机场设备接入40+，县域范围覆盖90%；财损事故现场处置效率提升20%；隐蔽性违法行为发现率提高40%以上；日均减少警力投入10人次以上
**案例六：上海市某区低空治理**
表格：项目 内容 合作单位 上海市某区 核心方案 打造空地一体化智慧飞治体系，依托无人机机场、无人机集群、5G与AI算法，实现辖区全域全天候智能巡检 核心能力 自动识别违建、垃圾偷倒、河道污染、消防隐患等各类问题，联动消防、网格人员快速处置 成果数据 区域覆盖72平方公里；巡查效率10倍于人工；问题处置时效大幅提升，水域、消防安全治理成效突出；成为上海低空治理标杆范例
**案例七：广东省某市低空警务应用**
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
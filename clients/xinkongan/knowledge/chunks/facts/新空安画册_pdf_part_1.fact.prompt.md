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

Document: 新空安画册.pdf [part 1]

Known glossary terms (reference these as subjects):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 合肥空天产业链 — [concept] 合肥市空天产业相关的产业链，公司为核心企业。
  - 无人机平台大数据采集 — [concept] 公司业务方向，指对无人机平台产生的大数据进行采集。
  - 信息提取 — [concept] 公司业务方向，指从数据中提取有用信息。
  - 智能决策 — [concept] 公司业务方向，指基于数据做出智能决策。
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 风云系统 — [product] aliases=风云 新空安平台发布的三大系统之一，用于多部门多设备跨区域联合行动。
  - 雷电系统 — [product] aliases=雷电 公司2021年发布的三大核心系统之一。
  - 磐石系统 — [product] aliases=磐石 公司2021年发布的三大核心系统之一。
  - 大疆生态 — [concept] 大疆的合作伙伴生态系统，公司于2022年加入。
  - 通用航空经营资质 — [concept] 从事通用航空业务所需的资质。
  - 无人机机场接处警全自动侦察系统 — [product] aliases=接处警全自动侦察系统 新空安开发的系统，对接公安110接处警体系，实现警情自动派发、无人机自动侦察。
  - 等保三级 — [concept] 信息安全等级保护三级认证。
  - 华为鲲鹏兼容性认证 — [concept] aliases=华为鲲鹏兼容认证 华为针对其鲲鹏处理器平台的产品兼容性认证
  - 智飞融合管理系统 — [product] 公司上线的管理系统。
  - 民用无人驾驶航空器运营合格证 — [concept] aliases=无人驾驶航空器运营合格证 中国民用航空局颁发的证书，允许运营民用无人驾驶航空器。
  - 低空智能识别算法 — [concept] aliases=低空算法,智能低空算法 模块，提供目标识别、行为分析、异常告警等AI算法库，适配低空复杂场景，支持边缘端/云端部署。
  - 长三角低空经济智库 — [concept] aliases=长三角低空经济专家智库 长三角地区的低空经济智库，公司专家成为其成员。
  - 第三代低空数智平台 — [product] 公司迭代的第三代平台。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 空中之翼 — [product] 合肥交警联合新空安打造的无人机应用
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
  - 多模态大模型算法接入 — [concept] 平台接入大模型算法，支持自定义识别目标和实时调整识别规则。
  - 算法自进化平台 — [product] aliases=AlgorithmSelf-Evolution AI算法自进化能力平台，打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法持续学习与自主优化。
  - 低空数智算法工厂 — [product] 用于生成和管理低空数智算法的工厂或平台。
  - 一网统飞服务器 — [product] 用于统一管理飞行任务的服务器。
  - 公安算法应用 — [product] 应用于公安部门的算法应用。
  - 交管算法应用 — [product] 应用于交通管理部门的算法应用。
  - 环保算法应用 — [product] 应用于环保部门的算法应用。
  - 水利算法应用 — [product] 应用于水利部门的算法应用。
  - 公安业务系统 — [product] 公安部门的业务系统。
  - 交通业务系统 — [product] 交通部门的业务系统。
  - 环保业务系统 — [product] 环保部门的业务系统。
  - 水利业务系统 — [product] 水利部门的业务系统。
  - 车流量检测 — [concept] aliases=车流量监测 监测车流量的算法或功能。
  - 高速异常巡查 — [concept] 对高速公路异常情况进行巡查。
  - 应急车道占用 — [concept] 检测应急车道被占用的算法或功能。
  - 市容整治 — [concept] 对市容环境进行整治的算法或功能。
  - 秸秆焚烧 — [concept] 检测秸秆焚烧的算法或功能。
  - 森林防火 — [concept] 用于森林防火的算法或功能。
  - 车辆违法监测 — [concept] 监测车辆违法行为的算法或功能。
  - 道路隐患排查 — [concept] aliases=道路隐患智能排查 自动识别路面抛洒物、坑洼裂缝、动物闯入，实时告警并闭环处置的排查能力
  - 消防通道占用 — [concept] 检测消防通道被占用的算法或功能。
  - 人员聚集检测 — [concept] 检测人员聚集的算法或功能。
  - 工地监管 — [concept] 对工地施工进行监管的算法或功能。
  - 河堤养护 — [concept] 对河堤进行养护的算法或功能。
  - 防盗巡查 — [concept] 用于防盗的巡查算法或功能。
  - 自进化引擎 — [concept] 算法自进化平台内置的自动化闭环能力组件，实现数据采集-标注-训练-发布全链路自动化
  - 全域感知 — [concept] 以无人机为天空之眼开展全域巡航，网格化覆盖高速路网与城区街巷的感知能力
  - 智能识别 — [concept] 交管专属AI算法快速初筛警情，搭配多模态大模型二次复核的识别能力
  - 事前预防风险前置 — [concept] 道路隐患智能排查、非法闯入主动预警、拥堵态势感知等事前预防能力
  - 事中处置高效管控 — [concept] 交通违法稽查、交通事故快处、交通秩序劝导等事中处置能力
  - 事后追溯全链可查 — [concept] 视频离线分析、数据资产化管理、全流程合规审计等事后追溯能力
  - 全栈自研AI算法 — [concept] 20+交管专属算法全栈自研，覆盖交通违法、事故、隐患、拥堵四大类场景
  - 全自动执法闭环 — [concept] 违停连续取证、压线自动抓拍、合规水印叠加、违法数据自动上传的非现场执法全流程自动化
  - 国标级事故勘察 — [concept] 符合GA/T49-2019道路交通事故现场绘图标准，自动生成勘察图的能力
  - 智能指挥调度 — [concept] 支持航线自主绘制/自动生成，警情秒级下发、人机协同处置的指挥调度能力
  - 多模态大模型 — [concept] 用于二次复核警情，精准过滤误报的大模型
  - 飞轮效应 — [concept] 算法精度随实战数据持续迭代优化，形成越用越准的良性循环效应
  - 数据资产化管理 — [concept] 执法素材分类归档、多维度检索，自动生成飞行报告与业务统计数据的资产管理方式
  - 全流程合规审计 — [concept] 操作、设备、告警日志全程记录，执法过程可追溯、可核验、可复盘的审计能力
  - 视频离线分析 — [concept] 后台逐帧解析巡航视频，精准追溯复杂违法的分析能力
  - 非法闯入主动预警 — [concept] 全时段检测行人/非机动车闯入高架、高速，提前预警防范恶性交通事故的预警能力
  - 拥堵态势感知 — [concept] 联动路况数据动态监测，从被动响应转为主动预判的拥堵感知能力
  - 交通违法稽查 — [concept] 覆盖违停、压线、未礼让行人、未戴头盔等20+场景，自动完成合规取证与证据上传的稽查能力
  - 交通事故快处 — [concept] AI自动识别事故，分钟级响应出警，标准化现场勘察绘图的快速处置能力
  - 交通秩序劝导 — [concept] 空地协同智能劝导违规行为，规范路面通行秩序的劝导能力
  - 交通治理数据资产 — [concept] 归集全业务数据形成的交通治理数据资产
  - 低空业务 — [concept] 面向低空全业务场景的业务领域
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 态势感知 — [concept] 态势感知是指对现场状况、设备状态等进行实时感知和监控。
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 联合行动 — [concept] 一种协同处置模式，可关联反制设备并支持一键反制。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 多元共享 — [concept] 平台功能概念，指多源共享
  - 实时算法 — [concept] 平台核心能力之一
  - 大模型 — [concept] 平台核心能力之一
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 交通管理 — [concept] 行业应用场景，涵盖违法巡查、事故勘查、拥堵监测、高速公路巡检。
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 联合行动系统 — [product] 风云系统升级后的功能，支持多部门多设备跨区域联合行动。
  - 人流量算法 — [concept] 新空安新增的算法，用于检测人流量。
  - 大疆官方生态合作伙伴 — [concept] 大疆官方认定的生态合作伙伴身份
  - 软件著作权 — [concept] 软件著作权，一种知识产权保护形式
  - 安全应急解决方案TOP50 — [concept] aliases=2024安全应急解决方案TOP50 德本智库评选的安全应急解决方案行业排名榜单。
  - 公安领域机器人典型应用 — [concept] aliases=公安领域机器人典型应用场景 公安部与工信部联合评选的公安领域机器人典型应用场景。
  - 软件产品证书 — [concept] 软件产品认证证书，证明软件产品的合法性和质量。
  - 大数据企业认证 — [concept] 大数据企业资质认证。
  - 车辆检测 — [concept] 检测车辆的低空AI算法
  - 红外车辆检测 — [concept] 基于红外技术的车辆检测算法。
  - 工程车辆检测 — [concept] 用于检测工程车辆的算法。
  - 高速应急车道占用检测 — [concept] 用于检测高速应急车道被占用的算法。
  - 无人机+高速管理 — [concept] 一种将无人机应用于高速管理的模式或场景。
  - 隐患排查 — [concept] 交管领域核心场景，指对交通安全隐患的排查工作。
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 高速应急车道 — [concept] 高速公路应急车道
  - 抛洒物 — [concept] 道路上抛洒的物体
  - 水体异常 — [concept] 水体异常情况
  - 烟火 — [concept] 烟火检测
  - 安徽低空经济领域重点创新成果 — [concept] 安徽省评选的低空经济领域重点创新成果，属于省级荣誉。
  - 流动摊位检测 — [concept] 用于检测流动摊位的算法。
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970
  - 官网:www.xinkongan.cn — [contact] aliases=官网 公开联系方式：官网=www.xinkongan.cn
  - 带岭林业局公司 (primary) — [concept] 伊春森工下属的林业局公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 目录 CONTENTS
当城市治理从地面延伸至低空 
当警务执法从被动响应转向主动防控 
当一次飞行即可服务多个部门 
低空经济已来 
未来正在发生
01
ABOUT US关于我们
02
PRODUCT TECHNOLOGY产品技术
03
SCENARIO CASES场景案例
## 公司简介
安徽省空安信息技术有限公司于2021年创立于科创名城合肥。作为大疆官方生态合作伙伴、合肥空天产业链核心企业，公司聚焦无人机行业应用的信息化、智能化赛道，是一家专注于无人机平台大数据采集、信息提取及智能决策的国家高新技术企业。
大疆生态合作伙伴DJI Ecosystem Partner
## 发展历程
新空安 2021 年正式成立，同年发布风云、雷电、磐石三大核心系统；2022 年入局大疆生态，取得通用航空经营资质，落地全国首家无人机机场接处警全自动侦察系统，完成多部门联合行动系统升级。
2023 年公司通过等保三级、华为鲲鹏兼容认证、国家级高新技术企业认定，适配大疆机场2并上线智飞融合管理系统，业务拓展至林业巡检、大型活动安保等场景。
2024 年公司拿下无人驾驶航空器运营合格证，入选合肥低空经济重点企业，持续迭代低空智能识别算法，覆盖交通、城管、林业、应急等多领域，落地全国多地政企项目，多次获央视及大疆官方案例推荐，团队专家成为长三角低空经济智库。
2025 年发展再提速，持续适配大疆全系无人机硬件、迭代第三代低空数智平台与新空安云警系统，丰富高速巡检、应急安防等自研算法；牵头打造合肥 “空中之翼”、全国首个无人机+高速管理示范场景，上线全国标杆 “一网统飞” 低空政务平台，受邀亮相世界无人机大会、警博会等行业盛会，迎来国家发改委等众多机构考察交流，全面深耕低空经济政务、交通、警务、应急多领域落地应用。
 
 月 
产品入选安徽低空经济领 
域重点创新成果
## 企业使命善用空中科技共筑公共安全
我们将无人机、人工智能、物联网与空域管理技术深度融合，构建空地一体的智慧治理神经中枢，让每一次飞行都产生价值，让每一份数据都赋能决策。
## 企业愿景低空数智 服务百业
打造中国领先的低空数智平台服务商，推动政务飞行从"部门割据"走向"一网统管"，从"单点应用"迈向"多元共享"，让低空经济真正成为新质生产力的重要引擎。
企业价值观
以奋斗者为本
共创客户价值
## 资质认证
软件著作权
质量体系、安全等级
软件产品证书
合作共建
统信、海光、鲲鹏、麒麟技术认证
大数据企业认证
# CORPORATE HONORS
企业荣誉
产品方案在大疆生态官网行业生态目录中
位列首位
产品方案在 2024 安全应急解决方案TOP50 中排行
第 6名
获安徽低空经济领域重点创新成果交警行业应用
唯一入选
产品应用场景荣获公安部与工信部联合颁发的公安领域机器人典型应用
前 10 名
## 02 产品技术PRODUCT TECHNOLOGY
一网多用 一机多用一飞多用 多元共享
低空警务一张图 一屏管全部多部门联勤联动 协调同空域作业
模块化功能组件 全流程线上化AI算法仓库 30+标准化算法
## 安全可信化
接警安全设置 飞行安全检测国产化适配 私有化本地部署
## 运维生态化
市场化服务体系 “1+N”运维网络政府购买服务 数据增值分成模式
## 新空安低空数智平台
Low-Altitude Digital Intelligence Platform
公司自主研发第三代“新空安低空数智平台”，建设AI低空智能算法仓库，集成多场景适配的目标检测、行为分析、环境识别等核心算法模块，可实现从设备管理、任务调度、数据采集到算法调用、智能分析的全流程闭环覆盖，为多领域解决方案落地提供核心技术载体，构建起完善的无人机行业应用生态系统。
研发团队潜心高质量行业大数据的获取、传输、处理及应用，擅长多场景、多环境、多视角、多目标的图像与视频处理技术，专攻特定目标的发现、检测和识别，为客户低空业务提供核心技术赋能。
## 低空智能场景化解决方案
空间智能：飞控+实时算法+大模型深度融合一飞多用：高效利用设备资源多元共享：支持统建、共建、融合共享
## 应急接警快速抵达
智能对接：可以自动对接接处警平台智能匹配：智能匹配最优机场，快速到达智能处置：针对现场情况提供智能处置助手
## 软硬组合一站式服务体系
设备全兼容，支持多部署模式与多网络环境一站式运维服务，远程诊断、升级、保养全流程保障全域态势一屏统管，飞行、设备、任务可视化管控
## 二、三维建模标注
快速生成二维影像 / 三维实景模型，还原真实场景模型上直接标注目标、测量数据，结果自动存档多期模型叠加对比，直观呈现变化，辅助研判
## 智能
构建感知-研判-处置一体化智能闭环，将低空数据与业务逻辑深度融合，实现复杂场景自主响应。 
支持任务动态调度与路径优化，可根据现场情况自动调整执行策略，提升任务效率与精准度。 
提供场景化决策辅助，将识别结果转化为可落地的处置建议，助力一线快速判断与行动。
## 共享
打造清晰的资源共享体系，让机场、设备等资源在多部门、多层级间按需流转，实现价值最大化。 
适配多样化建设模式，无论是集中统筹还是多方共建，都能实现资源高效复用，避免重复投入。 
推动数据成果跨场景复用，一次采集的数据可支撑多类业务需求。
## 安全
构建覆盖系统、数据、飞行的全维度安全防护体系，从架构到业务流程，均满足政务场景合规要求。 
实现权限与数据精细化管控，不同主体的使用边界清晰，数据流转全程可追溯、可审计。 
兼顾飞行合规与数据安全，既保障空域内规范执行，也为敏感信息提供可靠防护支撑。
## 易用
以一线业务场景为核心设计操作流程，贴合用户习惯，降低学习使用成本，可快速上手。 
支持功能灵活组合与配置，用户可根据自身业务需求搭建专属工作流，避免冗余功能干扰。 
简化任务执行全流程操作，从触发到成果输出实现轻量化处理，让系统真正服务于业务效率提升。
## 一网多用
基于新空安低空数智平台，提供符合各政府部门低空飞行业务场景的服务和应用，整合各部门的优势资源，实现多种政务服务的整合与共享，提供跨部门、跨层级的综合性服务，打破信息孤岛，实现跨部门的信息互联互通。
公安部门
交通部门
环保部门
公安算法应用
水利部门
一网统飞服务器
公安业务系统
交管算法应用
低空数智算法工厂
环保算法应用
水利算法应用
交通业务系统
智能化多元应用场景
环保业务系统
水利业务系统
## 一飞多用
当多场景需求集中在一个区域时，在单次飞行任务航线中划分不同场景任务航段，根据需求，在不同航段设置相应航点动作，配置不同AI算法，提升设备使用效能。
一次飞行，多项需求数据全采，各取所需
车流量监测
高速异常巡查
应急车道占用
市容整治
秸秆焚烧
森林防火
车辆违法监测
道路隐患排查
消防通道占用
人员聚集检测
工地监管
河堤养护
防盗巡查
防溺水巡查
河道污染巡查
## 一机多用
7:00 - 9:00
车流量检测 事故检测与处置
9:00 - 12:00
12:00 - 17:00
漂浮物检测 安全帽佩戴检测
17:00 - 22:00
违停算法违建算法
22:00 - 3:00
使用场景
人流量算法事故检测
烟火算法、工程车辆算法、高速安全算法
同一机场
河道环保巡检、违建巡检、工地施工巡检
车辆违停巡逻、消防通道巡检、数字城市建模
夜晚高速巡检、夜晚渣土车巡检、夜晚防火巡逻
交警部门
环保、城管、水利部门
交警、资源、消防部门
交警、特警部门
城管、林业、消防部门
## 一机多用
公安部门
交管部门
计划任务下发
环保部门
任务列表/设备状态
水利部门
临时调用设备
任务重新安排/跳过/告警
各部门设备多样化接入，任务计划与设备状态公开，各部门统筹分配设备，避免资源浪费和资源不足。
设备接入部门拥有设备的运维控制权，其他部门在设备空闲时间可按需申请使用。
应急飞行任务可临时调用空闲设备，系统自动计算并重新安排/直接跳过冲突任务，同时通知到任务单位。
## AI 智能算法仓库
新空安自研30+AI识别算法，覆盖交通、安防、环保等多领域，支持机载端实时识别和云端深度分析，并在不断持续扩展中……
## 公共安全类
人员检测
红外人员检测
船舶检测
红外车辆检测
车辆检测
烟火检测
钓鱼人员检测
水面人员检测
人流量计数
人员聚集检测
交通管理类
……
工地安全监测
佩戴头盔检测
非机动车检测
车速检测
高速应急车道占用检测
抛洒物检测
路面缺陷检测
红外事故检测
红外车速检测
车流量计数
道路事故检测
综合治理类
流动摊位检测
垃圾检测
工程车辆检测
牲畜检测
红外码流算法
大模型算法
可见光码流算法
水体异常检测
请简单描述想要搜索目标的特征，多个目标用“；”隔开
……
目标搜索
推荐
漂浮物检测
……
## 多模态大模型算法接入
平台深度接入大模型算法，在直播监控与远程控制界面支持自定义算法识别目标，无需提前固化配置；
可依托实时直播画面，根据现场实战需求灵活调整识别规则，实现边看边调、边调边识别，快速适配临时警情、突发巡检等个性化研判场景，让算法识别精准匹配一线实战需求。
依托大模型对算法自动识别的异常结果进行二次复核与智能研判，精准过滤误报、核验真实隐患，大幅提升异常识别准确率，避免无效告警。
## 算法自进化平台
打破传统算法固化困境，内置自进化引擎，实现数据采集-标注-训练-发布全链路自动化，形成 “越用越准” 的飞轮效应；算法精度随实战数据持续迭代优化，适配各类复杂实战场景，精准捕捉每一个目标，解决传统算法对复杂环境适配差的痛点。
## 全域感知
以无人机为 “天空之眼” 开展全域巡航，网格化覆盖高速路网与城区街巷，彻底消除执法盲区，实现全路段、全时段无死角管控。
## 智能 识别
交管专属 AI 算法快速初筛警情，搭配多模态大模型二次复核，精准过滤误报，保障执法研判合规、精准、可信。
## 事前预防风险前置
道路隐患智能排查：自动识别路面抛洒物、坑洼裂缝、动物闯入，实时告警并闭环处置，把风险消灭在萌芽。
非法闯入主动预警：全时段检测行人/非机动车闯入高架、高速，提前预警防范恶性交通事故。
拥堵态势感知：联动路况数据动态监测，从 “被动响应” 转为 “主动预判”，提前疏导路网压力。
## 事中处置高效管控
交通违法稽查：覆盖违停、压线、未礼让行人、未戴头盔等20+场景，自动完成合规取证与证据上传。
交通事故快处：AI自动识别事故，分钟级响应出警，标准化现场勘察绘图，快速撤场降低二次事故风险。
交通秩序劝导：空地协同智能劝导违规行为，规范路面通行秩序，提升市民出行安全意识。
归集全业务数据形成交通治理数据资产，推动交管管理从经验驱动，全面转向数据驱动的科学决策模式。
触发警情即自动启动取证、合成、归档流程，全流程无需人工干预，打造 “发现 — 取证 —处置” 的完整执法闭环。
## 事后追溯全链可查
视频离线分析：后台逐帧解析巡航视频，精准追溯实线变道等复杂违法，补齐非现场执法短板。
数据资产化管理：执法素材分类归档、多维度检索，自动生成飞行报告与业务统计数据。
全流程合规审计：操作、设备、告警日志全程记录，执法过程可追溯、可核验、可复盘。
交通违法
精准取证 高效管控规范交通秩序
## 交通隐患
全面排查 主动预警消除安全风险
交通事故
快速处置 精准勘察提升通行效率
## 交通拥堵
动态监测 科学疏导保障道路畅通
## 全栈自研AI 算法
20 + 交管专属算法全栈自研，覆盖交通违法、事故、隐患、拥堵四大类场景，深度适配高速与城区实战需求。
## 全自动执法闭环
违停连续取证、压线自动抓拍、合规水印叠加、违法数据自动上传，非现场执法全流程自动化。
## 国标级事故勘察
符合GA/T49-2019 道路交通事故现场绘图标准，自动生成勘察图，比例尺误差＜10cm，证据规范有效。
智能指挥调度
支持航线自主绘制 / 自动生成，警情秒级下发、人机协同处置，数据大屏实时可视化管控全局。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
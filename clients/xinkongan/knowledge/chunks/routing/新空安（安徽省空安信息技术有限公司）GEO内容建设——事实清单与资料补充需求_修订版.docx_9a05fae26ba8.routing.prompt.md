You route parsed business documents before knowledge extraction.

Make one decision for the whole document. Do not select individual paragraphs or
table rows.

Choose exactly one mode:
- "brief": A single-record evidence document. Its graph value is only the broad
  fact that something was granted, registered, issued, tested, assessed, passed,
  or otherwise recorded. This normally includes patent certificates, compliance
  certificates, licences, awards, registration extracts, and test or assessment
  reports. Many pages, models, standards, or raw numeric tables do not change
  this: summarize the record rather than extracting its procedural detail.
- "full": Preserve the original document when it explains reusable knowledge or
  contains many independently useful entries. This includes company structure or
  introduction, product and technical explanations, capabilities, business
  processes, customer cases, comparisons, strategy, contact directories, lists,
  mapping tables, and specification matrices.

Use filename, title, and headings as strong hints, but confirm against the
content sample. The deciding question is simple:
- If one or two sentences can faithfully state the document's overall record,
  choose "brief".
- If the document's value lies in its explanation or in its individual entries,
  choose "full".

For "brief":
- Write 1 or 2 concise factual sentences in the document language.
- State only the subject, document type, and core result, scope, issuer, status,
  date, or identifier when present.
- For a test report, state what was tested and the stated scope or outcome; do
  not copy raw measurements, instrument settings, frequency scans, or boilerplate.
- Describe the record broadly. Do not enumerate every covered model, standard,
  measurement, or table value unless one is necessary to identify the record.
- Do not return a title alone.
- Do not invent, interpret, or expand the source.
- Keep every organization name, product name, trademark, model, standard,
  certificate number, and date in its exact literal source spelling and script.
  Do not translate, transliterate, correct, normalize, or shorten named objects.
- Include one to three exact supporting source excerpts in "evidence". Each
  excerpt must be copied verbatim from the supplied sample, with no ellipsis.

For "full", return an empty brief and evidence array.

Return ONLY valid JSON:
{"mode":"full|brief","document_type":"...","brief":"...","evidence":["..."],"reason":"..."}

---

Filename: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx
Document title: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版
Headings:
- （文档开头）

---BEGIN CONTENT SAMPLE---
[Page: 1]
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

[... middle omitted ...]

序号为30；软件全称为新空安智能巡查取证系统软件；登记号为2022SR0789338；开发完成日期为2022-06-20。
序号为31；软件全称为新空安无人机音视频推流安卓系统软件；登记号为2021SR1818632；开发完成日期为2021-11-22。
序号为32；软件全称为新空安无人机飞手端安卓系统协同软件；登记号为2021SR1818581；开发完成日期为2021-11-22。
序号为33；软件全称为新空安无人机PC客户端综合管理系统软件；登记号为2021SR0938971；开发完成日期为2021-06-23。
序号为34；软件全称为新空安无人机飞手端安卓系统软件；登记号为2021SR0882894；开发完成日期为2021-06-11。
表格27：
列包括：所需信息、填写区。
所需信息为创始人/CEO姓名及简介（教育背景、过往经历）；填写区为李磊：公司法定代表人、创始人，连续创业者，成功创办多家企业。大疆创新安徽S级代理商，锋豹科技创始人，B端产品10年销售管理，任总经理，销售、市场、生态部门负责人。
所需信息为核心技术带头人姓名及研究方向；填写区为黄超超：信息工程专业博士、国家科技进步二等奖、军队科技进步二等奖、三等奖获得者、B端10年产品设计管理经验、曾获得南京市高层次人才引进 任产品、技术服务部门负责人、2024年12月荣任长三角低空经济专家智库专业领域专家。 顾正海：国防科大网络工程专业硕士、军队科技进步一等奖、二等奖、三等奖获得者、连续创业者、B端6年系统研发管理经验、任研发、测试部门负责人。2024年12月荣任长三角低空经济专家智库专业领域专家；。
所需信息为博士团队人数及毕业院校；填写区为国防科技大学。
所需信息为研发团队总人数；填写区为40人。
表格28：
列包括：所需信息、填写区。
所需信息为公司画册/产品手册PDF（用于提取文字内容）；填写区为另附。
所需信息为媒体报道标题及链接列表；填写区为已知媒体报道线索：①2024年7月央视报道合肥交警联合新空安研发无人机交通快处新模式； ②圆象低空产业观察《空中交警出圈！“新空安低空数智平台+交管垂直方案”入选安徽低空经济省级重点成果》（2026-04-26，yuanxiangsky.com/N/1131.html）； ③百度百科“新空安”词条； ④巢湖防汛、政务综合飞行、大型安保活动等案例多次获大疆行业应用推荐； ⑤大疆行业应用官网生态方案目录收录新空安无人机管理平台（enterprise.dji.com/cn/ecosystem/kongan-xinkong）。。
所需信息为融资事件（如有，提供时间、轮次、金额）；填写区为无融资历史记录；股东为安徽福海电子（60%）、安徽万物数联（40%），无外部机构融资。。
所需信息为标准制定参与情况（如有，提供标准名称、类别）；填写区为无。
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
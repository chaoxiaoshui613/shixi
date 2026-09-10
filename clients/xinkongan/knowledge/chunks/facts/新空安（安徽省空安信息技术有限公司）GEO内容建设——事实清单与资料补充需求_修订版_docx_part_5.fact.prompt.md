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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 5]

Known glossary terms (reference these as subjects):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 风云系统 — [product] aliases=风云 新空安平台发布的三大系统之一，用于多部门多设备跨区域联合行动。
  - 雷电系统 — [product] aliases=雷电 公司2021年发布的三大核心系统之一。
  - 大疆生态 — [concept] 大疆的合作伙伴生态系统，公司于2022年加入。
  - 无人机机场接处警全自动侦察系统 — [product] aliases=接处警全自动侦察系统 新空安开发的系统，对接公安110接处警体系，实现警情自动派发、无人机自动侦察。
  - 长三角低空经济智库 — [concept] aliases=长三角低空经济专家智库 长三角地区的低空经济智库，公司专家成为其成员。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 目标检测 — [concept] AI算法模块，用于识别目标。
  - 一网多用 — [concept] 一种多部门共享资源和服务的模式，实现跨部门信息互联互通。
  - 一飞多用 — [concept] 在一次飞行任务中划分不同航段，配置不同算法，实现多种数据采集。
  - 一机多用 — [concept] 同一机场在不同时间段执行多种任务，提高设备使用效能。
  - 算法自进化平台 — [product] aliases=AlgorithmSelf-Evolution AI算法自进化能力平台，打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法持续学习与自主优化。
  - AIAgent低空智能助手 — [product] aliases=AIAgent,AIAgentAssistant,低空智能Agent助手,智能Agent 基于大模型的智能对话助手，支持自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成。
  - 多模态大模型 — [concept] 用于二次复核警情，精准过滤误报的大模型
  - 飞轮效应 — [concept] 算法精度随实战数据持续迭代优化，形成越用越准的良性循环效应
  - 交通违法稽查 — [concept] 覆盖违停、压线、未礼让行人、未戴头盔等20+场景，自动完成合规取证与证据上传的稽查能力
  - 统计报表自动生成 — [concept] 系统自动生成可视化统计报表的功能模块
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 态势感知 — [concept] 态势感知是指对现场状况、设备状态等进行实时感知和监控。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 机巢 — [concept] 机巢是无人机的停放和充电设施。
  - 联合行动 — [concept] 一种协同处置模式，可关联反制设备并支持一键反制。
  - 双网双平台 — [concept] 公安网与移动警务网双网络双平台的架构，实现安全合规与业务协同。
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 巢湖 — [concept] 安徽省的湖泊，巡检对象
  - 多元共享 — [concept] 平台功能概念，指多源共享
  - 大模型 — [concept] 平台核心能力之一
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 城市管理 — [concept] 行业应用场景，涵盖违建巡查和市容监控。
  - 无人机交通快处新模式 — [concept] 合肥交警联合新空安研发的无人机参与交通快速处置的新模式
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 新空安智能巡查取证系统软件 — [product] aliases=智能巡查取证系统 新空安推出的全国上线系统，用于智能巡查和取证。
  - 软件著作权 — [concept] 软件著作权，一种知识产权保护形式
  - 中汇通航 — [product] aliases=杭州中汇通航航空科技有限公司 竞品之一，侧重警用无人机管控与防御反制集成
  - 警用无人机管控 — [concept] 警用无人机管控业务领域
  - 合肥交警 — [concept] 合肥市的交警部门，作为合作单位参与交通勘察等项目。
  - 基于低空高精度技术的交通事故全景还原系统 — [product] 基于低空高精度技术还原交通事故全景的系统软件。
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
  - 李磊 — [concept] 公司法定代表人、创始人
  - 黄超超 — [concept] 新空安公司的核心技术带头人，信息工程专业博士，国家科技进步二等奖获得者，长三角低空经济专家智库专家。
  - 顾正海 — [concept] 新空安公司的核心技术带头人，国防科大网络工程专业硕士，军队科技进步一等奖获得者，长三角低空经济专家智库专家。
  - 大疆创新 — [product] 无人机品牌，新空安为其安徽S级代理商
  - 锋豹科技 — [product] 李磊创办的企业
  - 东南飞视 — [product] 竞品之一，侧重城市管理、基层治理巡检
  - 风筝线 — [product] aliases=大翼航空 竞品之一，大翼航空旗下，强在低空监视与侦测反制
  - 靖安科技 — [product] 竞品之一，侧重国防/态势感知与大模型智能体指控
  - 山东博远 — [product] aliases=博远 竞品之一，有“一网统飞”数字监管平台
  - 安徽福海电子 — [product] 新空安公司的股东之一，持股60%。
  - 安徽万物数联 — [product] 新空安公司的股东之一，持股40%。
  - 大疆行业应用 — [product] 大疆的行业应用品牌，收录新空安平台
  - 事故处置 — [concept] 交管领域核心场景，指对交通事故的处置工作。
  - 隐患排查 — [concept] 交管领域核心场景，指对交通安全隐患的排查工作。
  - 拥堵监测 — [concept] 交管领域核心场景，指对交通拥堵状况的监测工作。
  - GEO — [acronym] 内容建设相关概念，指产品在搜索引擎优化中的内容定位，此处指核心产品的内容建设。
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 智飞系统 — [product] 新空安推出的智能巡检系统。
  - 烟火 — [concept] 烟火检测
  - 基于无人机的高速公路智能巡检及异常状态处理方法 — [concept] 一项发明专利，涉及无人机高速公路巡检
  - 一种基于无人机协同交通安全智能化引导方法 — [concept] 一项发明专利，涉及无人机协同交通安全引导
  - 交管垂直方案 — [product] 新空安公司针对交通管理领域的垂直解决方案。
  - 新空安无人机音视频推流安卓系统软件 — [product] 新空安公司的一款无人机音视频推流安卓系统软件，已登记软件著作权。
  - 新空安无人机飞手端安卓系统协同软件 — [product] 新空安公司的一款无人机飞手端安卓系统协同软件，已登记软件著作权。
  - 新空安无人机PC客户端综合管理系统软件 — [product] 新空安公司的一款无人机PC客户端综合管理系统软件，已登记软件著作权。
  - 新空安无人机飞手端安卓系统软件 — [product] 新空安公司的一款无人机飞手端安卓系统软件，已登记软件著作权。
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970
  - 官网:www.xinkongan.cn — [contact] aliases=官网 公开联系方式：官网=www.xinkongan.cn
  - 带岭林业局公司 (primary) — [concept] 伊春森工下属的林业局公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
上文：处填写“暂不公开”即可，不影响其他内容的整理。
**四、知识产权清单（★★）**
29项软件著作权的完整清单（**不需要证书扫描件**，提供以下文字信息即可）：
表格：序号 软件全称 登记号 开发完成日期 1 新空安云警系统 2026SR0610851 2026-05-20 2 融合多模态大模型的异常检测处置平台 2025SR1927750 2025-10-09 3 基于多机场共享协作的空域协同管理系统 2025SR1927367 2025-10-09 4 基于跨组织数据共享的低空资源管控系统 2025SR1927748 2025-10-09 5 新空安低空数智平台 2025SR1256062 2025-07-15 6 基于空中指挥调度的交通勤务管理系统 2025SR0169108 2025-01-24 7 基于智能航拍技术的交通违规取证执法平台 2025SR0159508 2025-01-23 8 基于低空高精度技术的交通事故全景还原系统 2025SR0159499 2025-01-23 9 新空安堤坝管涌识别系统 2025SR0127578 2025-01-20 10 新空安基于无人机图像识别技术的船舶识别算法软件 2024SR1882008 2024-11-25 11 新空安基于无人机图像识别技术的人员识别算法软件 2024SR1878687 2024-11-25 12 新空安基于MQTT协议的航线管理系统 2024SR1487232 2024-10-10 13 新空安基于国标GB28181协议的设备管理系统 2024SR1487242 2024-10-10 14 新空安基于RABC模型的人员管理系统 2024SR1483638 2024-10-09 15 新空安基于无人机图像识别技术的车辆识别算法软件 2024SR1461112 2024-09-30 16 新空安基于无人机图像识别技术的目标识别平台 2024SR1455593 2024-09-29 17 新空安基于无人机图像识别技术的烟火识别算法软件 2024SR1430963 2024-09-26 18 新空安无人机管理系统 2023SR1285817 2023-10-24 19 新空安无人机管理联合行动-风云SE平台 2023SR0818886 2023-07-06 20 新空安无人机管理联合行动-风云政企平台 2023SR0818885 2023-07-06 21 新空安无人机管理接警侦查-雷电系统 2023SR0796749 2023-07-04 22 新空安无人机管理智能巡检-智飞系统 2023SR0796752 2023-07-04 23 新空安无人机联合行动人员APP 2023SR0153524 2023-01-29 24 新空安无人机联合行动软件 2023SR0153525 2023-01-29 25 新空安无人机特勤协作APP 2023SR0153522 2023-01-29 26 新空安无人机接警侦查软件 2023SR0142088 2023-01-28 27 新空安无人机飞行服务管理软件 2022SR0846095 2022-06-24 28 新空安无人机飞行服务采购软件 2022SR0813464 2022-06-22 29 新空安无人机飞行服务审批软件 2022SR0795444 2022-06-21 30 新空安智能巡查取证系统软件 2022SR0789338 2022-06-20 31 新空安无人机音视频推流安卓系统软件 2021SR1818632 2021-11-22 32 新空安无人机飞手端安卓系统协同软件 2021SR1818581 2021-11-22 33 新空安无人机PC客户端综合管理系统软件 2021SR0938971 2021-06-23 34 新空安无人机飞手端安卓系统软件 2021SR0882894 2021-06-11
*如有发明专利、实用新型专利或商标注册，也请提供类似格式的文字清单。*【已查询补充】发明专利：已申请10项（4项已授权）——已授权：
①基于无人机机巢的路段违停车辆智能取证方法及系统（2024-10-11授权）；
②基于巡逻需求的无人机高速公路智能巡检方法及系统（2025-11-07授权）；
③基于无人机机巢的高速交通事故现场处理方法及系统（2026-07-17授权）；
④基于无人机的高速公路智能巡检及异常状态处理方法（2026-07-17授权）。
实质审查/公布中：一种基于无人机协同交通安全智能化引导方法、
一种无人机智能拍摄巡查方法、
基于无人机机巢的无人机高速公路巡检时的车辆测速方法等。
商标：“新空安”已在09、11、12、35、38、42类注册。
**五、团队背景文字信息（★）**
表格：所需信息 填写区 创始人/CEO姓名及简介（教育背景、过往经历） 李磊：公司法定代表人、创始人，连续创业者，成功创办多家企业。大疆创新安徽S级代理商，锋豹科技创始人，B端产品10年销售管理，任总经理，销售、市场、生态部门负责人 核心技术带头人姓名及研究方向 黄超超：信息工程专业博士、国家科技进步二等奖、军队科技进步二等奖、三等奖获得者、B端10年产品设计管理经验、曾获得南京市高层次人才引进 任产品、技术服务部门负责人、2024年12月荣任长三角低空经济专家智库专业领域专家。 顾正海：国防科大网络工程专业硕士、军队科技进步一等奖、二等奖、三等奖获得者、连续创业者、B端6年系统研发管理经验、任研发、测试部门负责人。2024年12月荣任长三角低空经济专家智库专业领域专家； 博士团队人数及毕业院校 国防科技大学 研发团队总人数 40人
**六、竞品对比素材（★）**
5家竞品（东南飞视、风筝线、靖安、博远、中汇通航）：
• 竞品尚未覆盖的场景或功能短板
• 对东南飞视：东南飞视侧重城市管理、基层治理巡检（浙江54台机巢、79个场景）；新空安优势在于警政融合全场景覆盖（公安+交管+政务一网统飞）、全栈自研算法与算法自进化平台、大疆生态深度适配。
• 对风筝线（大翼航空）：风筝线强在低空监视与侦测反制多源硬件融合；新空安强在行业应用平台层（接处警、巡检、交管执法闭环）与60+场景化解决方案。
• 对靖安科技：靖安侧重国防/态势感知与大模型智能体指控、融资超两亿；新空安侧重警政融合的实战落地与“平台+数据+服务”全周期体系，客户实战案例更聚焦于政务与交管。
• 对山东博远：博远有“一网统飞”数字监管平台、20余款载荷与50余种算法；新空安差异在于交管垂直应用（云警系统）、合肥“一网统飞”全国样板先发落地、以及AI Agent与算法自进化能力。
• 对中汇通航：中汇侧重警用无人机管控与防御反制集成（14省150+项目）；新空安差异在于飞行作业+反制监测一体化的双网双平台架构、以及交管违法取证执法闭环能力。
竞品尚未覆盖/新空安独有的能力点：算法自进化平台、AI Agent低空智能助手、云警系统交管垂直全流程执法闭环、合肥“一网统飞”改革样板、全国首家无人机机场接处警全自动侦察系统。
**七、其他（★）**
表格：所需信息 填写区 公司画册/产品手册PDF（用于提取文字内容） 另附 媒体报道标题及链接列表 已知媒体报道线索：①2024年7月央视报道合肥交警联合新空安研发无人机交通快处新模式； ②圆象低空产业观察《空中交警出圈！“新空安低空数智平台+交管垂直方案”入选安徽低空经济省级重点成果》（2026-04-26，yuanxiangsky.com/N/1131.html）； ③百度百科“新空安”词条； ④巢湖防汛、政务综合飞行、大型安保活动等案例多次获大疆行业应用推荐； ⑤大疆行业应用官网生态方案目录收录新空安无人机管理平台（enterprise.dji.com/cn/ecosystem/kongan-xinkong）。 融资事件（如有，提供时间、轮次、金额） 无融资历史记录；股东为安徽福海电子（60%）、安徽万物数联（40%），无外部机构融资。 标准制定参与情况（如有，提供标准名称、类别） 无
表格1：
列包括：项目、内容。
项目为公司全称；内容为安徽省空安信息技术有限公司。
项目为品牌简称；内容为新空安 / NEW AIRSAFETY。
项目为法定代表人；内容为李磊。
项目为成立时间；内容为2021年2月25日。
项目为注册资本；内容为500万元人民币。
项目为实缴资本；内容为243万元人民币。
项目为公司类型；内容为其他有限责任公司。
项目为股东构成；内容为安徽福海电子（60%）、安徽万物数联（40%）。
项目为注册地址；内容为合肥市高新区望江西路535号云掌大厦8楼8005室。
项目为运营地址；内容为安徽省合肥市高新区天乐社区服务中心天智路27号工大高科院内北楼。
项目为品牌创立时间；内容为2021年10月。
项目为品牌口号；内容为善用空中科技，共筑公共安全。
项目为品牌愿景；内容为低空数智，服务百业。
项目为企业使命；内容为善用空中科技，共筑公共安全。
项目为核心理念；内容为智能·共享·安全。
项目为核心架构；内容为警政融合，一网统飞。
项目为官方电话；内容为技术咨询：19155120970；商务合作：19965413893。
项目为官网；内容为www.xinkongan.cn。
表格2：
列包括：产品类别、GEO核心产品、内容定位关键词。
产品类别为低空数智平台；GEO核心产品为新空安低空数智平台；内容定位关键词为警政融合、一网统飞、一网多用、一机多用、一飞多用、多元共享。
产品类别为交管垂直系统；GEO核心产品为新空安云警系统；内容定位关键词为交通违法稽查、事故处置、隐患排查、拥堵监测、高速与城区交管。
产品类别为AI算法能力；GEO核心产品为算法自进化平台；内容定位关键词为内网运行、数据不出域、自动训练、越用越准、适配公安/城管/交通/应急等复杂场景。
产品类别为智能助手；GEO核心产品为AI Agent低空智能助手；内容定位关键词为自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成。
表格3：
列包括：产品名称、定位、核心功能。
产品名称为新空安低空数智平台；定位为警政融合一网统飞底座；核心功能为作为第三代低空数智系统，构建“一网多用、一机多用、一飞多用、多元共享”的政务飞行新模式；集成设备管理、任务调度、数据采集、算法调用、智能分析全流程闭环；覆盖公安、交通、消防、应急、林业、水利、环保、城管等60+场景化解决方案。
产品名称为新空安云警系统；定位为交警交管垂直应用；核心功能为聚焦高速与城区交警核心业务，深度融合无人机+AI+大数据+可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测四大场景；20+交管专属算法，全栈自研，符合GA/T49-2019事故绘图标准。
产品名称为算法自进化平台；定位为AI算法自进化能力；核心功能为打通数据采集、智能标注、模型训练、效果评测、一键发布全链路，实现目标检测算法在实战中持续学习、自主优化，形成“越用越准”的飞轮效应，适配各类复杂低空实战场景。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
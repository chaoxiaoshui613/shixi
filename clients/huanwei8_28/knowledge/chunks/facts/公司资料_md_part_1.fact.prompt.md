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

Document: 公司资料.md [part 1]

Known glossary terms (reference these as subjects):
  - 合肥 — [concept] 安徽省省会城市，文档描述其城市发展背景
  - 安徽环城科技有限公司 — [product] aliases=HuanchengTechnology,环城科技 公司全称，专注于城乡人居环境治理的大数据应用服务商
  - 城乡人居环境治理 — [concept] 公司业务领域，指对城乡人居环境进行综合管理和改善
  - 大数据应用服务商 — [concept] 公司定位，指利用大数据技术提供应用服务的供应商
  - 人工智能 — [concept] aliases=AI 一种模拟人类智能的技术领域，文中指用于环卫监管的AI技术。
  - 物联网 — [concept] aliases=IoT 物联网技术的简称，指通过信息传感设备实现物物相连的网络
  - 机器学习 — [concept] 技术领域，指让计算机自动学习的技术
  - 云计算 — [concept] 技术领域，指通过网络提供计算资源的模式
  - 行为AI — [concept] 技术领域，指分析人类行为的人工智能技术
  - 城市管家 — [product] 产品/服务，指城市综合管理解决方案
  - 道路保洁 — [concept] 业务领域，指道路清洁维护工作
  - 垃圾收转运 — [concept] 业务领域，指垃圾收集和转运工作
  - 垃圾转运 — [concept] aliases=垃圾运输 将垃圾从产生地运往处理地的过程。
  - 农环农厕管理 — [concept] 业务领域，指农村环境和农厕管理工作
  - 环卫超脑智慧平台 — [product] aliases=环卫超脑,环卫超脑V1.4,超脑平台 利用智能手表采集心率和体表温度，实现高温预警和科学排班的智慧平台。
  - 视觉识别算法 — [product] aliases=AI巡查员 用于识别道路清扫、垃圾桶满溢等情况的AI算法，也称AI巡查员
  - 智能作业工牌 — [product] aliases=智能工牌 支持GPS/北斗定位、一键求救、跌倒报警、语音对讲等功能，专为一线环卫工人设计的工牌
  - 一线人员智能化考勤 — [product] 利用智能工牌与AI轨迹核验实现无感考勤、降低隐性人工成本的考勤方式
  - 城市管家综合解决方案 — [product] aliases=一网统管大物业 将道路保洁、垃圾收转运、绿化养护、公厕管护等业务统一管理的综合解决方案
  - 智能调度与路径优化算法 — [product] aliases=AI调度员 产品/技术，指用于智能调度和路径优化的算法，又称AI调度员
  - 高精度液位油感 — [product] 毫秒级捕捉油箱动态、自动记录加油、漏油/偷漏油报警的传感器
  - 电动保洁车作业管理 — [product] 监控快速保洁车、三轮保洁车行驶轨迹与停留时长的作业管理系统
  - 收运作业智慧监管 — [product] 根据区域地理、车辆历史作业等数据通过AI算法完善环卫智能收运作业的监管系统
  - 运营数据预测算法 — [product] aliases=AI精算师 产品/技术，指用于运营数据预测的算法，又称AI精算师
  - 车载AI车载摄像头 — [product] 自动抓拍道路漏扫、垃圾满溢、违规驾驶行为并通过边缘计算上传异常的车载摄像头
  - 边缘计算 — [concept] 技术概念，指在靠近数据源头的边缘侧进行计算
  - AIAgent — [concept] 技术概念，指人工智能代理
  - 大模型 — [concept] 技术概念，指大规模预训练模型
  - GPS — [acronym] 技术标准，指全球定位系统
  - 北斗定位 — [concept] 技术标准，指北斗卫星导航系统定位
  - 环卫全作业精细化管理 — [concept] 将人员排班、车辆维保、日常油耗等环卫作业环节进行精细化管理的系统方案
  - 公厕智慧监管 — [concept] 对公厕开放、保洁等作业进行智慧化监管的系统
  - 环卫数字化 — [concept] aliases=数字改造环卫 环卫管理从人工巡查和纸质报表向数字化管理转变的阶段
  - 县域环卫大数据考核平台 — [product] 满足县域环卫综合保洁招标要求、与市局系统数据接入的考核平台
  - 智慧环卫人员定位终端解决方案 — [product] 面向环卫工人作业质量精细化管理的人员定位终端解决方案
  - 道路清扫作业智慧监管系统 — [product] 对道路保洁作业进行全流程监管的智慧环卫系统
  - 保洁人员智慧监管系统 — [product] 实现对保洁人员到岗时间收集、在岗状态抽查等管理的系统
  - 智慧环卫产品 — [concept] 公司产品分类名称
  - 云平台 — [product] aliases=数字化平台,智慧化环卫平台,智慧平台,智慧环卫 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 洒水车 — [concept] 用于洒水作业的环卫车辆类型。
  - 摄像头 — [concept] 安装在车辆上用于采集图像数据的设备。
  - 抓拍 — [concept] 实时视频功能之一，用于视频抓拍了解情况
  - 对讲 — [concept] 实时视频功能之一，用于与驾驶员实时沟通
  - 作业质量 — [concept] 作业的质量指标
  - 轨迹 — [concept] 车辆行驶的路径记录。
  - 环卫工人 — [concept] aliases=城市的美容师 从事城市清洁工作的工人，是高温作业的主要暴露群体。
  - 算法模型 — [concept] 基于环卫作业场景建立的数学模型，用于AI分析。
  - 合肥小环物联科技有限公司 (primary) — [product] aliases=小环物联 公司简称，指代合肥小环物联科技有限公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# 安徽环城科技有限公司 — 官网企业资料
> 数据来源：http://www.cnhctek.com（2026-08-28 采集）
## 企业概况
企业概况 Huancheng Technology 安徽环城科技有限公司 环城科技是一家专注于城乡人居环境治理的大数据应用服务商。公司一直致力于城乡人居环境综合管理场景，建立算法模型，深度融合人工智能、物联网、机器学习、云计算、行为AI 等多维技术矩阵，实现城乡人居环境管理数据应用覆盖，包含城市管家、道路保洁、垃圾收转运、垃圾转运、农环农厕管理等。
## 企业文化
企业文化 数据部名师培训
## 联系我们
联系我们 HOTLINE 400-6060-729（转3号线） E-mail jinbuzhang@cnhctek.com PHONE NUMBER 13355517987 (金部长) ADRESS 合肥高新区创新产业园G4幢C座
## 网站首页
降本增效CCS 方案与资料库 欢迎访问环城科技资源中心。在这里，您可以直接在线查阅我们的核心落地方案、系统操作演示，以及来自一线环卫管理的实操经验。我们拒绝空洞的理论，只提供能帮您省钱、提效的实用工具。 1. 《环卫企业“零投资”降本方案》 内容简介： 详细拆解清扫保洁与垃圾清运业务中人员、车辆、油耗的核心成本项，并为您算清“效益分享”模式下，企业如何在不花一分钱硬件投入的情况下，实现利润增长。没有生涩难懂的技术词汇，全是一线能用得上的算账逻辑。 👉 [点击在线阅读完整方案] 📥 [获取 PDF 打印版] 2. “环卫超脑”系统实操与产品手册 内容简介： 告别枯燥的说明书！通过直观的图文和视频，带您了解“环卫超脑”后台到底长什么样。看看我们的系统是如何精确定位每一辆车、监控每一滴油、核实每一位保洁员出勤情况的。 ▶️ [观看系统后台操作演示视频] 📖 [在线查看图文版产品手册] 👷‍♂️ 3. 一线数字化实操指南与前沿动态 内容简介： 专为基层车队长、调度员以及一线管理者准备的“大白话”操作指南。在这里，您不仅能看到行业最新的数字化趋势，还能看到一线环卫工人与管理者是如何利用工具改变传统作业模式的真实故事。 🌐 [浏览行业动态与一线故事]
## 加入我们
招聘信息 收藏本站网站地图会员注册 触屏版 浏览手机站
### 智慧环卫产品
智慧环卫产品总览（22 项）： - 视觉识别算法 (AI巡查员) — 让环卫拥有“思考”的能力，从人工堆砌走向智能驱动 引言： 在传统的环卫管理中，想要知道路扫没扫干净、垃圾桶有没有满， - 智能作业工牌 — 智能作业工牌：支持GPS/北斗定位，具备一键求救、跌倒报警、语音对讲功能，轻便防水，专为一线环卫工人设计。 返回上一 - 一线人员智能化考勤 — 一线人员智能化考勤：利用智能工牌与AI轨迹核验，保洁员在不在岗、有没有去指定区域一目了然，实现无感考勤，降低隐性人工成本 - 城市管家综合解决方案: 一网统管大物业 — 城市管家综合解决方案 一网统管大物业 将道路保洁、垃圾收转运、绿化养护、公厕管护——四个原本分散割裂的业务，统一接 - 道路清扫与洒水监管 — 环卫超脑通过人工智能大数据算法，自我学习、自动分析洒水车作业情况，可以统计出洒水车的工作时间及洒水道路的里程数，并以曲线 - 智能调度与路径优化算法 (AI调度员) — 让环卫拥有“思考”的能力，从人工堆砌走向智能驱动 引言： 在传统的环卫管理中，想要知道路扫没扫干净、垃圾桶有没有满， - 环卫超脑的爆发————从监控到“协同” — 环卫超脑的爆发————从监控到“协同” 大模型正让环卫数字化从“看板”进化为“大脑”。AI Agent可以根据实时路 - 高精度液位油感 — 高精度液位油感：毫秒级捕捉油箱动态，加油自动记录，漏油/偷漏油瞬间报警，误差率极低。 返回上一步 打印此页 上 - 电动保洁车作业管理 — 电动保洁车作业管理：全面监控快速保洁车、三轮保洁车的行驶轨迹与停留时长，告别“盲目调度”，提升单车日常巡查效率。 电 - 收运作业智慧监管 — 环卫超脑，完善解决环卫智能收运作业的智慧环卫管理系统，根据区域地理特性、环卫车辆历史作业、投放时段等各种数据，通过AI算 - 运营数据预测算法 (AI精算师) — 让环卫拥有“思考”的能力，从人工堆砌走向智能驱动 引言： 在传统的环卫管理中，想要知道路扫没扫干净、垃圾桶有没有满 - 降本增效  让运营由虚入实 — 我们不再满足于“他在那”，而是关心“他省了多少”。精细化运营的核心在于对成本因子的毫秒级捕捉。 通过路径优化与异常油耗监 - 车载AI车载摄像头 — 车载AI车载摄像头：自动抓拍道路漏扫、垃圾满溢、违规驾驶行为，通过边缘计算直接将异常上传至系统后台。 返回上一步
- 环卫全作业精细化管理 — 环卫全作业精细化管理：将人员排班、车辆维保、日常油耗深度绑定。每天加了多少油、耗了多少油、车辆故障率如何，系统自动生成日 - 公厕智慧监管 — 公厕数量多、分布广、保洁人员是否按时开放公厕、是否按时保洁，只能靠“人盯人”式巡查和抽查考核等方式，费时费力，效果不明显 - 开启环卫数字化新阶段 — 告别“盲盒式”管理，开启环卫数字化新阶段 引言 过去，环卫管理往往依赖人工巡查和纸质报表，“车去哪了、人干没干 - 县域环卫大数据考核平台 — 本系统充分满足x县区环卫综合保洁招标文件中有关建设智慧环卫系统的要求，所搭建系统完全满足与市局系统的数据接入，系统具备环 - 全域城乡一体化收转运与考核方案 — 下沉市场/县域合作方案：针对农村及县域项目“点位分散、转运距离远”的特点，量身打造全域城乡一体化收转运与考核方案。
- 面向环卫工人作业质量的精细化管理端到端解决方案 — 智慧环卫人员定位终端解决方案  一、背景 环卫作业一线人员分布广、数量多，传统排班管理效率低，管理考核只能依靠“人 - 零投资“效益分享”降本增效合作方案 — 零投资“效益分享”降本路径：企业不出资，我们垫资建系统，用实打实省下来的油费、人工费和考核扣款共创利润。 返回上一步 - 道路清扫作业智慧监管系统 — 环卫超脑，智慧环卫综合管理系统通过互联网机制，对道路保洁作业进行全流程监管，让垃圾处理的成效直观展现在管理者面前，提升管 - 保洁人员智慧监管系统 — 环卫超脑环卫工人保洁管理系统主要是实现对保洁人员的管理。系统可实现对保洁员到岗时间及时收集、随时抽查保洁员当前是否在岗等
政府监管端 (G端)（7 项）： - 道路清扫与洒水监管 — 环卫超脑通过人工智能大数据算法，自我学习、自动分析洒水车作业情况，可以统计出洒水车的工作时间及洒水道路的里程数，并以曲线 - 收运作业智慧监管 — 环卫超脑，完善解决环卫智能收运作业的智慧环卫管理系统，根据区域地理特性、环卫车辆历史作业、投放时段等各种数据，通过AI算 - 公厕智慧监管 — 公厕数量多、分布广、保洁人员是否按时开放公厕、是否按时保洁，只能靠“人盯人”式巡查和抽查考核等方式，费时费力，效果不明显 - 县域环卫大数据考核平台 — 本系统充分满足x县区环卫综合保洁招标文件中有关建设智慧环卫系统的要求，所搭建系统完全满足与市局系统的数据接入，系统具备环 - 面向环卫工人作业质量的精细化管理端到端解决方案 — 智慧环卫人员定位终端解决方案  一、背景 环卫作业一线人员分布广、数量多，传统排班管理效率低，管理考核只能依靠“人 - 道路清扫作业智慧监管系统 — 环卫超脑，智慧环卫综合管理系统通过互联网机制，对道路保洁作业进行全流程监管，让垃圾处理的成效直观展现在管理者面前，提升管 - 保洁人员智慧监管系统 — 环卫超脑环卫工人保洁管理系统主要是实现对保洁人员的管理。系统可实现对保洁员到岗时间及时收集、随时抽查保洁员当前是否在岗等
企业运营端 (B端)（3 项）： - 一线人员智能化考勤 — 一线人员智能化考勤：利用智能工牌与AI轨迹核验，保洁员在不在岗、有没有去指定区域一目了然，实现无感考勤，降低隐性人工成本 - 电动保洁车作业管理 — 电动保洁车作业管理：全面监控快速保洁车、三轮保洁车的行驶轨迹与停留时长，告别“盲目调度”，提升单车日常巡查效率。 电 - 环卫全作业精细化管理 — 环卫全作业精细化管理：将人员排班、车辆维保、日常油耗深度绑定。每天加了多少油、耗了多少油、车辆故障率如何，系统自动生成日
智能硬件中心（3 项）： - 智能作业工牌 — 智能作业工牌：支持GPS/北斗定位，具备一键求救、跌倒报警、语音对讲功能，轻便防水，专为一线环卫工人设计。 返回上一 - 高精度液位油感 — 高精度液位油感：毫秒级捕捉油箱动态，加油自动记录，漏油/偷漏油瞬间报警，误差率极低。 返回上一步 打印此页 上 - 车载AI车载摄像头 — 车载AI车载摄像头：自动抓拍道路漏扫、垃圾满溢、违规驾驶行为，通过边缘计算直接将异常上传至系统后台。 返回上一步
AI算法服务（3 项）： - 视觉识别算法 (AI巡查员) — 让环卫拥有“思考”的能力，从人工堆砌走向智能驱动 引言： 在传统的环卫管理中，想要知道路扫没扫干净、垃圾桶有没有满， - 智能调度与路径优化算法 (AI调度员) — 让环卫拥有“思考”的能力，从人工堆砌走向智能驱动 引言： 在传统的环卫管理中，想要知道路扫没扫干净、垃圾桶有没有满， - 运营数据预测算法 (AI精算师) — 让环卫拥有“思考”的能力，从人工堆砌走向智能驱动 引言： 在传统的环卫管理中，想要知道路扫没扫干净、垃圾桶有没有满
综合解决方案（6 项）： - 城市管家综合解决方案: 一网统管大物业 — 城市管家综合解决方案 一网统管大物业 将道路保洁、垃圾收转运、绿化养护、公厕管护——四个原本分散割裂的业务，统一接 - 环卫超脑的爆发————从监控到“协同” — 环卫超脑的爆发————从监控到“协同” 大模型正让环卫数字化从“看板”进化为“大脑”。AI Agent可以根据实时路 - 降本增效  让运营由虚入实 — 我们不再满足于“他在那”，而是关心“他省了多少”。精细化运营的核心在于对成本因子的毫秒级捕捉。 通过路径优化与异常油耗监 - 开启环卫数字化新阶段 — 告别“盲盒式”管理，开启环卫数字化新阶段 引言 过去，环卫管理往往依赖人工巡查和纸质报表，“车去哪了、人干没干 - 全域城乡一体化收转运与考核方案 — 下沉市场/县域合作方案：针对农村及县域项目“点位分散、转运距离远”的特点，量身打造全域城乡一体化收转运与考核方案。
- 零投资“效益分享”降本增效合作方案 — 零投资“效益分享”降本路径：企业不出资，我们垫资建系统，用实打实省下来的油费、人工费和考核扣款共创利润。 返回上一步
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
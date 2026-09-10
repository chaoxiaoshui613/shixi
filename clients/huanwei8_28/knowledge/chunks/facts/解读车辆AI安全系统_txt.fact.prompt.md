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

Document: 解读车辆AI安全系统.txt

Known glossary terms (reference these as subjects):
  - 人工智能 — [concept] aliases=AI 一种模拟人类智能的技术领域，文中指用于环卫监管的AI技术。
  - 摄像头 — [concept] 安装在车辆上用于采集图像数据的设备。
  - 抓拍 — [concept] 实时视频功能之一，用于视频抓拍了解情况
  - 对讲 — [concept] 实时视频功能之一，用于与驾驶员实时沟通
  - 驾驶行为分析 — [concept] 实时视频功能之一，用于分析驾驶员工作状态
  - 环卫车辆AR安全系统 — [product] aliases=AR主动安全系统 专为环卫场景定制的AR主动安全系统产品
  - AR算法芯片 — [product] 运行AR算法的硬件芯片
  - 行车安全AI算法 — [concept] 为环卫定制的行车安全人工智能算法
  - 安全监控平台 — [product] 用于监控车辆安全状态的软件平台
  - 车辆安全管理系统 — [product] 用于管理车辆安全的管理系统
  - DSM价值行为分析 — [concept] aliases=DSM驾驶行为分析 基于DSM技术对驾驶行为进行分析的功能
  - DSM算法 — [concept] 用于识别驾驶行为的算法
  - 疲劳驾驶 — [concept] 驾驶员疲劳状态下驾驶的行为
  - BSD侧方盲区告警 — [concept] 针对侧方盲区的告警功能
  - BSD摄像头 — [product] 用于侧方盲区监控的摄像头
  - A大s功能 — [concept] aliases=A大4,A大s 一种高级驾驶辅助功能，文中指前向碰撞预警等
  - 安全监控界面 — [concept] 平台中用于实时监控车辆安全的界面
  - 告警信息 — [concept] 系统生成的关于异常或危险驾驶行为的提示信息
  - 报警处理 — [concept] 对告警信息进行介入处理的操作
  - 消息模板 — [concept] 预先设置好的用于报警处理的消息格式
  - 语音下发 — [concept] 通过语音方式下发指令或信息
  - TDS技术 — [concept] 用于语音播报的技术
  - 车载对讲机 — [product] 安装在车辆上的对讲设备
  - 数据分析 — [concept] 对告警数据进行分析以诊断问题
  - 安全培训 — [concept] 针对共性安全问题组织的培训
  - 批评教育 — [concept] 针对个性问题对驾驶员进行的教育
  - 合肥小环物联科技有限公司 (primary) — [product] aliases=小环物联 公司简称，指代合肥小环物联科技有限公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# 解读车辆AI安全系统
今天由我来介绍环卫车辆AR安全系统，这是一款专门为环卫场景定制的AR主动安全系统。一个产品要从三个方面来评价，呃，一是硬件，二是软件，三是平台。我们的硬件采用强劲的AR算法芯片来运行。内置软件是为环卫定制的行车安全AI算法，搭配安全监控平台一起使用，那现在在后装市场里已经是最好用的车辆安全管理系统了。现在我分别从硬件、软件和平台应用三个方面来介绍。首先来介绍一下DSM价值行为分析。那DSM驾驶行为分析功能是我们最重要的亮点之一。据交通部的数据显示，80%的交通事故都是由疲劳驾驶引起的。这是一个非常严峻的问题，而我们的DSM算法能够精准的识别疲劳驾驶、分神、玩手机、打瞌睡等问题。这样能够有效减少疲劳驾驶带来的安全隐患。针对环卫场景，我们是最精准的，比如行业水平是2.5，我们做到3.5。能够精准识别。司机扭头看后视镜。司机眼睛小。减少误报。呃，来降低干扰。其次，我们的BSD侧方盲区告警，嗯，这是反应最快的。一般的做法是通过高音喇叭提醒行人或非机动车，然而他们并不理会，事故照样会发生。那现在我们结合环卫车的特点。以极快的速度提醒驾驶员。我们的软件加上高性能的硬件。反应速度非常快，发现盲区，有行人第一时间提醒驾驶员，嗯，比如说图片抓拍是0.5秒，我们提醒驾驶员的速度比图片抓拍的还要快。那这么做的好处是避免交通事故的发生？那通过我们的实际调研，BSD摄像功能是最受驾驶员欢迎的，嗯，在下雨天的时候，驾驶员看不到两侧。我们的呃BSD摄像头就完美的解决了。最后说一下A大s功能，嗯，不得不说这是一个完全没有用的功能，虽然我们已经把A大s功能做到最好了，我仍然说它是最没用的功能。嗯，驾驶员也会这么认为的，嗯，比如说变换车道，有人超车，前车距离过近。车前方有行人或非机动车，这些报警，嗯，那这些报警，呃，驾驶员肉眼都可以看得到。可是我们还是把这些功能做到最好了，因为我们相信哪怕是万分之一的概率。A大4提醒了驾驶员，避免了一场事故就能挽救一个家庭，嗯，就能挽救一条生命。这也是我们坚持的理念，为客户提供更智慧、更安全的行车环境，零事故就是藏本忠孝。上面我说了3个最实用的环卫车辆安全解决方案。有了高性能的软硬件，要想打造一个零事故率的环卫车队，那这就需要一个一套好的平台和好的管理制度。那现在我给大家演示一下平台的操作，嗯，虽然这也是多余的，因为平台界面非常简单易用，但是它太好用了，我忍不住要给要给你介绍一下，首先我们看到的就是安全监控界面啊，这个界面主要针对的是适中管控。我们知道传统的监控要通过调取视频来检查驾驶员是否存在安全问题，呃，根本没有办法全覆盖。有了AI安全系统之后呢？当车辆发生异常或危险驾驶行为的时候。将自动把这个安全监呃监控界面上显示呃，告警信息，嗯，例如我们现在来点击屏幕中的任意一台车，在屏幕右边就会出现这台车最近几条告警信息。监控员可以播放视频，查看图片。来诊断是否需要介入，如果要介入处理，可以点击报警处理。选择事先设置好的消息模板。也可以自己输入文字。选择语音下发。一键处理。此时驾驶室就会收呃接收到语音播报，提醒驾驶员这里采用的是TDS技术，语音清晰流畅，也可以用车载对讲机进行喊话。如果要想打造零事故，离不开事后管理，事后管理离不开数据分析和诊断。那现在我们进入的是安全管理的界面，来看一看如何做诊断和分析。那我们可以选择时间，比如最近2天。点击查询。会显示出最近两天的全部告警信息。我们点击其中一条信息。嗯，查看视频图片，定位速度等信息来诊断是否有严重的违规行为。嗯，比如我们现在看到这条是系统判定为疲劳驾驶的事件，经过诊断可以判定这确实属于疲劳驾驶，在查询按钮的后面。导出Excel表格进行分析，找出共性问题和个性问题。对于共性的问题，可以组织驾驶员进行安全培训。对于个性的问题，可以对驾驶员进行批评教育。经过一段时间的整改，可以对管理成效进行进行评估。例如，对上月和本月数据进行对比，可以看到变化趋势。那这些行为有没有去改进？以上我们对环卫车辆AI安全系统的软硬件进行了初步介绍，更丰富的平台功能期待大家进行探索。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
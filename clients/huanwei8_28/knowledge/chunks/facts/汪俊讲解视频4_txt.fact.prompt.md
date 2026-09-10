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

Document: 汪俊讲解视频4.txt

Known glossary terms (reference these as subjects):
  - 道路保洁 — [concept] 业务领域，指道路清洁维护工作
  - 云平台 — [product] aliases=数字化平台,智慧化环卫平台,智慧平台,智慧环卫 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 洒水车 — [concept] 用于洒水作业的环卫车辆类型。
  - 摄像头 — [concept] 安装在车辆上用于采集图像数据的设备。
  - 标段 — [concept] 将作业区域划分成的不同区段
  - 作业云图 — [concept] 平台核心功能模块，用于查看作业区域、车辆分布和作业进度
  - 实时视频 — [concept] 平台核心功能模块，用于日常监管，包含抓拍、对讲、驾驶行为分析
  - 抓拍 — [concept] 实时视频功能之一，用于视频抓拍了解情况
  - 对讲 — [concept] 实时视频功能之一，用于与驾驶员实时沟通
  - 驾驶行为分析 — [concept] 实时视频功能之一，用于分析驾驶员工作状态
  - 南北标段 — [concept] 指环卫作业区域划分的南北两个标段。
  - 作业进度 — [concept] aliases=道路保洁作业进度 指道路保洁作业的完成进度状态。
  - 道路基本信息 — [concept] 道路的基础信息，如位置、属性等。
  - 作业要求 — [concept] 对环卫作业的具体要求或标准。
  - 当日额定趟数 — [concept] 当日规定的作业趟数标准。
  - 实际趟数 — [concept] 实际完成的作业趟数
  - 覆盖率 — [concept] 作业覆盖的完整程度指标
  - 作业路线 — [concept] 车辆执行作业的行驶路线。
  - 电子工牌 — [product] 用于采集信息的设备
  - 作业量 — [concept] 作业的数量指标
  - 作业质量 — [concept] 作业的质量指标
  - 作业行为 — [concept] 作业的行为指标
  - 督查考核 — [concept] 对环卫作业的督查和考核工作
  - 作业车辆 — [concept] 执行环卫作业的车辆。
  - 自动识别 — [concept] 系统自动识别车辆或对象的技术。
  - 轨迹 — [concept] 车辆行驶的路径记录。
  - 质量不达标 — [concept] 作业质量未达到标准的状态。
  - 疲劳驾驶 — [concept] 驾驶员疲劳状态下驾驶的行为
  - 报警处理 — [concept] 对告警信息进行介入处理的操作
  - 合肥小环物联科技有限公司 (primary) — [product] aliases=小环物联 公司简称，指代合肥小环物联科技有限公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# 汪俊讲解视频4
大家好，我是此次的讲解员汪俊。此次演讲的主题是智慧环卫，让城市更干净。随着城市建设的高速发展，智慧化平台能大大提升我们环卫部门对于环卫作业的监管。接下来由我为大家讲解平台的核心模块。我们可以看到平台上实时视频这个功能，这个功能主要有三个特点，用于我们日常监管。一抓拍。例如，市民李某来电反映洒水车违规作业，遇行人不避让。这个时候，我们就可以通过视频抓拍进行了解并解决。二兑奖。顾名思义，就是可以和驾驶员实时沟通，提高工作效率。三驾驶行为分析，我们在每辆车的驾驶室都安装了摄像头，可以实时观看驾驶员的工作状态。例如驾驶员抽烟。疲劳驾驶。打电话。我们可以通过对讲功能及时提醒驾驶员规范作业，避免安全事故的发生。接下来，我为大家讲解作业云图。通过作业云图的分析，我们可以直观的看到南北标段作业区域、车辆分布以及道路保洁的作业进度。不同颜色代表不同的作业进度，绿色代表已完成作业，橙色代表正在作业中，灰色代表未作业。点击某一条道路，可以查看分时段的作业次数。点击右侧，我们可以查看道路基本信息以及作业要求、当日额定趟数、实际趟数以及完整的覆盖率。点击作业车辆，查看作业路线。系统对车辆进行自动识别，每5秒更新一次轨迹。车辆在作业过程中，系统会每3分钟进行一次抓拍，并对抓拍的图片进行分析，比对是否有空或者质量不达标的情。我已经从事督查考核工作已经有两年多的时间了，在没有智慧化平台上线之前，我们的工作主要是依赖于线下巡查。现在利用电子工牌，车载等设备采集信息，我们可以对路段上的每辆车，每个驾驶员进行线上监管，从他们的作业量、作业质量、作业行为进行实时监控，然后报警处理。通过提高我们的监管时效性，这对于传统的督查考核来说都是质的变化与提升。利用我们精细化、智慧化的平台，更好的辅助我们的工作，为居民提供更加干净的城市环境。和更加美好的生活体验，感谢大家的聆听。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
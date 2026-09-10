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

Document: 王亚文讲解视频6(1).txt

Known glossary terms (reference these as subjects):
  - 道路保洁 — [concept] 业务领域，指道路清洁维护工作
  - 云平台 — [product] aliases=数字化平台,智慧化环卫平台,智慧平台,智慧环卫 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 标段 — [concept] 将作业区域划分成的不同区段
  - 作业云图 — [concept] 平台核心功能模块，用于查看作业区域、车辆分布和作业进度
  - 抓拍 — [concept] 实时视频功能之一，用于视频抓拍了解情况
  - 南北标段 — [concept] 指环卫作业区域划分的南北两个标段。
  - 作业进度 — [concept] aliases=道路保洁作业进度 指道路保洁作业的完成进度状态。
  - 道路基本信息 — [concept] 道路的基础信息，如位置、属性等。
  - 作业要求 — [concept] 对环卫作业的具体要求或标准。
  - 当日额定趟数 — [concept] 当日规定的作业趟数标准。
  - 覆盖率 — [concept] 作业覆盖的完整程度指标
  - 作业路线 — [concept] 车辆执行作业的行驶路线。
  - 环卫信息化建设引擎 — [concept] 指推动环卫行业信息化建设的核心动力或平台。
  - 分时段作业趟数 — [concept] 按时间段统计的作业次数。
  - 完成套数 — [concept] 已完成作业的套数。
  - 作业车辆 — [concept] 执行环卫作业的车辆。
  - 自动识别 — [concept] 系统自动识别车辆或对象的技术。
  - 轨迹 — [concept] 车辆行驶的路径记录。
  - 空保 — [jargon] 可能指空驶或未作业的状态，具体含义需结合上下文。
  - 质量不达标 — [concept] 作业质量未达到标准的状态。
  - 扫地机扫盘不落地 — [concept] 扫地机扫盘未接触地面的异常状态。
  - 水车喷洒力度不够 — [concept] 水车喷洒力度不足的异常状态。
  - 日台账 — [concept] 每日记录的台账数据。
  - 出车数据 — [concept] 车辆出勤的相关数据。
  - 组织机构 — [concept] 组织架构或部门结构。
  - 库蛙 — [product] 可能指某家公司的名称。
  - 上班时间 — [concept] 车辆或人员开始工作的时间记录。
  - 下班时间 — [concept] 车辆结束工作的时间。
  - 行驶里程 — [concept] 车辆行驶的总里程数。
  - 工出勤时长 — [jargon] 可能指工作出勤的时长，具体含义需结合上下文。
  - 工作时长 — [concept] 实际工作的时间长度。
  - 作业时长 — [concept] 执行作业的时间长度。
  - 合肥小环物联科技有限公司 (primary) — [product] aliases=小环物联 公司简称，指代合肥小环物联科技有限公司


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# 王亚文讲解视频6(1)
大家好，我是讲解人王亚文。今天我要讲解的内容是智慧环卫环卫信息化建设引擎。在城市化进程加速的今天，环卫工作作为城市管理的重要组成部分，其效率与质量直接关系到城市的面貌。随着信息技术的飞速发展，智慧环卫应运而生，成为推动环卫行业转型升级，提升城市管理水平的强大引擎。通过作业云图，我们可以直观看到南北标段的作业区域、车辆分布以及道路保洁作业进度，不同的颜色代表不同的进度，绿色表示已完成作业，橙色表示正在作业中，灰色代表尚未作业。点击。某条道路，我们可以查看分时段作业趟数，点击右侧可以查看道路基本信息以及作业要求、当日额定趟数、完成套数以及覆盖率。点击作业车辆查看作业路线，系统对车辆进行自动识别，每5秒更新一次轨迹。车辆在作业过程中，系统会每3分钟进行一次抓拍。对拍到的图片会进行自动分析是否有空保或存在质量不达标的行为，比方说，当出现扫地机扫盘不落地，水车喷洒力度不够时，系统会显示异常，这时我们会提醒公司加以改正并进行补扫，进入页面选择日台账。可以查看两家公司每日的出车数据，也可以通过组织机构选择公司查看相应数据。以库蛙为例，可以看到该公司所有车辆的上班时间、下班时间、行驶里程、工出勤时长、工作时长、作业时长等数据，通过数据的形式可以直观了解。各公司车辆的每日的出勤以及工作时长是否达到要求，最后这些信息都能通过导入下载至电脑备份查看。以上是关于出车台账的介绍，感谢大家的聆听。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
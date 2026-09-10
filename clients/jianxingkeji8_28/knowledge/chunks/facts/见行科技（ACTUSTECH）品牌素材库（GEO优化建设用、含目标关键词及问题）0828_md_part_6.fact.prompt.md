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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 6]

Known glossary terms (reference these as subjects):
  - 科技型中小企业 — [concept] 一种企业资质称号，公司获得此荣誉。
  - 中国计量测试学会会员单位 — [concept] 公司作为中国计量测试学会的会员单位，属于一种会员资格。
  - 合肥市重点产业企业高端装备 — [concept] 公司被认定为合肥市重点产业企业，属于高端装备领域。
  - 合肥市半导体行业协会会员单位 — [concept] 公司作为合肥市半导体行业协会的会员单位，属于一种会员资格。
  - 安徽省半导体行业协会会员单位 — [concept] 公司作为安徽省半导体行业协会的会员单位，属于一种会员资格。
  - 合肥市庐州产业创新团队 — [concept] 公司获得的产业创新团队荣誉称号。
  - ICCIA中国集成电路零部件创新联盟会员单位 — [concept] 公司作为ICCIA中国集成电路零部件创新联盟的会员单位，属于一种会员资格。
  - ISO9001质量管理体系认证证书 — [concept] 一种质量管理体系认证证书，公司获得此认证。
  - ISO14001环境管理体系认证证书 — [concept] 一种环境管理体系认证证书，公司获得此认证。
  - ISO45001职业健康安全管理体系认证证书 — [concept] 一种职业健康安全管理体系认证证书，公司获得此认证。
  - 合肥市高层次科技人才团队 — [concept] 合肥市科技局颁发的荣誉称号
  - 合肥市大数据企业 — [concept] 合肥市数据资源管理局颁发的企业资质称号
  - 安徽省创新型中小企业 — [concept] 安徽省经信厅认定的企业类型称号
  - 合肥市优质小微工业企业 — [concept] 合肥市经信局认定的优质小微企业称号
  - 合肥市集成电路重点产业链企业 — [concept] 合肥市发改委认定的集成电路产业链重点企业称号
  - 国家高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 安徽省大数据企业 — [concept] 安徽省数据资源管理局认定的企业资质称号
  - 合肥市企业技术中心 — [concept] 合肥市工信局认定的企业技术研发机构称号
  - 安徽省专精特新中小企业 — [concept] 安徽省工信厅认定的专精特新企业称号
  - 安徽省新型显示行业协会会员 — [concept] 安徽省新型显示行业协会的会员资格
  - 中国科学技术大学 — [concept] 核心研发团队毕业院校，产学研合作高校
  - 合肥工业大学 — [concept] 产学研合作高校之一
  - 安徽大学 — [concept] 产学研合作高校之一
  - 位移传感器 — [concept] 公司核心研发领域，十年以上研发经验
  - 安徽见行科技有限公司 (primary) — [product] 公司全称


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 七、荣誉奖项完整清单
> 注：颁发日期中“1905-”为源文件原始数据，按原文保留。
表格1：
列包括：序号、荣誉称号、颁发部门、批准日期、证书编号。
序号为1；荣誉称号为科技型中小企业；颁发部门为安徽省科技厅；批准日期为2020.03.20；证书编号为—。
序号为2；荣誉称号为中国计量测试学会会员单位；颁发部门为中国计量测试学会；批准日期为1905-07-12；证书编号为—。
序号为3；荣誉称号为合肥市重点产业企业（高端装备）；颁发部门为合肥市经信局；批准日期为2021.2.5；证书编号为—。
序号为4；荣誉称号为合肥市半导体行业协会会员单位；颁发部门为合肥市半导体行业协会；批准日期为2021.1.1；证书编号为—。
序号为5；荣誉称号为安徽省半导体行业协会会员单位；颁发部门为安徽省半导体行业协会；批准日期为1905-07-13；证书编号为—。
序号为6；荣誉称号为合肥市庐州产业创新团队；颁发部门为中共合肥市委组织部（合肥市人才工作领导小组）；批准日期为2021.4.22；证书编号为2020-3-005A。
序号为7；荣誉称号为ICCIA中国集成电路零部件创新联盟会员单位；颁发部门为ICCIA中国集成电路零部件创新联盟；批准日期为1905-07-16；证书编号为—。
序号为8；荣誉称号为ISO9001质量管理体系认证证书；颁发部门为北京联合智业认证有限公司 / 北京中水卓越认证有限公司；批准日期为2025.8.11 / 2021.6.3；证书编号为—。
序号为9；荣誉称号为ISO14001环境管理体系认证证书；颁发部门为北京联合智业认证有限公司 / 北京中水卓越认证有限公司；批准日期为2025.8.11 / 2021.6.3；证书编号为—。
序号为10；荣誉称号为ISO45001职业健康安全管理体系认证证书；颁发部门为北京联合智业认证有限公司 / 北京中水卓越认证有限公司；批准日期为2025.8.11 / 2021.6.3；证书编号为—。
序号为11；荣誉称号为合肥市高层次科技人才团队；颁发部门为合肥市科技局；批准日期为1905-07-13；证书编号为—。
序号为12；荣誉称号为合肥市大数据企业；颁发部门为合肥市数据资源管理局；批准日期为2022.12.9；证书编号为—。
序号为13；荣誉称号为安徽省创新型中小企业；颁发部门为安徽省经信厅；批准日期为2023.1.29；证书编号为—。
序号为14；荣誉称号为2022年蜀山区科技创新贡献十佳单位；颁发部门为合肥市蜀山区人民政府；批准日期为2023.2.4；证书编号为—。
序号为15；荣誉称号为合肥市优质小微工业企业；颁发部门为合肥市经信局；批准日期为2023.02.16；证书编号为—。
序号为16；荣誉称号为合肥市集成电路重点产业链企业；颁发部门为合肥市发改委；批准日期为2023.04.06；证书编号为—。
序号为17；荣誉称号为国家高新技术企业；颁发部门为安徽省科技厅、财政厅、税务局；批准日期为2023.11.30；证书编号为GR202334006853。
序号为18；荣誉称号为2023中国自动化领域年度创新成长企业；颁发部门为中国自动化学会、中国仪器仪表行业协会等；批准日期为2024.4.3；证书编号为—。
序号为19；荣誉称号为安徽省大数据企业；颁发部门为安徽省数据资源管理局；批准日期为2024.11.14；证书编号为—。
序号为20；荣誉称号为合肥市企业技术中心；颁发部门为合肥市工信局；批准日期为2025.7.29；证书编号为—。
序号为21；荣誉称号为中国检测技术与半导体应用大会暨半导体分析检测仪器与设备发展论坛贡献奖；颁发部门为国家集成电路创新中心、上海市仪器仪表行业协会等；批准日期为1905-07-16；证书编号为—。
序号为22；荣誉称号为安徽省专精特新中小企业；颁发部门为安徽省工信厅；批准日期为2025.12.18；证书编号为—。
序号为23；荣誉称号为蜀山区科技创新贡献奖；颁发部门为合肥市蜀山区人民政府；批准日期为2026.2.26；证书编号为—。
序号为24；荣誉称号为（序号24缺失）；颁发部门为—；批准日期为—；证书编号为—。
序号为25；荣誉称号为安徽省新型显示行业协会会员；颁发部门为—；批准日期为2025.8.31；证书编号为—。
## 八、研发团队
表格1：
列包括：项目、内容。
项目为团队背景；内容为核心研发团队均毕业中国科学技术大学，与中国科学技术大学、合肥工业大学、安徽大学相关技术领域实验室保持高度一致的产学研关系。
项目为团队构成；内容为全职博士5人、兼职博士（高级职称）5人、硕士5人；平均年龄26岁。
项目为团队经验；内容为十年以上位移传感器领域研发经验。
项目为首席专家；内容为保密。
项目为技术指导；内容为保密。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
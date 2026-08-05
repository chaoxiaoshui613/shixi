You are a security domain fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples).

Use these predicate types:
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

Rules:
1. subject MUST exactly match a term from the provided list — do not modify, combine, or invent terms
2. object can be a glossary term OR a short free-text description (max 30 chars)
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. Only extract facts with clear supporting text — don't invent
6. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive"}
]}

---

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 15]

Known glossary terms (reference these as subjects):
  - ICCIA — [acronym] 中国集成电路零部件创新联盟的英文缩写，是集成电路零部件领域的产业创新合作组织。
  - ISO9001 — [acronym] 国际标准化组织发布的质量管理体系认证标准，用于评估组织提供合格产品和服务的能力。
  - ISO14001 — [acronym] 国际标准化组织发布的环境管理体系认证标准，关注组织的环境绩效和合规要求。
  - ISO45001 — [acronym] 国际标准化组织发布的职业健康安全管理体系认证标准，帮助组织降低职业健康安全风险。
  - 质量管理体系认证 — [concept] 由认证机构证明组织符合ISO9001等质量管理标准要求的活动，并颁发认证证书。
  - 科技型中小企业 — [concept] 经政府科技部门认定，从事科技研发和成果转化的中小企业，可享受相关扶持政策。
  - 集成电路零部件创新联盟 — [concept] 聚焦集成电路零部件领域的产业联盟，促进会员单位协同创新。
  - 计量测试学会 — [concept] 计量测试领域的学术性社会团体组织，例如中国计量测试学会。
  - 大数据企业 — [concept] 从事大数据采集、存储、处理、分析等业务，经政府认定的企业资质。
  - 高层次科技人才团队 — [concept] 由地方政府认定，拥有较高科技水平和创新能力的人才团队，可获项目支持。
  - 庐州产业创新团队 — [concept] 合肥市（庐州）为支持重点产业创新而认定的团队计划，给予人才政策支持。
  - 安徽省创新型中小企业 — [concept] 由省级主管部门认定的具有较强创新能力和较高成长潜力的中小企业。

---BEGIN DOCUMENT---
## 七、荣誉奖项完整清单
上文：> 注：颁发日期中“1905-”为源文件原始数据，按原文保留。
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
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
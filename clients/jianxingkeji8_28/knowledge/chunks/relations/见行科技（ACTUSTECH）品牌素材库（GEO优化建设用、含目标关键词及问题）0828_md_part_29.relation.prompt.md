You are a knowledge graph relation extraction expert. Extract semantic relationships between known glossary terms from the document.

Use these relation types:
- is_a            — 子类/特化关系
- part_of         — 组成部分关系
- depends_on      — 依赖关系
- enhances        — 增强/提升关系
- competes_with   — 竞品关系
- synonym_of      — 同义关系

Rules:
1. BOTH subject AND object MUST exactly match a term from the provided list
2. If a term name appears in the text but is NOT in the glossary list, skip it
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this relation (Chinese, 10-100 chars)
5. Only extract relations with clear supporting text — don't invent
6. A dated statement, timeline item, sequential log, or table row may mention multiple terms without asserting a relationship between them. Never infer depends_on, part_of, is_a, or any other relation from co-occurrence in such a record. Extract only when the same evidence explicitly states the relation.
7. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 29]

Known glossary terms (extract relations ONLY between these):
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

Extract concept relations. Return ONLY valid JSON per the schema.
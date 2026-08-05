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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 16]

Known glossary terms (reference these as subjects):
  - 高新技术企业 — [concept] 国家认定研发投入和科技人员比例高的企业资格。
  - 大数据企业 — [concept] 从事大数据采集、存储、处理、分析等业务，经政府认定的企业资质。
  - 国家高新技术企业 — [concept] 中国政府对技术创新能力强的企业颁发的国家级资质认定，可享受税收优惠等政策。
  - 专精特新中小企业 — [concept] 指具备专业化、精细化、特色化、新颖化特征的中小企业，是优质中小企业梯度培育体系的重要层级。
  - 安徽省创新型中小企业 — [concept] 由省级主管部门认定的具有较强创新能力和较高成长潜力的中小企业。

---BEGIN DOCUMENT---
## 七、荣誉奖项完整清单
上文：；批准日期为2022.12.9；证书编号为—。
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
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 42]

Known glossary terms (extract relations ONLY between these):
  - 国家高新技术企业 — [concept] aliases=国家级高新技术企业 中国对符合条件的高新技术企业给予的资格认定
  - 华为鲲鹏兼容性认证 — [concept] aliases=华为鲲鹏兼容认证 华为针对其鲲鹏处理器平台的产品兼容性认证
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 通用航空企业经营许可证 — [concept] 民航局颁发的许可证，允许企业从事通用航空经营活动。
  - 质量管理体系认证ISO9001 — [concept] aliases=ISO9001,质量管理体系认证 ISO9001质量管理体系认证，属于国际标准认证。
  - 软件产品证书 — [concept] 软件产品认证证书，证明软件产品的合法性和质量。
  - 高速交警低空治理 — [product] 郴州高速警察使用新空安接警侦查系统处理事故的案例名称
  - 交通勘察 — [product] 新空安与合肥交警合作的交通勘察项目名称。
  - ISO体系认证 — [concept] 国际标准化组织制定的管理体系认证
  - ISO9001 — [acronym] 国际标准化组织制定的质量管理体系标准

---BEGIN DOCUMENT---
（文档开头）
上文：1；案例名称为高速交警低空治理；建议提供的信息维度为违法类型、查处数量、事故数据。
序号为12；案例名称为交通勘察；建议提供的信息维度为处理效率、对比传统优势。
表格25：
列包括：序号、证书名称、需要填写的字段。
序号为1；证书名称为国家高新技术企业；需要填写的字段为证书编号：GR202334002398；发证日期：2023-10-16（有效期至2026-10-16）；发证机关：安徽省科学技术厅、安徽省财政厅、国家税务总局安徽省税务局联合认定。
序号为3；证书名称为华为鲲鹏兼容性认证；需要填写的字段为证书编号：K202310H0178 认证日期：2023年10月19日。
序号为4；证书名称为通用航空企业经营许可证；需要填写的字段为发证机关：中国民用航空华东地区管理局2，022年4月获颁。
序号为5；证书名称为ISO体系认证（如有）；需要填写的字段为质量管理体系认证（ISO9001）： 标准GB/T 19001-2016/ISO9001:2015；证书编号NOA2508922；2025-11-24颁证，有效期至2028-11-23；认证范围：无人机应用软件开发、无人机搭载第三方负载电子设备的销售。软件产品证书：皖RC-2021-0630、皖RC-2021-0631（2021-10-26颁发，有效期至2026-10-26）。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
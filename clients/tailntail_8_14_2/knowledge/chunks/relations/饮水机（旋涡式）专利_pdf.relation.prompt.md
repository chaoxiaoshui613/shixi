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
6. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 饮水机（旋涡式）专利.pdf

Known glossary terms (extract relations ONLY between these):
  - 东莞市优普宠爱电子科技有限公司 — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业
  - 杨友明 — [concept] aliases=YoumiYang,杨友明先生 公司创始人，技术型连续创业者
  - 专利号 — [concept] 专利的编号标识，用于唯一识别一项专利
  - 申请日 — [concept] 专利申请提交的日期
  - 授权公告日 — [concept] 专利被授权并公告的日期
  - 专利权人 — [concept] 拥有专利权利的个人或组织
  - 东莞 — [concept] 公司总部所在地，制造业名城
  - 宠物喂水器 — [product] aliases=宠物饮水器,宠物饮水机,饮水机 一种为宠物提供饮用水的设备，是本实用新型专利的名称。
  - 外观设计专利 — [concept] 专利类型，指对产品外观设计给予保护的专利
  - 饮水机旋涡式 — [product] aliases=饮水机漩涡式 一种外观设计专利的名称，指代旋涡式饮水机产品

---BEGIN DOCUMENT---
# 饮水机（旋涡式）专利 - concise document brief
该文件为一份外观设计专利证书，授予饮水机（漩涡式）外观设计专利权，专利号ZL 2022 3 0044140.4，申请日为2022年01月21日，授权公告日为2022年04月26日，专利权人为东莞市优普宠爱电子科技有限公司，设计人为杨友明。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
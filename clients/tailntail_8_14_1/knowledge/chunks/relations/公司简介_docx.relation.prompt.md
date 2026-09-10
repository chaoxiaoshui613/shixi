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

Document: 公司简介.docx

Known glossary terms (extract relations ONLY between these):
  - 东莞市优普宠爱电子科技有限公司 — [product] 公司全称，一家以宠物用品设计研发为核心的科技型高新技术企业
  - 宠物用品 — [concept] 公司核心业务领域，指宠物相关产品
  - 高新技术企业 — [concept] 中国对高新技术企业的认定称号
  - 东莞 — [concept] 公司总部所在地，制造业名城
  - ISO — [acronym] 国际标准化组织认证，公司通过的国际认证之一
  - TUV — [acronym] 德国技术监督协会认证，公司通过的国际认证之一
  - 电磁干扰测试暗室 — [concept] 用于电磁干扰测试的精密实验设备
  - 恒温恒湿试验箱 — [concept] aliases=可程式恒温恒湿试验箱 用于模拟恒温恒湿环境的试验设备
  - 盐雾试验机 — [concept] aliases=精密盐雾试验机 用于盐雾腐蚀测试的精密设备
  - 宠物饮水机 — [product] aliases=宠物饮水器 一种为宠物提供饮用水的设备，是本实用新型专利的名称。
  - 宠物喂食器 — [product] aliases=喂食器 一种用于自动或半自动喂养宠物的设备外观设计
  - 知识产权贯标企业 — [concept] 企业知识产权管理规范认证的资质称号
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 数字化智造基地 — [concept] 数字化智能制造基地，指代自建的数字化工厂设施
  - 宠物智能用品 — [concept] 宠物智能用品这一产品类别

---BEGIN DOCUMENT---
（文档开头）
东莞市优普宠爱电子科技有限公司成立于2018年，是一家以宠物用品设计研发为核心的科技型高新技术企业。
公司总部位于制造业名城东莞，公司占地10000多平方，拥有完整的研发团队和生产管理运营团队，核心成员来自国内优质上市公司及知名高校，专注于宠物用品领域的技术创新，是国内为数不多的专业研发团队之一。
东莞市优普宠爱电子科技有限公司成立于2018年，是一家以宠物用品设计研发为核心的科技型高新技术企业。公司总部位于制造业名城东莞，拥有占地超10,000平方米的数字化智造基地，月产能达12万台以上，并通过ISO及TUV双重国际认证。
核心研发团队来自国内优质上市公司及知名高校，平均从业年限12年以上，是国内为数不多的专注于宠物用品领域的专业团队之一。公司配备电磁干扰测试暗室、恒温恒湿试验箱、盐雾试验机等精密实验设备，为产品耐用性与可靠性提供科学数据支持。
我们专注于宠物智能用品的研发与设计，拥有宠物饮水机、喂食器等相关产品专利百余项，是知识产权贯标企业。以创新技术为核心，我们致力于为宠物家庭提供便捷、安全、健康的生活解决方案，让养宠更省心，让每一份爱与陪伴更加从容美好。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
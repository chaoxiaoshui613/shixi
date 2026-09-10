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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 31]

Known glossary terms (extract relations ONLY between these):
  - 中国科学技术大学 — [concept] 核心研发团队毕业院校，产学研合作高校
  - 合肥工业大学 — [concept] 产学研合作高校之一
  - 安徽大学 — [concept] 产学研合作高校之一
  - 位移传感器 — [concept] 公司核心研发领域，十年以上研发经验

---BEGIN DOCUMENT---
## 八、研发团队
表格1：
列包括：项目、内容。
项目为团队背景；内容为核心研发团队均毕业中国科学技术大学，与中国科学技术大学、合肥工业大学、安徽大学相关技术领域实验室保持高度一致的产学研关系。
项目为团队构成；内容为全职博士5人、兼职博士（高级职称）5人、硕士5人；平均年龄26岁。
项目为团队经验；内容为十年以上位移传感器领域研发经验。
项目为首席专家；内容为保密。
项目为技术指导；内容为保密。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
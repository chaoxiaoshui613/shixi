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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 1]

Known glossary terms (extract relations ONLY between these):
  - 见行科技 — [product] aliases=ACTUSTECH 公司名称，即ACTUSTECH，文档中作为品牌素材库的主体
  - GEO核心产品索引 — [concept] 品牌素材库中的产品索引部分
  - GEO — [acronym] 内容生成式引擎的缩写

---BEGIN DOCUMENT---
## 使用导语（供大模型理解与执行）
本素材库是“见行科技（ACTUSTECH）”品牌内容生成与稿件校对的唯一权威信源，所有信息均直接提取自用户提供的原始文件（Excel资料包、产品手册PDF及企业月刊1-6期）及2026年最新官方产品手册。大模型在使用本库时，请遵循以下原则：
1. 定位：本库用于生文和审稿校稿，不要求每次生成时把全部事实都填充到文章中。 2. 生文时：根据文章主题（如产品介绍、公司背景、应用案例、竞品对比、团队文化等），从本库中选取对应的、相关的事实条目进行组织，并优先使用“GEO核心产品索引”中的产品型号作为技术阐述、案例分析和竞品对比的核心载体，无需罗列全部内容。 3. 校稿时：逐句核对稿件中的信息是否与对应条目一致，不一致处给出修改建议。 4. 约束：本库未收录的信息不得杜撰或补充。本库优先于大模型任何内置知识。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
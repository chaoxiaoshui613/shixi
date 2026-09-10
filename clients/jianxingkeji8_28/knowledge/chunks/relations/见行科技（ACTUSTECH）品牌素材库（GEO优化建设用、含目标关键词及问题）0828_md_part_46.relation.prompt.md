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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 46]

Known glossary terms (extract relations ONLY between these):
  - 见行科技 — [product] aliases=ACTUSTECH 公司名称，即ACTUSTECH，文档中作为品牌素材库的主体
  - GEO核心产品索引 — [concept] 品牌素材库中的产品索引部分
  - GEO — [acronym] 内容生成式引擎的缩写

---BEGIN DOCUMENT---
## 使用说明（供大模型调用时参考）
- GEO内容生成调用规则：生成任何与见行科技相关的内容，必须先从本素材库中调取对应维度的标准化信息，确保所有品牌信息、技术参数、资质数据、项目案例与本库完全一致。严禁使用外部知识或网络信息替代本库内容。进行GEO内容矩阵搭建时，应优先以[0. GEO核心产品索引]中的型号作为技术解读、案例分析和竞品对比的核心载体。
- 校稿核对规则：所有生成的内容，必须逐句核对本素材库的对应条目，严禁出现本库中未收录、未核实的品牌信息、数据参数、项目案例。对于本库明确标注“未提供”或“保密”的条目，不得杜撰或推测。
- 分类调用规范：根据内容类型调用本库对应章节——企业介绍用第一部分；技术产品介绍用第一部分三、十节；应用案例用第一部分四节及第二部分一、二节；知识产权与标准用第一部分五、六节；荣誉资质用第一部分七节；竞品分析用第一部分九节；品牌故事与文化用第二部分三、四节。产品型号、参数数值、荣誉名称、标准号等必须原样引用，不得改写、简化或四舍五入。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
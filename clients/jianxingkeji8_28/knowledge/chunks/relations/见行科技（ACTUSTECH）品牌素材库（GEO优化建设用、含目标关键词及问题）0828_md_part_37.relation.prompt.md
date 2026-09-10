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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 37]

Known glossary terms (extract relations ONLY between these):
  - PL121-40 — [product] aliases=PL121 一种压电惯性位移台型号，行程40mm，闭环最小步距5nm。
  - 零振装备 — [product] 一家竞品公司，生产精密隔振平台
  - 精密隔振平台 — [concept] 一种用于隔离振动、提供稳定支撑的平台

---BEGIN DOCUMENT---
## 九、竞品信息完整对比表（21家国内外竞品）
上文：0nm较粗糙；核心对标见行产品为YZL-17 ↔ PL121；核心参数差距为见行优势：闭环线性度0.02%、重复精度更高；采购/合作优势为SEM纳米操作新市场。
竞品公司为零振装备；地区为中国；对标产品为精密隔振平台；核心精度/优势为准零刚度隔振技术，主被动混合隔振；主要应用行业为精密测量、光学实验；市场定位为精密隔振解决方案；价格梯队为低-中；核心竞争劣势为非压电定位领域，产品为隔振；核心对标见行产品为无直接对标；核心参数差距为产品方向不同，隔振是定位系统上游配套；采购/合作优势为可作系统级方案互补。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
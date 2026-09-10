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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 1]

Known glossary terms (extract relations ONLY between these):
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网

---BEGIN DOCUMENT---
# **文档说明**
本文件包含两个部分：第一部分为基于贵公司已提供的Excel资料包、我们搜索到的贵品牌官网及竞品官网公开信息，已整理可用于GEO内容建设的全部事实条目（可直接用于内容生产）；第二部分为提升GEO内容深度与说服力，仍需贵公司补充的文字资料清单（纯文字即可，无需图片/视频）。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
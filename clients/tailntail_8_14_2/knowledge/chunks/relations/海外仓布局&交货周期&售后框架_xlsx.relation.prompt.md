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

Document: 海外仓布局&交货周期&售后框架.xlsx

Known glossary terms (extract relations ONLY between these):
  - 海外仓布局 — [concept] 海外仓的布局规划，指在海外设立仓库的分布安排
  - 交货周期 — [concept] 从下单到交货所需的时间周期
  - 售后框架 — [concept] 售后服务政策的整体框架
  - 标准订单 — [concept] 符合标准流程的订单类型
  - 快速打样 — [concept] 快速制作样品的过程
  - 量产 — [concept] 批量生产的过程
  - 现货批发 — [concept] 以现货形式进行批发销售的模式
  - 质保 — [concept] 质量保证，指对产品质量的承诺
  - 以旧换新 — [concept] 用旧产品换取新产品的售后政策

---BEGIN DOCUMENT---
# 海外仓布局&交货周期&售后框架 - concise document brief
该文档为一份业务问答表，答复了海外仓布局、标准订单交货周期和售后政策框架三项需求：目前无合作仓或自建仓且未来3年无建仓规划；标准订单需15天快速打样、第20天量产并支持现货批发；售后质保1年，质保期内质量问题以旧换新。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
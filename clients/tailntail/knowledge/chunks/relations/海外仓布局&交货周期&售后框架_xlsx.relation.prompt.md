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
  - 海外仓布局 — [concept] 指企业在海外设立仓库的规划与安排
  - 标准订单交货周期 — [concept] 标准订单从下单到交货所需的时间周期
  - 售后政策框架 — [concept] 关于售后服务政策的总体框架
  - 快速打样 — [concept] 快速制作样品的过程
  - 量产 — [concept] 批量生产的过程
  - 现货批发 — [concept] 以现货形式进行批发销售的模式
  - 质保 — [concept] 产品质量保证的承诺
  - 以旧换新 — [concept] 用旧产品换取新产品的服务方式
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104

---BEGIN DOCUMENT---
（文档开头）
表格：需求项目 
答复 
海外仓布局 
目前没有合作仓或自建仓，未来3年暂时没有建仓规划 
标准订单交货周期 
需要15天快速打样，第20天量产
支持现货批发 
售后政策框架 
质保1年，质保期内有任何质量问题，以旧换新
表格1：
列包括：需求项目、答复。
需求项目为海外仓布局；答复为目前没有合作仓或自建仓，未来3年暂时没有建仓规划。
需求项目为标准订单交货周期；答复为需要15天快速打样，第20天量产
支持现货批发。
需求项目为售后政策框架；答复为质保1年，质保期内有任何质量问题，以旧换新。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
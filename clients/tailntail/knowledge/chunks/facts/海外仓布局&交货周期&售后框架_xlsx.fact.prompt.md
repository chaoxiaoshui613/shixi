You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

Use these predicate types:
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like.
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. For an explicit public contact endpoint written as 'label: value', emit a has_contact fact. Keep the label and exact value together as the object; contact endpoints may become entities.
   Only an explicit public contact endpoint written as 'label: value' may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
6. Only extract facts with clear supporting text — don't invent
7. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: 海外仓布局&交货周期&售后框架.xlsx

Known glossary terms (reference these as subjects):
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

Extract fact cards. Return ONLY valid JSON per the schema.
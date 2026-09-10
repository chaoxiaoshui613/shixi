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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 45]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 新空安智能巡查取证系统软件 — [product] aliases=智能巡查取证系统 新空安推出的全国上线系统，用于智能巡查和取证。
  - 新空安无人机飞行服务审批软件 — [product] 新空安公司的无人机飞行服务审批软件。
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 新空安无人机音视频推流安卓系统软件 — [product] 新空安公司的一款无人机音视频推流安卓系统软件，已登记软件著作权。
  - 新空安无人机飞手端安卓系统协同软件 — [product] 新空安公司的一款无人机飞手端安卓系统协同软件，已登记软件著作权。
  - 新空安无人机PC客户端综合管理系统软件 — [product] 新空安公司的一款无人机PC客户端综合管理系统软件，已登记软件著作权。
  - 新空安无人机飞手端安卓系统软件 — [product] 新空安公司的一款无人机飞手端安卓系统软件，已登记软件著作权。

---BEGIN DOCUMENT---
（文档开头）
上文：发完成日期为2022-06-22。
序号为29；软件全称为新空安无人机飞行服务审批软件；登记号为2022SR0795444；开发完成日期为2022-06-21。
序号为30；软件全称为新空安智能巡查取证系统软件；登记号为2022SR0789338；开发完成日期为2022-06-20。
序号为31；软件全称为新空安无人机音视频推流安卓系统软件；登记号为2021SR1818632；开发完成日期为2021-11-22。
序号为32；软件全称为新空安无人机飞手端安卓系统协同软件；登记号为2021SR1818581；开发完成日期为2021-11-22。
序号为33；软件全称为新空安无人机PC客户端综合管理系统软件；登记号为2021SR0938971；开发完成日期为2021-06-23。
序号为34；软件全称为新空安无人机飞手端安卓系统软件；登记号为2021SR0882894；开发完成日期为2021-06-11。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
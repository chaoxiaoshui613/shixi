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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 21]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 风云系统 — [product] aliases=风云 新空安平台发布的三大系统之一，用于多部门多设备跨区域联合行动。
  - 雷电系统 — [product] aliases=雷电 公司2021年发布的三大核心系统之一。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 联合行动 — [concept] 一种协同处置模式，可关联反制设备并支持一键反制。
  - 新空安智能巡查取证系统软件 — [product] aliases=智能巡查取证系统 新空安推出的全国上线系统，用于智能巡查和取证。
  - 新空安无人机管理接警侦查-雷电系统 — [product] 新空安公司无人机管理接警侦查的雷电系统软件。
  - 新空安无人机管理智能巡检-智飞系统 — [product] 新空安公司无人机管理智能巡检的智飞系统软件。
  - 新空安无人机联合行动人员APP — [product] 新空安公司无人机联合行动的人员APP软件。
  - 新空安无人机联合行动软件 — [product] 新空安公司的无人机联合行动软件。
  - 新空安无人机特勤协作APP — [product] 新空安公司无人机特勤协作的APP软件。
  - 新空安无人机接警侦查软件 — [product] 新空安公司的无人机接警侦查软件。
  - 新空安无人机飞行服务管理软件 — [product] 新空安公司的无人机飞行服务管理软件。
  - 新空安无人机飞行服务采购软件 — [product] 新空安公司的无人机飞行服务采购软件。
  - 新空安无人机飞行服务审批软件 — [product] 新空安公司的无人机飞行服务审批软件。
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 智飞系统 — [product] 新空安推出的智能巡检系统。
  - 新空安无人机音视频推流安卓系统软件 — [product] 新空安公司的一款无人机音视频推流安卓系统软件，已登记软件著作权。
  - 新空安无人机飞手端安卓系统协同软件 — [product] 新空安公司的一款无人机飞手端安卓系统协同软件，已登记软件著作权。
  - 新空安无人机PC客户端综合管理系统软件 — [product] 新空安公司的一款无人机PC客户端综合管理系统软件，已登记软件著作权。
  - 新空安无人机飞手端安卓系统软件 — [product] 新空安公司的一款无人机飞手端安卓系统软件，已登记软件著作权。

---BEGIN DOCUMENT---
（文档开头）
上文：合行动-风云政企平台 2023SR0818885 2023-07-06 21 新空安无人机管理接警侦查-雷电系统 2023SR0796749 2023-07-0
4 22 新空安无人机管理智能巡检-智飞系统 2023SR0796752 2023-07-04 23 新空安无人机联合行动人员APP 2023SR0153524 2023-01-29 24 新空安无人机联合行动软件 2023SR0153525 2023-01-29 25 新空安无人机特勤协作APP 2023SR0153522 2023-01-29 26 新空安无人机接警侦查软件 2023SR0142088 2023-01-28 27 新空安无人机飞行服务管理软件 2022SR0846095 2022-06-24 28 新空安无人机飞行服务采购软件 2022SR0813464 2022-06-22 29 新空安无人机飞行服务审批软件 2022SR0795444 2022-06-21 30 新空安智能巡查取证系统软件 2022SR0789338 2022-06-20 31 新空安无人机音视频推流安卓系统软件 2021SR1818632 2021-11-22 32 新空安无人机飞手端安卓系统协同软件 2021SR1818581 2021-11-22 33 新空安无人机PC客户端综合管理系统软件 2021SR0938971 2021-06-23 34 新空安无人机飞手端安卓系统软件 2021SR0882894 2021-06-11
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
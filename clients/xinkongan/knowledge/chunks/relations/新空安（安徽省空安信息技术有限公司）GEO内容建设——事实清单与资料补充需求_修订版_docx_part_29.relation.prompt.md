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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 29]

Known glossary terms (extract relations ONLY between these):
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 森林防火 — [concept] 用于森林防火的算法或功能。
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 市级警用无人机指挥中心 — [concept] 广东省某市公安局建立的警用无人机指挥中心，统筹全市低空警务资源
  - 一屏调度、多警联动、空地协同 — [concept] 立体化巡防体系的特征，实现统一调度和协同作战
  - 立体化巡防体系 — [concept] 立体化的巡逻防控体系

---BEGIN DOCUMENT---
（文档开头）
上文：格人员快速处置。
项目为成果数据；内容为区域覆盖72平方公里；巡查效率10倍于人工；问题处置时效大幅提升，水域、消防安全治理成效突出；成为上海低空治理标杆范例。
表格12：
列包括：项目、内容。
项目为合作单位；内容为广东省某市公安局。
项目为核心方案；内容为依托广东省“一网统飞”总体部署，建成市级警用无人机指挥中心，统筹全市低空警务资源，形成“一屏调度、多警联动、空地协同”立体化巡防体系。
项目为核心能力；内容为平台统一接入、调度全市警用无人机，实现飞行审批、任务调度、实时回传、AI分析、闭环处置全流程管理；常态化开展治安巡逻、交通违法抓拍、大型安保、禁放管控、森林防火、搜救寻人。
项目为成果数据；内容为机场设备接入80+；一季度累计出动警用无人机8600余架次，协助破案196起、处置交通事故102起、找回失联人员76名；巡查警力节省50%。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
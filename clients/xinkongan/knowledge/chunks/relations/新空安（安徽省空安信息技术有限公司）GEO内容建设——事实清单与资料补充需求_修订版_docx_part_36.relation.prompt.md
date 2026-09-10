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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 36]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 空中之翼 — [product] 合肥交警联合新空安打造的无人机应用
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 空地一体 — [concept] 指无人机与地面协同的立体化安保或执法模式。
  - 软件著作权 — [concept] 软件著作权，一种知识产权保护形式
  - 合肥交警 — [concept] 合肥市的交警部门，作为合作单位参与交通勘察等项目。
  - 无人机+高速管理 — [concept] 一种将无人机应用于高速管理的模式或场景。
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 交通警务无人机 — [concept] 用于交通警务的无人机
  - 基于无人机的高速公路智能巡检及异常状态处理方法 — [concept] 一项发明专利，涉及无人机高速公路巡检
  - 一种基于无人机协同交通安全智能化引导方法 — [concept] 一项发明专利，涉及无人机协同交通安全引导
  - 空地一体化交管执法方案 — [concept] 空地一体化的交通管理执法方案
  - 安徽低空经济领域重点创新成果 — [concept] 安徽省评选的低空经济领域重点创新成果，属于省级荣誉。

---BEGIN DOCUMENT---
（文档开头）
上文：安亮相道路交通安全论坛。
时间为2025年11月；事件为推出交通警务无人机应用“新空安云警系统”。
时间为2025年11月；事件为国家发改委中宏创新研究部考察。
时间为2025年12月；事件为继4月“空中之翼”探索后，与合肥交警在全国率先打造“无人机+高速管理”示范场景。
时间为2026年。
时间为2026年2月；事件为两项发明专利：基于无人机的高速公路智能巡检及异常状态处理方法、一种基于无人机协同交通安全智能化引导方法。
时间为2026年4月；事件为产品入选安徽低空经济领域重点创新成果（交警行业应用唯一入选）。
时间为2026年4月；事件为携“云警系统+大疆机场”空地一体化交管执法方案亮相南京第十六届交博会。
时间为2026年5月；事件为“新空安云警系统”软件著作权。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
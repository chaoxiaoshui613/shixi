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

Document: 智造实力.docx

Known glossary terms (extract relations ONLY between these):
  - 东莞 — [concept] 公司总部所在地，制造业名城
  - ISO — [acronym] 国际标准化组织认证，公司通过的国际认证之一
  - TUV — [acronym] 德国技术监督协会认证，公司通过的国际认证之一
  - 宠物饮水机 — [product] aliases=宠物饮水器 一种为宠物提供饮用水的设备，是本实用新型专利的名称。
  - 宠物喂食器 — [product] aliases=喂食器 一种用于自动或半自动喂养宠物的设备外观设计
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 储粮桶 — [product] 宠物储粮容器，合作品类之一
  - 数字化智造基地 — [concept] 数字化智能制造基地，指代自建的数字化工厂设施
  - 智能云仓系统 — [product] 智能化的云端仓储管理系统，用于动态调节库存
  - 数字化工厂 — [concept] 采用数字化技术进行生产管理的工厂
  - SMT生产线 — [concept] aliases=半自动SMT生产线 表面贴装技术生产线，用于电子元器件组装
  - WMS系统 — [concept] aliases=工业级WMS系统 仓库管理系统，用于管理仓库作业和库存
  - AI视觉质检系统 — [product] 基于人工智能的视觉质量检测系统
  - 品控体系 — [concept] 质量控制体系，涵盖从原料到成品的质检流程
  - ISO9001 — [acronym] 国际质量管理体系标准
  - 质检节点 — [concept] 质量检测环节或检查点
  - 供应链协同平台 — [product] aliases=开放供应链协同平台 用于供应链各方协作的信息化平台
  - 安全库存 — [concept] 为应对需求波动而设置的额外库存量
  - 现代化生产线 — [concept] 现代化生产线
  - 数字化管理 — [concept] 数字化管理方式
  - 科学品控 — [concept] 科学品质控制体系
  - 全链路体系 — [concept] 覆盖全流程的体系

---BEGIN DOCUMENT---
（文档开头）
智造实力
扎根东莞10000㎡数字化智造基地，我们构建了涵盖现代化生产线、数字化管理及科学品控的全链路体系，并通过ISO/TUV权威双认证，实现月产量120,000台以上的高效产出。依托智能云仓系统，动态调节全球库存，实现全链路精准协同，确保高效率、高确定性的交付承诺。
智造基地
自建10000㎡数字化工厂，配备8条半自动SMT生产线、工业级WMS系统设备及AI视觉质检系统，支持宠物饮水机/喂食器/储粮桶等全品类柔性生产，月均产能达15万台
品控体系
通过ISO9001/TUV双认证，建立从原料入厂到成品出库的多道质检节点，产品不良率低于0.3‰。
库存管理
开放供应链协同平台，支持经销商实时查看生产排期与库存物料，按系统配备安全库存
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 42]

Known glossary terms (extract relations ONLY between these):
  - 方案三件套 — [concept] 一套方案组合，包括需求清单、方案路径和边界与风险说明。
  - 六步走推进 — [concept] 一种项目推进流程，包含六个步骤。
  - 交付透明化 — [concept] 一种交付管理方式，强调信息透明和定期通报。
  - 忒修斯之船 — [concept] 一个哲学隐喻，用于比喻公司通过不断替换部件实现整体更新。
  - MES数字神经 — [concept] 指制造执行系统（MES）作为数字化的神经系统。
  - MES — [acronym] aliases=制造执行系统 制造执行系统
  - 客户回声壁 — [concept] 指收集客户批评意见的机制或案例

---BEGIN DOCUMENT---
### 2.2 客户回声壁：三个典型案例的批评与改进
表格1：
列包括：客户、肯定的声音、批评与困惑、见行的行动。
客户为上海某高校（微纳光学）；肯定的声音为2000小时疲劳测试精度优于国际品牌；温漂比竞品低30%；批评与困惑为“定制化”边界模糊，信息多次反复；见行的行动为建立定制需求分类，48小时联合评估，技术共研模式。
客户为西北某研究所（环境模拟）；肯定的声音为液氮温区上百次循环测试，数据一致性高；批评与困惑为内部协作效率低，补充文档耗时5天；见行的行动为重大科研项目专职接口人，技术文档云端共享库，紧急响应流程。
客户为东北某高校（精密制造）；肯定的声音为技术共鸣，“共研”模式打动客户；批评与困惑为交付延期6周，进度信息不透明；见行的行动为供应链监控强化，月度进度通报，交付准时率从75%提升至92%。
### 2.3 一线销售感悟：从“能讲产品”到“能交付价值”
- 需求对接“四问法”：为什么现在做？什么环境？怎么接入？什么叫成功？ - 方案三件套：需求清单（结构化）、方案路径（A/B选项）、边界与风险说明 - 六步走推进：需求会→内部评审→方案报价→验收写入计划→进度通报→复盘沉淀 - 交付透明化：开工对齐里程碑，提前风险预警，固定频率通报
### 3.1 七年·脱胎换骨：忒修斯之船的隐喻
表格1：
列包括：字段、内容。
字段为核心隐喻；内容为公司像一艘不断替换木板的忒修斯之船，七年完成一次“细胞级”更替。
字段为换掉了什么；内容为“救火队”式研发→立项评审；口头传令→MES数字神经；口头约定→制度流程。
字段为重塑了什么；内容为规则和系统（研发轨道、生产追溯、信任基石）。
字段为团队数据；内容为从最初几人到200+人，平均年龄27岁。
字段为五月庆祝方式；内容为在各自岗位上完成一次“微小替换”：写规范文档、主动了解新系统、设计清晰接口、大胆提问。
### 3.2 从“小家庭”到“大家庭”
表格1：
列包括：字段、内容。
字段为规模跃迁；内容为从几十人→百余人（142人）。
字段为温暖细节；内容为帮新员工协调租房、生活指南、美食地图。
字段为办公区变化；内容为过道填满工位，会议室从2个增到4个，茶水间份量倍增。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
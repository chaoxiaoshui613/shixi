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

Document: 公司资料.md [part 6]

Known glossary terms (extract relations ONLY between these):
  - 合肥 — [concept] 安徽省省会城市，文档描述其城市发展背景
  - 安徽环城科技有限公司 — [product] aliases=HuanchengTechnology,环城科技 公司全称，专注于城乡人居环境治理的大数据应用服务商
  - 人工智能 — [concept] aliases=AI 技术领域，指模拟人类智能的技术
  - 餐厨垃圾称重技术 — [product] 从源头到终点实现数字化精准计量的餐厨垃圾称重技术
  - 自动考核中心 — [product] 自动处理海量环卫工单并生成考核报表的系统
  - 全域资产管控 — [product] 构筑智慧环卫超级算力底座的资产管控系统
  - 电子存证防伪 — [product] AI驱动的城市管理证据存证防伪技术
  - 智慧环卫 — [concept] 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 热线:13355517987 — [contact] aliases=热线 联系电话，包括13355517987和400-6060-729
  - 邮箱:KK@cnhctek.com — [contact] aliases=邮箱 联系邮箱，包括KK@cnhctek.com和jinbuzhang@cnhctek.com
  - 地址:合肥高新区创新产业园G4幢C座 — [contact] aliases=地址 公开联系方式：地址=合肥高新区创新产业园G4幢C座
  - 备案:皖ICP备19012968号 — [contact] aliases=备案 公开联系方式：备案=皖ICP备19012968号

---BEGIN DOCUMENT---
### 核心技术
核心技术总览（5 项）： - 数字孪生——城市更新场景创新技术 — 像看指挥沙盘一样管理城市，哪里垃圾堆积一目了然  前沿科技对于城市更新，既有社会效益，也有经济效益，例如：三维城市、数字 - 餐厨垃圾称重技术：从源头到终点的"数字化精准计量" — 餐厨垃圾称重技术：从源头到终点的"数字化精准计量" 安徽环城科技有限公司 智慧环卫产品 2026年 - 告别人工统计！【自动考核中心】让环卫管理提速10倍 — 自动处理海量环卫工单，比人工统计快10倍，且自动生成考核报表 告别人工统计！【自动考核中心】让环卫管理提速10倍
- 全域资产管控：构筑智慧环卫的"超级算力底座" — 全域资产管控：构筑智慧环卫的"超级算力底座" 安徽环城科技有限公司 智慧环卫产品 2026年 - 电子存证防伪：AI驱动的城市管理“铁打证据” — 电子存证防伪：AI驱动的城市管理"铁打证据" 安徽环城科技有限公司 智慧环卫产品 2026年
自动考核中心（1 项）： - 告别人工统计！【自动考核中心】让环卫管理提速10倍 — 自动处理海量环卫工单，比人工统计快10倍，且自动生成考核报表 告别人工统计！【自动考核中心】让环卫管理提速10倍
全域资产管控（1 项）： - 全域资产管控：构筑智慧环卫的"超级算力底座" — 全域资产管控：构筑智慧环卫的"超级算力底座" 安徽环城科技有限公司 智慧环卫产品 2026年
餐厨垃圾称重技术（1 项）： - 餐厨垃圾称重技术：从源头到终点的"数字化精准计量" — 餐厨垃圾称重技术：从源头到终点的"数字化精准计量" 安徽环城科技有限公司 智慧环卫产品 2026年
## 联系方式
- 热线：13355517987, 400-6060-729 - 邮箱：KK@cnhctek.com, jinbuzhang@cnhctek.com - 地址：合肥高新区创新产业园G4幢C座 - 备案：皖ICP备19012968号
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
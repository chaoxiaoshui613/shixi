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

Document: 新空安画册.pdf [part 14]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 低空业务 — [concept] 面向低空全业务场景的业务领域
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 巢湖 — [concept] 安徽省的湖泊，巡检对象
  - 小岗村智慧乡村建设 — [concept] 小岗村的智慧乡村建设案例
  - SaaS — [acronym] 软件即服务模式
  - 数字乡村建设 — [concept] 利用无人机等低空数字化应用推动乡村转型的概念。
  - 守护巢湖 — [product] 新空安与合肥消防合作的防汛/湿地巡检项目名称。
  - 数字乡村 — [concept] 利用数字化技术推动乡村治理和建设的模式
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970

---BEGIN DOCUMENT---
## 新空安助力巢湖巡检工作
新空安无人机管理平台携手大疆机场守护巢湖沿岸，自动化巡检，解决地面巡检力量不足，提高水域管理数字化科技化水平。保障江河安澜、助力安全度汛！
## 小岗村智慧乡村建设
小岗村积极探索无人机技术，推动传统乡村向数字乡村的转型，通过“无人机+”为乡镇综合治理提供了强有力的技术支持，展现了数字乡村建设的巨大潜力。
32省级行政区覆盖
320+客户项目落地
1600+SaaS平台用户
4000+合作渠道商
1200+无人机智能化机场
覆盖全国的渠道合作伙伴成熟完善的服务体系帮助客户拓展低空业务
低空数智 服务百业
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
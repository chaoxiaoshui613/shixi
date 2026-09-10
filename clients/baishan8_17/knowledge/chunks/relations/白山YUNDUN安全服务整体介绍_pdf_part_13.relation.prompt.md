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

Document: 白山YUNDUN安全服务整体介绍.pdf [part 13]

Known glossary terms (extract relations ONLY between these):
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 使命 — [concept] 企业使命
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 重保 — [concept] 重大活动安全保障服务
  - 智能备源 — [concept] 智能备用源服务
  - 央视网 — [product] 中国中央电视台官方网站
  - 技术重保团队 — [concept] 负责重大活动技术保障的团队
  - 销售总监 — [concept] 负责销售部门的高级管理职位
  - 销售经理 — [concept] 负责销售业务的管理职位
  - 售前工程师 — [concept] 负责售前技术支持工作的工程师
  - 项目工程师 — [concept] 负责项目管理或实施的技术人员

---BEGIN DOCUMENT---
## 感谢信
##
seal
法制网传媒(北京)有限公
1610501
任务已圆满完成。建党百年庆祝活动政治性强，保障任务重，安全责任大，贵公司作为央视网的技术服务商，积极派出精兵强将，精心组织筹备，为卖视网提供了强有力的支撑服务，最终按时保质完成了各项技术保障任务。尤其是由江桂林，胡晓行、李越、陈腾飞组成的技术重保团队能迅速适应工作，认真负责，恪尽职守，连续奋战在一线，不怕苦、不怕累，表现出强烈的查任心和使命感、为庆祝建党百年活动技术重保工作有序推进做出了积极努力和重要贡献。
建议贵公司对于参与重保的员工给予表彰奖励
此致敬札！
我部网站提供了CDN加速、智能备源等服务。工作人员能够做到积极配合，及时响应，认真落实各项需求，协助我中心圆满完成了多项安全运行保障工作任务。你公司销售总监路建伟、销售经理陈慧，售前工程师蒙旭东、项目工程师王露露、兰晓琴、陈万
提出表扬，对上述同志和各级领导的鼎力支持表示诚挚感谢。望
##
## 地产
香联招聘
神州租车
## 乘风破浪 安全启航
成就不可预知的需求，防护不可预知的风险
白山云科技有限公司
Copyright © 2015-2022 Baishan. All rights reserved.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
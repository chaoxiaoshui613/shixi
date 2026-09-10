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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 15]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - .a — [concept] iOS静态库文件格式
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - 宝付 — [product] 一家支付公司，作为客户Logo线索被提及
  - 电商云盾 — [product] 面向电商行业的云盾服务
  - 金融云盾 — [product] 面向金融行业的云盾服务
  - 游戏云盾 — [product] 面向游戏行业的云盾服务
  - 安全重保服务 — [concept] 重大活动期间的安全保障服务
  - 重大活动保障 — [concept] 针对重大活动的安全保障服务
  - 重保 — [concept] 重大活动安全保障服务
  - 互联网 — [concept] 全球性的计算机网络系统
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 游戏 — [concept] 电子游戏或网络游戏
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网

---BEGIN DOCUMENT---
## **五、已收录标杆项目与落地案例**
上文：lsx提及安全重保服务；上一版事实库记录官网曾提及重大活动保障线索。 未获证明材料前只作待确认线索。 重保项目名称、服务内容、值守周期、结果数据、授权证明待填写
表格1：
列包括：案例方向、当前可用信息、可用于内容生产的边界、选填项（如可以提供）。
案例方向为金融/支付客户案例；当前可用信息为云盾信息.xlsx记录官网客户Logo展示宝付等。；可用于内容生产的边界为仅可写“官网展示客户Logo/客户线索”，不得写合作内容或效果。；选填项（如可以提供）为合作单位、项目背景、攻击/性能问题、云盾方案、成果数据、是否可公开待填写。
案例方向为安全/企业服务客户案例；当前可用信息为云盾信息.xlsx记录官网客户Logo展示斗象科技、墨云科技、PINGANSEC等。；可用于内容生产的边界为仅可写“官网展示客户Logo/客户线索”。；选填项（如可以提供）为合作内容、项目效果、授权口径待填写。
案例方向为互联网/电商/游戏案例；当前可用信息为云盾信息.xlsx记录发展历程提到电商云盾、金融云盾、游戏云盾等行业化服务。；可用于内容生产的边界为可作为行业方向线索，不可写成具体客户案例。；选填项（如可以提供）为至少1个游戏/电商/互联网完整案例待填写。
案例方向为重保/重大活动案例；当前可用信息为云盾信息.xlsx提及安全重保服务；上一版事实库记录官网曾提及重大活动保障线索。；可用于内容生产的边界为未获证明材料前只作待确认线索。；选填项（如可以提供）为重保项目名称、服务内容、值守周期、结果数据、授权证明待填写。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
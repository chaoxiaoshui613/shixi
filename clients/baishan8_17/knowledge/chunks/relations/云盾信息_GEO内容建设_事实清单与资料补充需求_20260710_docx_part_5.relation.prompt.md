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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 5]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 增值电信业务经营许可证 — [concept] 经营增值电信业务所需的许可证
  - .a — [concept] iOS静态库文件格式
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 经营范围 — [concept] 企业经营范围
  - 品牌定位 — [concept] 品牌定位
  - 使命 — [concept] 企业使命
  - 愿景 — [concept] 企业愿景
  - 核心价值观 — [concept] 企业核心价值观
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - 企查查 — [product] 信息来源平台名称。
  - AI驱动的安全加速专家 — [concept] 品牌定位描述。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网

---BEGIN DOCUMENT---
## **一、企业基础信息**
上文：189。
项目为邮箱；内容为baidonglei@yundun.com；来源为来源：企查查。
项目为官网；内容为www.yundun.com；来源为来源：官网。
项目为经营范围；内容为信息技术、网络安全、物联网技术、计算机科技、网络科技、电子产品专业领域内的技术开发、技术咨询、技术服务、技术转让；电子商务（不得从事金融业务），增值电信业务经营（详见增值电信业务经营许可证），网络工程，图文制作（除网页），企业形象策划，市场营销策划；计算机软硬件、安防监控设备批发零售。【依法须经批准的项目，经相关部门批准后方可开展经营活动】；来源为来源：企查查。
项目为品牌定位；内容为AI驱动的安全加速专家；来源为来源：云盾信息关键词问题.xlsx；需贵司确认。
项目为使命；内容为构建数字世界的安全感；来源为来源：官网，需贵司确认。
项目为愿景；内容为成为最受信赖的安全企业；来源为来源：官网，需贵司确认。
项目为核心价值观；内容为创新、开放、激情、诚信、责任；来源为需贵司确认。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
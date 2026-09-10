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
6. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 联系方式.docx

Known glossary terms (extract relations ONLY between these):
  - L — [concept] 火线
  - N — [concept] 零线
  - 宠物用品 — [concept] 公司核心业务领域，指宠物相关产品
  - 东莞 — [concept] 公司总部所在地，制造业名城
  - 天猫 — [product] 中国电商平台，销往渠道之一
  - TAILNTAIL宠物用品旗舰店 — [product] 该品牌在电商平台开设的官方旗舰店名称
  - TAILNTAIL — [product] 品牌名称，用于自媒体账号标识
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - 地址:523000 — [contact] aliases=地址 公开联系方式：地 址=523000
  - 公司电话:0769-22283585 — [contact] aliases=公司电话 公开联系方式：公司电话=0769-22283585
  - 公司地址 — [contact] 公司注册或办公地址
  - 电商渠道 — [contact] 负责电商业务的联系人及联系方式
  - 线下渠道 — [contact] 负责线下业务的联系人及联系方式

---BEGIN DOCUMENT---
（文档开头）
公司电话：0769-22283585
公司地址：广东省东莞市万江街道坝新路177号2栋
电商渠道：陈女士 18028222607
线下渠道：宋先生 18128545238
店铺：
天猫旗舰店：TAILNTAIL宠物用品旗舰店
抖店：TAILNTAIL宠物用品旗舰店
自媒体：
小红书@TAILNTAIL
抖音 @TAILNTAIL
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
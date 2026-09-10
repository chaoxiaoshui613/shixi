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

Document: 颂量ITNIO TECH-2026.05.15.pptx [part 3]

Known glossary terms (extract relations ONLY between these):
  - 颂量ITNIOTECH — [product] aliases=ITNIOTECH,颂量,颂量ITNIO 颂量（ITNIO TECH）品牌名称，指代该公司的产品与服务。
  - 短信验证码 — [product] 通过短信发送的验证码服务，用于身份验证。
  - 通知短信 — [product] 用于向用户发送通知类信息的短信服务
  - 营销短信 — [product] 用于营销推广的短信服务类型。
  - Sender-ID — [concept] 短信发送者标识，用于品牌展示。
  - 技威时代 — [product] aliases=GWELLTIMES,GWELTIMES,技威时代GWELLTIMES 客户公司名称，专注于移动互联智能安全产品。
  - 智能摄像头 — [product] 具备智能功能的摄像头产品
  - 可视门铃 — [product] 具备可视功能的门铃产品
  - 智能泛光灯 — [product] 具备智能功能的泛光灯产品
  - BigSeller — [product] aliases=店小秘ERP 店小秘旗下专为东南亚卖家打造的本土电商ERP产品。
  - 本土电商ERP — [concept] aliases=ERP 专为特定地区卖家设计的电商企业资源计划系统。
  - 商品采集刊登 — [concept] aliases=产品刊登 电商ERP中的商品采集和刊登功能
  - 订单处理 — [concept] 电商ERP中用于处理订单的功能。
  - 进销存 — [concept] aliases=进销存管理 电商ERP中用于进货、销售和库存管理的功能。
  - 跨境电商 — [concept] 行业类别，指跨境电子商务。
  - 采集搬家 — [concept] 电商ERP中用于商品采集和迁移的功能。

---BEGIN DOCUMENT---
## **3.1 行业案例-技威时代**
**客户**：**技威时代 GWELLTIMES**
**行业**：互联网科技
**概况**：成立于2012年，致力于**移动互联智能安全产品及解决方案**研发，产品主要为智能摄像头、可视门铃、智能泛光灯等，服务遍布**全球209个国和地区**，公司旗下**App**有看头**用户超过8000万**。
方案应用
**应用区域：东南亚地区**
短信验证码
营销短信
通知短信
**颂量方案**：
达成效果
• - 通过品牌专属Sender-ID发送信息，培养用户心智，**提升品牌影响力**；
• - 应用颂量营销短信进行新品推广，**新品触达范围更广**；
• - 使用颂量短信验证码，**东南亚各国回填率提升至80%以上**。
10
## **3.1 行业案例-BigSeller**
**客户**：**BigSeller**
**行业**：跨境电商
**概况**：店小秘旗下**专为东南亚卖家打造的本土电商ERP**，主要为卖家提供采集搬家、产品刊登、订单处理、进销存管理等多服务，目前**年处理订单量超15亿**，年处理订单交易额超过**134亿美金**。
方案应用
**应用区域：东南亚地区**
短信验证码
**颂量方案**：
达成效果
• - 颂量短信验证码，留存更多真实用户数据和信息，用户**数据真实性提高60%**；
• - 通过电话与用户沟通，**二次沟通的成功率提高至80%**。
11
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
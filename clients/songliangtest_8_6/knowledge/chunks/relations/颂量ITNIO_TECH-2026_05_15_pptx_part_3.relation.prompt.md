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
  - 短信验证码 — [concept] 通过短信发送的一次性数字或字母验证码，用于验证用户身份，常见于注册、登录、密码找回等场景。
  - 通知短信 — [concept] 向用户发送的提醒或告知类短信，如物流通知、支付确认等，不包含营销内容。
  - 营销短信 — [concept] 用于推广产品或服务的短信，通常包含促销信息、活动通知等，需遵守相关法规。
  - 回填率 — [jargon] 用户收到验证码后成功填写并提交的比例，是衡量验证码送达和用户体验的重要指标。
  - Sender-ID — [concept] 短信发送者标识，用于在短信中显示发送方名称或号码，可提升品牌认知度和用户信任度。
  - ERP — [acronym] 企业资源计划（Enterprise Resource Planning），一种集成管理企业核心业务流程的软件系统。
  - 跨境电商 — [concept] 跨境电子商务，指不同国家或地区之间的在线交易活动，涉及国际物流、支付、海关等环节。
  - 智能摄像头 — [product] 具备联网和智能分析功能的摄像头，用于安全监控，是技威时代的产品之一。
  - 可视门铃 — [product] 带视频功能的门铃，用户可通过手机查看访客，属于智能家居安全产品。
  - 智能泛光灯 — [product] 具备智能控制功能的照明设备，常用于安防场景，可联动摄像头。
  - 品牌专属sender-id — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 提升品牌影响力 — [term] 自动从事实抽取创建（作为目标）: sender-id → provides
  - 东南亚各国回填率提升至80%以上 — [term] 自动从事实抽取创建（作为目标）: 短信验证码 → provides
  - 新品触达范围更广 — [term] 自动从事实抽取创建（作为目标）: 营销短信 → provides
  - 东南亚地区 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in
  - 智能摄像头、可视门铃、智能泛光灯 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in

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
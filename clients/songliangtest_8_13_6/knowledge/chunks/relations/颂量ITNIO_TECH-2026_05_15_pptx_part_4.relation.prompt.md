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

Document: 颂量ITNIO TECH-2026.05.15.pptx [part 4]

Known glossary terms (extract relations ONLY between these):
  - 颂量ITNIOTECH — [product] aliases=ITNIOTECH,颂量,颂量ITNIO 颂量（ITNIO TECH）品牌名称，指代该公司的产品与服务。
  - CPaaS平台 — [concept] aliases=CPaaS,一站式CPaas平台 通信平台即服务，提供短信、语音等通讯能力的云平台
  - 云呼叫中心 — [product] 基于云的呼叫中心服务，支持人工和自动外呼。
  - 语音群呼 — [product] 批量外呼服务，支持群呼后发送短信和转接人工。
  - 语音验证码 — [product] 通过语音电话播报的验证码，用于身份验证
  - 分布式加密存储 — [concept] 分布式架构下的加密数据存储方式
  - 云通讯 — [concept] 基于云计算的通信服务
  - 澎贝数科 — [product] aliases=PalmPay,澎贝数科PalmPay 服务于非洲用户的电子支付平台，金融科技企业。
  - 电子支付平台 — [concept] 提供电子支付服务的平台。
  - 数字化营销服务 — [concept] 利用数字技术进行的营销服务。
  - 加密存储 — [concept] 平台数据加密存储功能。
  - 金融科技 — [concept] 行业类别，指金融与科技结合。
  - 电子支付 — [concept] 通过电子方式进行的支付服务。
  - 转账汇款 — [concept] 通过电子方式进行的转账和汇款服务。
  - 手机话费及流量充值 — [contact] 为手机充值话费和流量的服务。

---BEGIN DOCUMENT---
## **3.1 行业案例-澎贝数科PalmPay**
**客户**：**澎贝数科PalmPay**
**行业**：金融科技
**概况**：**服务于非洲用户的电子支付平台**，非洲增长最快的金融科技企业，提供电子支付、转账汇款、手机话费及流量充值、水电煤及有线电视缴费等服务，满足多方位支付需求并提供**数字化营销服务**。
方案应用
**应用区域：非洲全区域**
短信（验证码、营销、通知）
语音验证码
云呼叫中心
语音群呼
**颂量方案**：
达成效果
短信+语音结合，**验证信息回填率提高至80%**；
语音群呼向客户传递营销/通知信息，**催收/营销效率提升**，**节省人工外呼成本**；
借助颂量通讯资源，信息触达范围更广，**满足**更多**偏远地区通信需求**。
12
**e7d195523061f1c0859b7cdd7aa4ed7f59b9c7161f3af37f0BDF2582CD93AA24E9018C3B25F5385FA56D470EC8B0305D4B45E7D748633E730D153E6489994AF4EF700BA2C800A5572795684B1ADA125391FD79B07F4543FC4BEB9F1C00A2FE5470F894C326760DEDFCF3C6CF2D3811A734E5F127DC9578D344C30CC4257ED74204D186F495224879**
**四、 我们的优势**
**20年云通讯行业沉淀**
核心团队深耕行业近20年，深刻洞察主流出海市场政策和需求
**01**
**全球优质通信资源**
集合近1000家运营商资源，快速匹配需求
**03**
**高效、安全的CPaaS平台**
集合短信、语音等服务，多区域多节点分布式加密存储
**05**
我们的优势
**02**
**10多个全球分支机构**
业务覆盖全球200+国家和地区
**04**
**重点国家直连资源**
东南亚、中东、南美洲、非洲等热门出海市场100+直连资源
**06**
**7/24/365·客户服务**
顾问式客户服务快速解决问题
13
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
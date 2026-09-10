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

Document: 颂量ITNIO TECH-2026.05.15.pptx [part 1]

Known glossary terms (extract relations ONLY between these):
  - 颂量ITNIOTECH — [product] aliases=ITNIOTECH,颂量,颂量ITNIO 颂量（ITNIO TECH）品牌名称，指代该公司的产品与服务。
  - 国际短信 — [product] 一种跨国短信发送服务，属于通讯产品。
  - 短信验证码 — [product] 通过短信发送的验证码服务，用于身份验证。
  - 通知短信 — [product] 用于向用户发送通知类信息的短信服务
  - 营销短信 — [product] 用于营销推广的短信服务类型。
  - 双向短信 — [product] 支持用户上行和企业下行双向消息传输的短信服务
  - 国际语音 — [product] 一种跨国语音通话服务，属于通讯产品。
  - 云呼叫中心 — [product] 基于云的呼叫中心服务，支持人工和自动外呼。
  - 语音群呼 — [product] 批量外呼服务，支持群呼后发送短信和转接人工。
  - DID全球虚拟号码 — [product] aliases=DID号码 全球虚拟电话号码服务，支持主叫和被叫。
  - AI语音 — [product] 使用AI机器人代替人工进行电话对话的服务。
  - 语音验证码 — [product] 通过语音电话播报的验证码，用于身份验证
  - API — [concept] aliases=API接入方式 应用程序编程接口，用于开发者调用服务
  - 云通讯 — [concept] 基于云计算的通信服务
  - 出海企业 — [concept] 面向海外市场拓展业务的企业
  - 技威时代 — [product] aliases=GWELLTIMES,GWELTIMES,技威时代GWELLTIMES 客户公司名称，专注于移动互联智能安全产品。
  - BigSeller — [product] aliases=店小秘ERP 店小秘旗下专为东南亚卖家打造的本土电商ERP产品。
  - 澎贝数科 — [product] aliases=PalmPay,澎贝数科PalmPay 服务于非洲用户的电子支付平台，金融科技企业。
  - 深圳市颂量科技有限公司 — [product] 颂量ITNIO TECH的注册公司全称。
  - 跨境电商 — [concept] 行业类别，指跨境电子商务。
  - 金融科技 — [concept] 行业类别，指金融与科技结合。
  - 社交泛娱乐 — [concept] 行业类别，指社交和泛娱乐领域。

---BEGIN DOCUMENT---
## **颂量ITNIO TECH**
**深圳市颂量科技有限公司**
**www.itniotech.cn**
01
公司介绍
03
行业案例
02
产品服务
04
我们的优势
## **一、 公司介绍**
**颂量ITNIO TECH**拥有一支深耕行业近20年的核心团队，员工人数高达600+人，其中研发团队250+人、策略运营团队150+人，专注于为全球出海企业提供一站式多渠道**智能验证、营销及通知解决方案**。我们融合了**国际短信、国际语音、DID全球虚拟号码、云呼叫中心**等多个主流通讯渠道，助力出海企业轻松连接全球。
目前，颂量已为跨境电商、金融科技、社交娱乐、国际物流等行业的5,000余家企业提供服务，与店小秘**BigSeller**、技威时代、澎贝数科PalmPay等行业知名企业都达成了合作。
### **20年**
**云通讯行业沉淀**
### **600+团队**
**产研占比达40%**
### **10+**
**全球分支机构**
### **7\*24\*365**
**专业客户服务**
### **5,000+**
**全球服务企业**
### **200+**
**服务国家和地区**
03
## **二、 产品服务**
ITNIO TECH产品和服务
### **语音产品**
短信验证码
营销短信
通知短信
双向短信
DID全球虚拟号码
云呼叫中心
语音验证码
语音群呼
AI语音
行业应用
银行金融
出海游戏
出海教育
国际物流
社交泛娱乐
跨境电商
手机终端制造
04
## **2.1 国际短信**
**产品**
**服务特色**
**短信验证码**
优化路由设置，让身份验证更高效
**通知短信**
在恰当的时机给客户和目标人群发送短信通知提醒
**应用场景**
**对接方式**
用户注册/身份确认/找回密码/随机密码/交易确认等
API
服务通知/物流通知/支付通知/活动确认/系统通知/会员关怀等
API/开箱即用
**营销短信**
多种通道精准触达目标客户群体
**双向短信**
双向消息传递，以安全、私密、双向的方式建立客户联系
API/开箱即用
推广获客/新品上市/活动促销/二次营销等
预约确认/客户反馈/信息收集等
API/开箱即用
05
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
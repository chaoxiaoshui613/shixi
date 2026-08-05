You are a security domain terminology extraction expert.
Extract industry-specific terms, acronyms, jargon, and concepts from the document below.

Taxonomy:
  acronym  — abbreviation (e.g. WAF, DDoS, CDN)
  concept  — domain-specific idea (e.g. zero trust, penetration testing, WebShell)
  product  — product or tool name (e.g. Burp Suite, Metasploit)
  jargon   — industry slang (e.g. 肉鸡, 薅羊毛)

Rules:
- Only extract terms with clear domain specificity
- Each term needs a plain-language explanation (1-2 sentences in Chinese)
- Include English variants/aliases when relevant
- Prioritize terms a non-expert reader would not understand
- Return ONLY valid JSON, no markdown fences, no commentary

Output format:
{"terms": [{"term": "...", "plain": "...", "category": "...", "variants": [...]}]}

---

Document: 颂量ITNIO TECH-2026.05.15.pptx (part 1/2)

---BEGIN DOCUMENT CHUNK---
## **颂量ITNIO TECH**
**深圳市颂量科技有限公司** **www.itniotech.cn** 01 公司介绍 03 行业案例 02 产品服务 04 我们的优势

## **一、 公司介绍**
**颂量ITNIO TECH**拥有一支深耕行业近20年的核心团队，员工人数高达600+人，其中研发团队250+人、策略运营团队150+人，专注于为全球出海企业提供一站式多渠道**智能验证、营销及通知解决方案**。我们融合了**国际短信、国际语音、DID全球虚拟号码、云呼叫中心**等多个主流通讯渠道，助力出海企业轻松连接全球。 目前，颂量已为跨境电商、金融科技、社交娱乐、国际物流等行业的5,000余家企业提供服务，与店小秘**BigSeller**、技威时代、澎贝数科PalmPay等行业知名企业都达成了合作。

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
**服务国家和地区** 03

## **二、 产品服务**
ITNIO TECH产品和服务

### **语音产品**
短信验证码 营销短信 通知短信 双向短信 DID全球虚拟号码 云呼叫中心 语音验证码 语音群呼 AI语音 行业应用 银行金融 出海游戏 出海教育 国际物流 社交泛娱乐 跨境电商 手机终端制造 04

## **2.1 国际短信**
**产品** **服务特色** **短信验证码** 优化路由设置，让身份验证更高效 **通知短信** 在恰当的时机给客户和目标人群发送短信通知提醒 **应用场景** **对接方式** 用户注册/身份确认/找回密码/随机密码/交易确认等 API 服务通知/物流通知/支付通知/活动确认/系统通知/会员关怀等 API/开箱即用 **营销短信** 多种通道精准触达目标客户群体 **双向短信** 双向消息传递，以安全、私密、双向的方式建立客户联系 API/开箱即用 推广获客/新品上市/活动促销/二次营销等 预约确认/客户反馈/信息收集等 API/开箱即用 05

## **2.2 国际语音**
**产品** **服务特色** **应用场景** **云呼叫中心** 网页端话机，人工拨打电话或系统自动外呼号码人工接听外呼成功的通话 双向沟通 客户服务/营销推广客服调研等 **语音群呼** 自行上传的录音文件进行批量外呼，支持群呼后发送短信和转接人工 用于单向通知 营销拉新/活动推广/消息通知类等 **DID号码** “号码自带线路” 指定固定号码作为呼叫的外显和接听号码 支持主/被叫 营销推广/售后（技术咨询与客诉等） **AI语音** 机器人代替人工打电话，与客户对话，触发提前设置好的意向设置，在后台形成意向数据。 **语音验证码** 通过语音电话的形式播报验证码 智能客服/精准营销/客户回访等 身份验证 注册/密码找回等 **对接方式** SIP/API/开箱即用 API/开箱即用 SIP/API/开箱即用 SIP/API/开箱即用 API 06

## **2.3 一站式CPaas平台**
**颂量ITNIO TECH一站式CPaaS平台**，将**短信、语音**等多种通信渠道集合在一起，为企业提供**智能认证、营销推广**和**信息通知**等云通讯解决方案。 智能路由调度 断网重连 防盗刷和预警机制 加密存储 SIP中继 自动生成统计报表 支持API接入方式 07

### **语音验证码**
**短信、语音** **智能切换验证方式** **智能调度** **多通道** **智能简化对接代码** **注册/登录** **智能验证 高效稳定** **信息认证** **身份验证** **支付确认** 08

## **三. 行业案例**
......

### **主要行业**
金融科技 跨境电商 出海游戏 社交泛娱乐 国际物流 终端制造 09

## **3.1 行业案例-技威时代**
**客户**：**技威时代 GWELLTIMES** **行业**：互联网科技 **概况**：成立于2012年，致力于**移动互联智能安全产品及解决方案**研发，产品主要为智能摄像头、可视门铃、智能泛光灯等，服务遍布**全球209个国和地区**，公司旗下**App**有看头**用户超过8000万**。 方案应用 **应用区域：东南亚地区** 短信验证码 营销短信 通知短信 **颂量方案**： 达成效果 • - 通过品牌专属Sender-ID发送信息，培养用户心智，**提升品牌影响力**；
---END DOCUMENT CHUNK---

Extract industry terms. Return ONLY valid JSON per the schema.
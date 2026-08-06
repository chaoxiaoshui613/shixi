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
  - 短信验证码 — [concept] 通过短信发送的一次性数字或字母验证码，用于验证用户身份，常见于注册、登录、密码找回等场景。
  - 通知短信 — [concept] 向用户发送的提醒或告知类短信，如物流通知、支付确认等，不包含营销内容。
  - 营销短信 — [concept] 用于推广产品或服务的短信，通常包含促销信息、活动通知等，需遵守相关法规。
  - 双向短信 — [concept] 支持用户上行（发送）和企业下行（接收）的短信服务，实现双向交互，常用于客服、问卷等场景。
  - 云呼叫中心 — [concept] 基于云技术的呼叫中心系统，支持电话呼入呼出、坐席管理等功能，无需本地硬件部署。
  - 语音群呼 — [concept] 批量向多个用户发起语音呼叫，常用于通知、催收、营销等场景，可节省人工外呼成本。
  - AI语音 — [concept] 使用机器人代替人工进行电话对话，根据预设意向设置生成后台数据，用于智能客服和精准营销。
  - 语音验证码 — [concept] 通过电话语音播报方式发送的验证码，适用于短信无法送达或用户不便阅读的场景。
  - API — [acronym] 应用程序编程接口（Application Programming Interface），允许不同软件系统之间进行交互和通信。
  - 出海企业 — [jargon] 指将业务拓展到海外市场的中国企业，通常需要跨境通信服务。
  - 云通讯 — [concept] 基于云计算技术的通信服务，包括短信、语音、视频等，企业可通过API或平台使用。
  - 跨境电商 — [concept] 跨境电子商务，指不同国家或地区之间的在线交易活动，涉及国际物流、支付、海关等环节。
  - 金融科技 — [concept] 金融科技（Financial Technology），利用技术改进金融服务的行业，如移动支付、数字信贷等。
  - 国际短信 — [concept] 跨境发送的短信服务，包括验证码、通知和营销短信，需优化路由以提升送达率。
  - 国际语音 — [concept] 跨境语音通信服务，包括云呼叫中心、语音群呼、DID号码和AI语音等。
  - DID全球虚拟号码 — [concept] 全球分布式虚拟电话号码，作为外显和接听号码，支持主叫和被叫，用于营销和售后。
  - 智能验证 — [concept] 结合短信和语音等多种方式自动切换的验证方案，提升验证效率和稳定性。
  - 社交泛娱乐 — [concept] 涵盖社交和娱乐应用的行业，如直播、游戏等，需大量用户验证和通知服务。
  - 出海 — [jargon] 指中国企业拓展海外市场的业务行为，此处特指面向东南亚、非洲等新兴市场的国际化经营。
  - 用户注册/身份确认/找回密码/随机密码/交易确认 — [term] 自动从事实抽取创建（作为目标）: 短信验证码 → used_in
  - 服务通知/物流通知/支付通知/活动确认/系统通知/会员关怀 — [term] 自动从事实抽取创建（作为目标）: 通知短信 → used_in
  - 多种通道精准触达目标客户群体 — [term] 自动从事实抽取创建（作为目标）: 营销短信 → provides
  - 推广获客/新品上市/活动促销/二次营销 — [term] 自动从事实抽取创建（作为目标）: 营销短信 → used_in
  - 预约确认/客户反馈/信息收集 — [term] 自动从事实抽取创建（作为目标）: 双向短信 → used_in
  - 国际短信、国际语音、did全球虚拟号码、云呼叫中心 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → uses
  - 跨境电商、金融科技、社交娱乐、国际物流 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in
  - 银行金融 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in
  - 国际物流 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in
  - 出海游戏 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in
  - 终端制造 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in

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
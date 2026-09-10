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

Document: 颂量ITNIO TECH-2026.05.15.pptx [part 2]

Known glossary terms (extract relations ONLY between these):
  - 颂量ITNIOTECH — [product] aliases=ITNIOTECH,颂量,颂量ITNIO 颂量（ITNIO TECH）品牌名称，指代该公司的产品与服务。
  - CPaaS平台 — [concept] aliases=CPaaS,一站式CPaas平台 通信平台即服务，提供短信、语音等通讯能力的云平台
  - 国际语音 — [product] 一种跨国语音通话服务，属于通讯产品。
  - 云呼叫中心 — [product] 基于云的呼叫中心服务，支持人工和自动外呼。
  - 语音群呼 — [product] 批量外呼服务，支持群呼后发送短信和转接人工。
  - DID全球虚拟号码 — [product] aliases=DID号码 全球虚拟电话号码服务，支持主叫和被叫。
  - AI语音 — [product] 使用AI机器人代替人工进行电话对话的服务。
  - 语音验证码 — [product] 通过语音电话播报的验证码，用于身份验证
  - API — [concept] aliases=API接入方式 应用程序编程接口，用于开发者调用服务
  - 智能路由 — [concept] aliases=智能路由调度 平台功能，用于优化通信路由。
  - 云通讯 — [concept] 基于云计算的通信服务
  - 断网自动重连 — [concept] aliases=断网重连 平台功能，网络断开后自动重连。
  - 防盗刷 — [concept] 防止恶意刷取或滥用的机制
  - 加密存储 — [concept] 平台数据加密存储功能。
  - SIP中继 — [concept] SIP协议的中继服务，用于语音通信。
  - 自动生成统计报表 — [concept] 平台功能，自动生成统计报表。
  - 跨境电商 — [concept] 行业类别，指跨境电子商务。
  - 金融科技 — [concept] 行业类别，指金融与科技结合。
  - 社交泛娱乐 — [concept] 行业类别，指社交和泛娱乐领域。

---BEGIN DOCUMENT---
## **2.2 国际语音**
**产品**
**服务特色**
**应用场景**
**云呼叫中心**
网页端话机，人工拨打电话或系统自动外呼号码人工接听外呼成功的通话
双向沟通
客户服务/营销推广客服调研等
**语音群呼**
自行上传的录音文件进行批量外呼，支持群呼后发送短信和转接人工
用于单向通知
营销拉新/活动推广/消息通知类等
**DID号码**
“号码自带线路”
指定固定号码作为呼叫的外显和接听号码
支持主/被叫
营销推广/售后（技术咨询与客诉等）
**AI语音**
机器人代替人工打电话，与客户对话，触发提前设置好的意向设置，在后台形成意向数据。
**语音验证码**
通过语音电话的形式播报验证码
智能客服/精准营销/客户回访等
身份验证
注册/密码找回等
**对接方式**
SIP/API/开箱即用
API/开箱即用
SIP/API/开箱即用
SIP/API/开箱即用
API
06
## **2.3 一站式CPaas平台**
**颂量ITNIO TECH一站式CPaaS平台**，将**短信、语音**等多种通信渠道集合在一起，为企业提供**智能认证、营销推广**和**信息通知**等云通讯解决方案。
智能路由调度
断网重连
防盗刷和预警机制
加密存储
SIP中继
自动生成统计报表
支持API接入方式
07
### **语音验证码**
**短信、语音**
**智能切换验证方式**
**智能调度**
**多通道**
**智能简化对接代码**
**注册/登录**
**智能验证 高效稳定**
**信息认证**
**身份验证**
**支付确认**
08
## **三. 行业案例**
......
### **主要行业**
金融科技
跨境电商
出海游戏
社交泛娱乐
国际物流
终端制造
09
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
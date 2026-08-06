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
  - CPaaS — [concept] 通信平台即服务（Communications Platform as a Service），一种云服务模式，将短信、语音、视频等通信能力封装为API供开发者集成，帮助企业快速构建通信功能。
  - 云呼叫中心 — [concept] 基于云技术的呼叫中心系统，支持电话呼入呼出、坐席管理等功能，无需本地硬件部署。
  - 语音群呼 — [concept] 批量向多个用户发起语音呼叫，常用于通知、催收、营销等场景，可节省人工外呼成本。
  - DID号码 — [concept] 直接拨入号码（Direct Inward Dialing），一种本地电话号码，可分配给企业用于接听来电，支持本地外显。
  - AI语音 — [concept] 使用机器人代替人工进行电话对话，根据预设意向设置生成后台数据，用于智能客服和精准营销。
  - 语音验证码 — [concept] 通过电话语音播报方式发送的验证码，适用于短信无法送达或用户不便阅读的场景。
  - 智能路由 — [concept] 根据实时网络状况和运营商通道质量，自动选择最优发送路径的技术，以提高消息到达率。
  - 防盗刷 — [concept] 防止恶意攻击者利用系统漏洞或盗取凭证进行非法操作，如批量发送短信造成经济损失。
  - SIP — [acronym] 会话发起协议（Session Initiation Protocol），用于建立、修改和终止多媒体通信会话（如语音、视频）的信令协议。
  - API — [acronym] 应用程序编程接口（Application Programming Interface），允许不同软件系统之间进行交互和通信。
  - 中继 — [concept] 电信网络中连接不同交换机的线路或通道，用于传输语音或数据。
  - 云通讯 — [concept] 基于云计算技术的通信服务，包括短信、语音、视频等，企业可通过API或平台使用。
  - 跨境电商 — [concept] 跨境电子商务，指不同国家或地区之间的在线交易活动，涉及国际物流、支付、海关等环节。
  - 金融科技 — [concept] 金融科技（Financial Technology），利用技术改进金融服务的行业，如移动支付、数字信贷等。
  - 国际语音 — [concept] 跨境语音通信服务，包括云呼叫中心、语音群呼、DID号码和AI语音等。
  - 智能路由调度 — [concept] 根据实时网络状况自动选择最优短信或语音通道，提升送达率和稳定性。
  - 防盗刷和预警机制 — [concept] 检测异常请求并触发预警，防止短信或语音服务被恶意滥用。
  - SIP中继 — [concept] 会话发起协议中继，用于连接企业电话系统与运营商网络，支持语音通信。
  - API接入 — [concept] 通过应用程序接口集成短信、语音等通信服务，实现自动化调用。
  - 智能验证 — [concept] 结合短信和语音等多种方式自动切换的验证方案，提升验证效率和稳定性。
  - 社交泛娱乐 — [concept] 涵盖社交和娱乐应用的行业，如直播、游戏等，需大量用户验证和通知服务。
  - 出海 — [jargon] 指中国企业拓展海外市场的业务行为，此处特指面向东南亚、非洲等新兴市场的国际化经营。
  - api接入方式 — [term] 自动从事实抽取创建（作为目标）: cpaas → supports
  - 加密存储 — [term] 自动从事实抽取创建（作为目标）: cpaas → has_capability
  - 自动生成统计报表 — [term] 自动从事实抽取创建（作为目标）: cpaas → has_capability
  - 断网重连 — [term] 自动从事实抽取创建（作为目标）: cpaas → has_capability
  - 网页端话机，人工拨打电话或系统自动外呼 — [term] 自动从事实抽取创建（作为目标）: 云呼叫中心 → provides
  - 批量外呼，支持群呼后发送短信和转接人工 — [term] 自动从事实抽取创建（作为目标）: 语音群呼 → provides
  - 营销拉新/活动推广/消息通知 — [term] 自动从事实抽取创建（作为目标）: 语音群呼 → used_in
  - 智能客服/精准营销/客户回访 — [term] 自动从事实抽取创建（作为目标）: ai语音 → used_in
  - 国际物流 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in
  - 出海游戏 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in
  - 终端制造 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in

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
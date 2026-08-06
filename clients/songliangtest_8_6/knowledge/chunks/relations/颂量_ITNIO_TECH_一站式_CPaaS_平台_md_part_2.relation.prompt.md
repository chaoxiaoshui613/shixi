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

Document: 颂量 ITNIO TECH 一站式 CPaaS 平台.md [part 2]

Known glossary terms (extract relations ONLY between these):
  - CPaaS — [concept] 通信平台即服务（Communications Platform as a Service），一种云服务模式，将短信、语音、视频等通信能力封装为API供开发者集成，帮助企业快速构建通信功能。
  - 云呼叫中心 — [concept] 基于云技术的呼叫中心系统，支持电话呼入呼出、坐席管理等功能，无需本地硬件部署。
  - 语音群呼 — [concept] 批量向多个用户发起语音呼叫，常用于通知、催收、营销等场景，可节省人工外呼成本。
  - 语音验证码 — [concept] 通过电话语音播报方式发送的验证码，适用于短信无法送达或用户不便阅读的场景。
  - 智能路由 — [concept] 根据实时网络状况和运营商通道质量，自动选择最优发送路径的技术，以提高消息到达率。
  - 通道自动切换 — [concept] 当当前通信通道出现故障或质量下降时，系统自动切换到备用通道，保证服务连续性。
  - 反欺诈保护 — [concept] 用于检测和防止欺诈行为的安全机制，如识别异常请求、防止盗刷等。
  - 防盗刷 — [concept] 防止恶意攻击者利用系统漏洞或盗取凭证进行非法操作，如批量发送短信造成经济损失。
  - 风险预警 — [concept] 系统对潜在风险（如异常流量、安全威胁）进行实时监控并发出警报的机制。
  - 分布式加密存储 — [concept] 将数据分散存储在多个节点，并采用加密技术保护数据安全，防止单点故障和数据泄露。
  - SIP — [acronym] 会话发起协议（Session Initiation Protocol），用于建立、修改和终止多媒体通信会话（如语音、视频）的信令协议。
  - API — [acronym] 应用程序编程接口（Application Programming Interface），允许不同软件系统之间进行交互和通信。
  - SDK — [acronym] 软件开发工具包（Software Development Kit），提供开发所需的工具、库和文档，便于集成特定服务。
  - HTTP Basic Authentication — [concept] 一种简单的HTTP身份验证方法，通过在请求头中发送用户名和密码（Base64编码）进行认证。
  - 运营商直连 — [jargon] 直接与电信运营商建立连接，减少中间环节，提高通信质量和稳定性。
  - 到达率 — [concept] 消息成功送达目标用户的比例，是衡量通信服务质量的重要指标。
  - 软电话 — [concept] 运行在电脑或移动设备上的软件电话，通过互联网进行语音通话，无需传统硬件电话。
  - 坐席 — [jargon] 呼叫中心中处理客户来电或外呼的客服人员或工作席位。
  - 中继 — [concept] 电信网络中连接不同交换机的线路或通道，用于传输语音或数据。
  - 国际语音 — [concept] 跨境语音通信服务，包括云呼叫中心、语音群呼、DID号码和AI语音等。
  - 保障高到达率 — [term] 自动从事实抽取创建（作为目标）: 智能路由 → provides
  - 风险预警机制 — [term] 自动从事实抽取创建（作为目标）: 防盗刷 → provides
  - 标准中继能力 — [term] 自动从事实抽取创建（作为目标）: sip → supports
  - 100+家运营商直连 — [term] 自动从事实抽取创建（作为目标）: cpaas → uses
  - 请求频率控制 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 可视化统计报表 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 断网自动重连 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 加密存储 — [term] 自动从事实抽取创建（作为目标）: cpaas → has_capability

---BEGIN DOCUMENT---
### 2.2 国际语音五大产品线
表格1：
列包括：产品、服务特色、落地应用场景、对接方式。
产品为云呼叫中心；服务特色为网页端内置软电话，支持人工主动外呼、系统自动外呼，外呼接通后人工接听双向对话；落地应用场景为跨境客户双向客服沟通、海外营销推广、用户调研回访；对接方式为SIP / API / 开箱即用后台。
产品为语音群呼；服务特色为企业自主上传录音文件批量外呼，群呼完成后可自动补发短信、一键转接人工坐席；落地应用场景为单向消息通知、营销拉新、海外活动推广、账单提醒通知；对接方式为API / 开箱即用后台。
产品为DID 号码；服务特色为“号码自带专属线路”，分配本地固定外显接听号码，支持本地主叫、被叫全流程通话；落地应用场景为海外售后技术咨询、客户客诉处理、长期品牌营销外呼；对接方式为SIP / API / 开箱即用后台。
产品为AI 语音；服务特色为智能机器人替代人工外呼，自动和海外客户对话交互，识别客户意向并后台自动生成意向数据；落地应用场景为智能自动客服、精准电话营销、存量客户回访调研；对接方式为SIP / API / 开箱即用后台。
产品为语音验证码；服务特色为通过境外语音电话播报数字验证码，作为短信验证补充渠道；落地应用场景为海外账号注册、密码找回、高安全等级身份核验；对接方式为API。
### 2.3 一站式 CPaaS 管理平台核心功能
- 服务覆盖与规模
- 覆盖范围：覆盖200+国家和地区。 - 运营商资源：拥有100+家运营商直连，整合全球500+优质运营商资源。
- 核心技术亮点
- 自研智能路由与通道自动切换，保障高到达率 - 内建反欺诈保护机制 - 断网自动重连 - 防盗刷 + 风险预警机制 - 分布式加密存储 - SIP 标准中继能力 - 自动生成可视化统计报表
- 开发者支持
- 提供完善API与易用SDK，可在短时间内启动并运行我们的服务 - 支持HTTP Basic Authentication。 - 提供免费试用。 - 具备请求频率控制等安全功能。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
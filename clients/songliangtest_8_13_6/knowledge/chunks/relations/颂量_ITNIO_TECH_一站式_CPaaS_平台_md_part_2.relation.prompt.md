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
  - CPaaS平台 — [concept] aliases=CPaaS,一站式CPaas平台 通信平台即服务，提供短信、语音等通讯能力的云平台
  - 国际语音 — [product] 一种跨国语音通话服务，属于通讯产品。
  - 云呼叫中心 — [product] 基于云的呼叫中心服务，支持人工和自动外呼。
  - 语音群呼 — [product] 批量外呼服务，支持群呼后发送短信和转接人工。
  - 语音验证码 — [product] 通过语音电话播报的验证码，用于身份验证
  - API — [concept] aliases=API接入方式 应用程序编程接口，用于开发者调用服务
  - SDK — [acronym] aliases=软件开发工具包 软件开发工具包，用于集成开发者服务
  - 智能路由 — [concept] aliases=智能路由调度 平台功能，用于优化通信路由。
  - 反欺诈保护 — [concept] 防止欺诈行为的保护机制
  - 分布式加密存储 — [concept] 分布式架构下的加密数据存储方式
  - 可视化统计报表 — [concept] 以可视化形式呈现的统计数据报表
  - 运营商直连 — [concept] aliases=运营商直连通道 与运营商直接连接的通信资源通道。
  - 断网自动重连 — [concept] aliases=断网重连 平台功能，网络断开后自动重连。
  - 防盗刷 — [concept] 防止恶意刷取或滥用的机制
  - 风险预警 — [concept] aliases=风控预警 对潜在风险进行提前警示的机制
  - 请求频率控制 — [concept] 限制请求频率以保障系统安全的功能
  - 免费试用 — [concept] 允许用户免费体验服务的模式
  - 加密存储 — [concept] 平台数据加密存储功能。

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
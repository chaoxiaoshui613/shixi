You are a security domain fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples).

Use these predicate types:
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎

Rules:
1. subject MUST exactly match a term from the provided list — do not modify, combine, or invent terms
2. object can be a glossary term OR a short free-text description (max 30 chars)
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. Only extract facts with clear supporting text — don't invent
6. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive"}
]}

---

Document: 颂量ITNIO TECH-2026.05.15.pptx [part 1] [subpart 1] [subpart 2]

Known glossary terms (reference these as subjects):
  - 国际短信 — [concept] 面向海外国家和地区发送的短信服务，需与各国运营商对接，常用于验证码、通知和营销场景。
  - 短信验证码 — [concept] 通过短信发送的一次性数字或字母码，用于验证用户身份或手机号归属，常见于注册、登录、交易确认等场景。
  - 营销短信 — [concept] 企业向用户批量发送的推广类短信，用于新品宣传、促销活动等，是短信服务中的一种业务类型。
  - 通知短信 — [concept] 向用户发送订单状态、物流、服务提醒等非营销类信息的短信。
  - AI语音 — [concept] 融合人工智能的语音通信服务，可用于语音验证码、智能外呼、语音通知等场景。
  - 双向消息 — [concept] 企业与用户之间可以互相发送和接收的消息通信能力，不限于短信，也包括OTT消息等渠道。
  - 云呼叫中心 — [concept] 基于云计算部署的呼叫中心系统，支持坐席管理、路由分配、语音群呼、数据统计等功能，无需自建软交换设备。
  - API — [acronym] 应用程序编程接口（Application Programming Interface），是不同软件系统之间进行数据交换和功能调用的规范接口，云通信平台通常通过 API 向企业提供短信、语音能力。
  - 语音验证码 — [concept] 通过电话语音播报方式向用户下发一次性验证码，是短信验证码的补充渠道，常用于短信无法触达或需要更高安全性的场景。
  - 语音群呼 — [concept] 使用语音网关批量自动拨打电话并播放录音或通知，常用于催收、营销和紧急通知，能大幅减少人工外呼成本。
  - 双向短信 — [concept] 企业与用户之间可互相回复的短信通信方式。
  - 国际语音 — [concept] 面向海外用户的语音通话服务，如验证码播报和客服沟通。
  - DID — [acronym] 直拨入网号码，作为全球虚拟号码用于外呼显号与接听。
  - 开箱即用 — [jargon] 无需复杂开发即可直接使用的服务接入方式。
  - 跨境电商 — [concept] 不同关境的交易主体通过电商平台完成交易、支付和物流的贸易模式，常需本地化运营和通信触达能力。
  - 出海 — [jargon] 中国企业向海外市场拓展业务的说法，尤其指面向东南亚、非洲、中东、拉美等新兴市场开展本地化经营。

---BEGIN DOCUMENT---
短信验证码 营销短信 通知短信 双向短信 DID全球虚拟号码 云呼叫中心 语音验证码 语音群呼 AI语音 行业应用 银行金融 出海游戏 出海教育 国际物流 社交泛娱乐 跨境电商 手机终端制造 04

## **2.1 国际短信**
**产品** **服务特色** **短信验证码** 优化路由设置，让身份验证更高效 **通知短信** 在恰当的时机给客户和目标人群发送短信通知提醒 **应用场景** **对接方式** 用户注册/身份确认/找回密码/随机密码/交易确认等 API 服务通知/物流通知/支付通知/活动确认/系统通知/会员关怀等 API/开箱即用 **营销短信** 多种通道精准触达目标客户群体 **双向短信** 双向消息传递，以安全、私密、双向的方式建立客户联系 API/开箱即用 推广获客/新品上市/活动促销/二次营销等 预约确认/客户反馈/信息收集等 API/开箱即用 05

## **2.2 国际语音**
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
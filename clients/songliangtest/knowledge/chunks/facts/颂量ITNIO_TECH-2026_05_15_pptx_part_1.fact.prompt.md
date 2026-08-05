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

Document: 颂量ITNIO TECH-2026.05.15.pptx [part 1]

Known glossary terms (reference these as subjects):
  - CPaaS — [acronym] 通信平台即服务（Communications Platform as a Service），一种将短信、语音、视频等通信能力封装为 API/SDK 供开发者调用的云服务平台。
  - 国际短信 — [concept] 面向海外国家和地区发送的短信服务，需与各国运营商对接，常用于验证码、通知和营销场景。
  - 短信验证码 — [concept] 通过短信发送的一次性数字或字母码，用于验证用户身份或手机号归属，常见于注册、登录、交易确认等场景。
  - 营销短信 — [concept] 企业向用户批量发送的推广类短信，用于新品宣传、促销活动等，是短信服务中的一种业务类型。
  - 通知短信 — [concept] 向用户发送订单状态、物流、服务提醒等非营销类信息的短信。
  - AI语音 — [concept] 融合人工智能的语音通信服务，可用于语音验证码、智能外呼、语音通知等场景。
  - 双向消息 — [concept] 企业与用户之间可以互相发送和接收的消息通信能力，不限于短信，也包括OTT消息等渠道。
  - 云呼叫中心 — [concept] 基于云计算部署的呼叫中心系统，支持坐席管理、路由分配、语音群呼、数据统计等功能，无需自建软交换设备。
  - 出海企业 — [jargon] 指将产品或服务拓展到海外市场的中国企业，需要解决跨境通信、用户验证等合规与触达问题。
  - 智能路由 — [concept] 系统根据运营商状态、价格、送达率等因素自动选择最优短信或语音发送通道的技术。
  - 防盗刷 — [jargon] 行业黑话，指防止攻击者恶意利用平台接口、账号或验证码机制高频刷取额资源、滥发消息或盗取利益的安全防护措施。
  - API — [acronym] 应用程序编程接口（Application Programming Interface），是不同软件系统之间进行数据交换和功能调用的规范接口，云通信平台通常通过 API 向企业提供短信、语音能力。
  - Sender-ID — [concept] 短信发送时显示在用户手机上的发送方标识，可为品牌名或号码，用于提升品牌信任度。
  - 金融科技 — [concept] 用技术手段改造金融服务的行业，涉及移动支付、数字银行、风控等业务。
  - 语音验证码 — [concept] 通过电话语音播报方式向用户下发一次性验证码，是短信验证码的补充渠道，常用于短信无法触达或需要更高安全性的场景。
  - 语音群呼 — [concept] 使用语音网关批量自动拨打电话并播放录音或通知，常用于催收、营销和紧急通知，能大幅减少人工外呼成本。
  - 双向短信 — [concept] 企业与用户之间可互相回复的短信通信方式。
  - 国际语音 — [concept] 面向海外用户的语音通话服务，如验证码播报和客服沟通。
  - DID — [acronym] 直拨入网号码，作为全球虚拟号码用于外呼显号与接听。
  - SIP中继 — [acronym] 用SIP协议连接企业电话系统与运营商网络，支持语音传输。
  - 智能路由调度 — [concept] 根据通道质量与成本自动选择最优发送路径的机制。
  - 断网重连 — [jargon] 网络中断后自动重新连接，保证通信稳定。
  - 加密存储 — [concept] 对敏感数据加密后保存，防止泄露。
  - 外呼 — [jargon] 系统或坐席主动向用户拨打电话的服务。
  - 号码自带线路 — [jargon] DID号码本身具备运营商线路，无需额外接入。
  - 开箱即用 — [jargon] 无需复杂开发即可直接使用的服务接入方式。
  - 转接人工 — [jargon] 把通话从机器人或群呼转移给人工坐席处理。
  - 云通讯 — [concept] 基于云计算提供短信、语音等通信服务的模式。
  - 跨境电商 — [concept] 不同关境的交易主体通过电商平台完成交易、支付和物流的贸易模式，常需本地化运营和通信触达能力。
  - 出海 — [jargon] 中国企业向海外市场拓展业务的说法，尤其指面向东南亚、非洲、中东、拉美等新兴市场开展本地化经营。

---BEGIN DOCUMENT---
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
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
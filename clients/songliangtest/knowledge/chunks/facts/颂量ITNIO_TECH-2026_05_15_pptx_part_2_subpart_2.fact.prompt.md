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

Document: 颂量ITNIO TECH-2026.05.15.pptx [part 2] [subpart 2]

Known glossary terms (reference these as subjects):
  - CPaaS — [acronym] 通信平台即服务（Communications Platform as a Service），一种将短信、语音、视频等通信能力封装为 API/SDK 供开发者调用的云服务平台。
  - 云呼叫中心 — [concept] 基于云计算部署的呼叫中心系统，支持坐席管理、路由分配、语音群呼、数据统计等功能，无需自建软交换设备。
  - 分布式加密存储 — [concept] 将数据分散存储在多个节点并加密保护，防止单点故障和数据泄露。
  - 金融科技 — [concept] 用技术手段改造金融服务的行业，涉及移动支付、数字银行、风控等业务。
  - 语音验证码 — [concept] 通过电话语音播报方式向用户下发一次性验证码，是短信验证码的补充渠道，常用于短信无法触达或需要更高安全性的场景。
  - 语音群呼 — [concept] 使用语音网关批量自动拨打电话并播放录音或通知，常用于催收、营销和紧急通知，能大幅减少人工外呼成本。
  - 回填率 — [concept] 用户收到验证码后实际填写并提交的比例，回填率越高说明验证环节的用户体验越好、通道触达越可信。
  - 加密存储 — [concept] 对敏感数据加密后保存，防止泄露。
  - 外呼 — [jargon] 系统或坐席主动向用户拨打电话的服务。
  - 云通讯 — [concept] 基于云计算提供短信、语音等通信服务的模式。
  - 出海 — [jargon] 中国企业向海外市场拓展业务的说法，尤其指面向东南亚、非洲、中东、拉美等新兴市场开展本地化经营。
  - 通讯资源 — [concept] 指短信、语音等通信线路与通道资源，是通信服务商向企业提供全球触达能力的核心基础。

---BEGIN DOCUMENT---
**客户**：**澎贝数科PalmPay** **行业**：金融科技 **概况**：**服务于非洲用户的电子支付平台**，非洲增长最快的金融科技企业，提供电子支付、转账汇款、手机话费及流量充值、水电煤及有线电视缴费等服务，满足多方位支付需求并提供**数字化营销服务**。 方案应用 **应用区域：非洲全区域** 短信（验证码、营销、通知） 语音验证码 云呼叫中心 语音群呼 **颂量方案**： 达成效果 短信+语音结合，**验证信息回填率提高至80%**； 语音群呼向客户传递营销/通知信息，**催收/营销效率提升**，**节省人工外呼成本**； 借助颂量通讯资源，信息触达范围更广，**满足**更多**偏远地区通信需求**。 12 **e7d195523061f1c0859b7cdd7aa4ed7f59b9c7161f3af37f0BDF2582CD93AA24E9018C3B25F5385FA56D470EC8B0305D4B45E7D748633E730D153E6489994AF4EF700BA2C800A5572795684B1ADA125391FD79B07F4543FC4BEB9F1C00A2FE5470F894C326760DEDFCF3C6CF2D3811A734E5F127DC9578D344C30CC4257ED74204D186F495224879** **四、 我们的优势** **20年云通讯行业沉淀** 核心团队深耕行业近20年，深刻洞察主流出海市场政策和需求 **01** **全球优质通信资源** 集合近1000家运营商资源，快速匹配需求 **03** **高效、安全的CPaaS平台** 集合短信、语音等服务，多区域多节点分布式加密存储 **05** 我们的优势 **02** **10多个全球分支机构** 业务覆盖全球200+国家和地区 **04** **重点国家直连资源** 东南亚、中东、南美洲、非洲等热门出海市场100+直连资源 **06** **7/24/365·客户服务** 顾问式客户服务快速解决问题 13

## **4.1 全球10余个分支机构**
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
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

Document: 颂量ITNIO TECH-2026.05.15.pptx [part 2]

Known glossary terms (reference these as subjects):
  - CPaaS — [acronym] 通信平台即服务（Communications Platform as a Service），一种将短信、语音、视频等通信能力封装为 API/SDK 供开发者调用的云服务平台。
  - 短信验证码 — [concept] 通过短信发送的一次性数字或字母码，用于验证用户身份或手机号归属，常见于注册、登录、交易确认等场景。
  - 营销短信 — [concept] 企业向用户批量发送的推广类短信，用于新品宣传、促销活动等，是短信服务中的一种业务类型。
  - 云呼叫中心 — [concept] 基于云计算部署的呼叫中心系统，支持坐席管理、路由分配、语音群呼、数据统计等功能，无需自建软交换设备。
  - 出海企业 — [jargon] 指将产品或服务拓展到海外市场的中国企业，需要解决跨境通信、用户验证等合规与触达问题。
  - 运营商直连 — [concept] 直接与海外电信运营商建立连接，减少中间商环节，以提高短信送达率和稳定性。
  - 分布式加密存储 — [concept] 将数据分散存储在多个节点并加密保护，防止单点故障和数据泄露。
  - ERP — [acronym] 企业资源计划系统，将订单、库存、财务、进销存等业务流程统一管理，跨境电商常使用ERP管理多平台业务。
  - 金融科技 — [concept] 用技术手段改造金融服务的行业，涉及移动支付、数字银行、风控等业务。
  - 语音验证码 — [concept] 通过电话语音播报方式向用户下发一次性验证码，是短信验证码的补充渠道，常用于短信无法触达或需要更高安全性的场景。
  - 语音群呼 — [concept] 使用语音网关批量自动拨打电话并播放录音或通知，常用于催收、营销和紧急通知，能大幅减少人工外呼成本。
  - ISO27001 — [acronym] 信息安全管理体系国际标准，规定组织建立、实施、维护和持续改进信息安全管理体系（ISMS）的要求，是一套系统的安全认证体系。
  - ISO9001 — [acronym] 质量管理体系国际标准，用于证明组织有能力稳定提供满足顾客和法规要求的产品与服务，是企业管理质量能力的基础认证。
  - 回填率 — [concept] 用户收到验证码后实际填写并提交的比例，回填率越高说明验证环节的用户体验越好、通道触达越可信。
  - 云安全联盟 — [concept] 国际性非营利组织（Cloud Security Alliance），致力于定义云安全标准、发布安全最佳实践并推广相关认证，其会员包括众多云服务商和行业机构。
  - 加密存储 — [concept] 对敏感数据加密后保存，防止泄露。
  - 外呼 — [jargon] 系统或坐席主动向用户拨打电话的服务。
  - 云通讯 — [concept] 基于云计算提供短信、语音等通信服务的模式。
  - 跨境电商 — [concept] 不同关境的交易主体通过电商平台完成交易、支付和物流的贸易模式，常需本地化运营和通信触达能力。
  - 运营商直连通道 — [concept] 与海外当地运营商直接对接的短信或语音通道，相比经中间转发的通道更稳定、到达率更高、成本更低。
  - VASP证书 — [acronym] 菲律宾对虚拟资产服务提供商的合规注册或认证，表明企业符合当地虚拟资产相关业务的监管要求。
  - PSE证书 — [acronym] 印度尼西亚的电子系统运营商注册证明，面向印尼提供电子通信、支付等信息服务时需要具备的合规资质。
  - 出海 — [jargon] 中国企业向海外市场拓展业务的说法，尤其指面向东南亚、非洲、中东、拉美等新兴市场开展本地化经营。
  - 通讯资源 — [concept] 指短信、语音等通信线路与通道资源，是通信服务商向企业提供全球触达能力的核心基础。
  - 智能验证解决方案 — [concept] 结合短信、语音、IMEI、网络等多维度信息进行用户身份验证的综合性方案，用于提升验证安全和成功率。

---BEGIN DOCUMENT---
• - 应用颂量营销短信进行新品推广，**新品触达范围更广**；
• - 使用颂量短信验证码，**东南亚各国回填率提升至80%以上**。 10

## **3.1 行业案例-BigSeller**
**客户**：**BigSeller** **行业**：跨境电商 **概况**：店小秘旗下**专为东南亚卖家打造的本土电商ERP**，主要为卖家提供采集搬家、产品刊登、订单处理、进销存管理等多服务，目前**年处理订单量超15亿**，年处理订单交易额超过**134亿美金**。 方案应用 **应用区域：东南亚地区** 短信验证码 **颂量方案**： 达成效果 • - 颂量短信验证码，留存更多真实用户数据和信息，用户**数据真实性提高60%**；
• - 通过电话与用户沟通，**二次沟通的成功率提高至80%**。 11

## **3.1 行业案例-澎贝数科PalmPay**
**客户**：**澎贝数科PalmPay** **行业**：金融科技 **概况**：**服务于非洲用户的电子支付平台**，非洲增长最快的金融科技企业，提供电子支付、转账汇款、手机话费及流量充值、水电煤及有线电视缴费等服务，满足多方位支付需求并提供**数字化营销服务**。 方案应用 **应用区域：非洲全区域** 短信（验证码、营销、通知） 语音验证码 云呼叫中心 语音群呼 **颂量方案**： 达成效果 短信+语音结合，**验证信息回填率提高至80%**； 语音群呼向客户传递营销/通知信息，**催收/营销效率提升**，**节省人工外呼成本**； 借助颂量通讯资源，信息触达范围更广，**满足**更多**偏远地区通信需求**。 12 **e7d195523061f1c0859b7cdd7aa4ed7f59b9c7161f3af37f0BDF2582CD93AA24E9018C3B25F5385FA56D470EC8B0305D4B45E7D748633E730D153E6489994AF4EF700BA2C800A5572795684B1ADA125391FD79B07F4543FC4BEB9F1C00A2FE5470F894C326760DEDFCF3C6CF2D3811A734E5F127DC9578D344C30CC4257ED74204D186F495224879** **四、 我们的优势** **20年云通讯行业沉淀** 核心团队深耕行业近20年，深刻洞察主流出海市场政策和需求 **01** **全球优质通信资源** 集合近1000家运营商资源，快速匹配需求 **03** **高效、安全的CPaaS平台** 集合短信、语音等服务，多区域多节点分布式加密存储 **05** 我们的优势 **02** **10多个全球分支机构** 业务覆盖全球200+国家和地区 **04** **重点国家直连资源** 东南亚、中东、南美洲、非洲等热门出海市场100+直连资源 **06** **7/24/365·客户服务** 顾问式客户服务快速解决问题 13

## **4.1 全球10余个分支机构**
颂量的总部坐落于中国创新之都深圳，目前已在香港、美国、新加坡、菲律宾、印度尼西亚、尼日利亚等**10多个**国家和地区设立了**分支机构**。 **亚洲** 深圳、香港（中国） 新加坡 雅加达（印尼） 北宁（越南） 马尼拉（菲律宾） 达卡（孟加拉） 曼谷（泰国） 印度 **北美洲** 洛杉矶（美国） 圣保罗（巴西） **非洲** 内罗毕（肯尼亚） 拉格斯（尼日利亚） 14

## **4.2 500+优质通信资源**
**颂量集合全球近1000家优质通信资源，快速为出海企业匹配所需通信资源。** **重点优势资源国家与地区** **（运营商直连通道）** **东南亚** 印尼、越南、菲律宾、泰国 **中东** 沙特、阿联酋、土耳其 **拉美** 墨西哥、巴西、秘鲁、哥伦比亚 **非洲** 尼日利亚、肯尼亚、加纳、埃及 **南亚** 印度、孟加拉、巴基斯坦 ...... 仅展示部分案例 15

## **4.3 荣誉和行业认证**
**菲律宾VASP证书** **印度尼西亚PSE证书** **ISO27001信息安全管理体系认证** **ISO9001质量管理体系认证** **中国通信企业协会会员单位** **云安全联盟大中华区会员单位** **深圳市跨境电子商务协会理事单位** 16 CONTACT 深圳市颂量科技有限公司 深圳市龙华区利金城科技工业园T2座21楼 marketing@itniotech.com 400-999-8488 www.itniotech.cn 17 值得信赖的国际 智能验证解决方案提供商 *全球短信语音服务引领者* THANK YOU！ 18

---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
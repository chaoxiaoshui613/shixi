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

Document: 颂量 ITNIO TECH 一站式 CPaaS 平台.md [part 1] [subpart 1]

Known glossary terms (reference these as subjects):
  - CPaaS — [acronym] 通信平台即服务（Communications Platform as a Service），一种将短信、语音、视频等通信能力封装为 API/SDK 供开发者调用的云服务平台。
  - 云通信 — [concept] 基于云计算提供的通讯服务，融合短信、语音、呼叫中心等能力，帮助企业完成用户触达与身份验证。
  - 国际短信 — [concept] 面向海外国家和地区发送的短信服务，需与各国运营商对接，常用于验证码、通知和营销场景。
  - AI语音 — [concept] 融合人工智能的语音通信服务，可用于语音验证码、智能外呼、语音通知等场景。
  - 双向消息 — [concept] 企业与用户之间可以互相发送和接收的消息通信能力，不限于短信，也包括OTT消息等渠道。
  - 云呼叫中心 — [concept] 基于云计算部署的呼叫中心系统，支持坐席管理、路由分配、语音群呼、数据统计等功能，无需自建软交换设备。
  - 出海企业 — [jargon] 指将产品或服务拓展到海外市场的中国企业，需要解决跨境通信、用户验证等合规与触达问题。
  - 运营商直连 — [concept] 直接与海外电信运营商建立连接，减少中间商环节，以提高短信送达率和稳定性。
  - 智能路由 — [concept] 系统根据运营商状态、价格、送达率等因素自动选择最优短信或语音发送通道的技术。
  - 通道自动切换 — [concept] 当一条发送通道失败或质量下降时，系统自动将消息切换到其他可用通道，保证发送成功率。
  - 到达率 — [jargon] 短信或语音消息成功送达目标用户的比例，是衡量云通信服务质量的关键指标。
  - 反欺诈保护机制 — [concept] 通过风控规则识别和拦截恶意请求、虚假号码、刷量行为等，保护企业通信资源不被滥用。
  - 防盗刷 — [jargon] 行业黑话，指防止攻击者恶意利用平台接口、账号或验证码机制高频刷取额资源、滥发消息或盗取利益的安全防护措施。
  - 风险预警 — [concept] 在通信请求出现异常特征时，系统提前发出告警，帮助运营人员及时处置风险。
  - 分布式加密存储 — [concept] 将数据分散存储在多个节点并加密保护，防止单点故障和数据泄露。
  - API — [acronym] 应用程序编程接口（Application Programming Interface），是不同软件系统之间进行数据交换和功能调用的规范接口，云通信平台通常通过 API 向企业提供短信、语音能力。
  - SDK — [acronym] 软件开发工具包（Software Development Kit），集成某一平台或功能的代码库与文档集合，开发者通过引入 SDK 可便捷调用短信、语音等服务。
  - HTTP Basic Authentication — [concept] 一种简单的HTTP身份认证方式，请求头中携带用户名和密码，用于保护API接口访问。
  - 请求频率控制 — [concept] 限制单位时间内API调用次数，防止异常高并发或恶意调用拖垮服务，属于基础安全功能。
  - 加密存储 — [concept] 对敏感数据加密后保存，防止泄露。
  - 云通讯 — [concept] 基于云计算提供短信、语音等通信服务的模式。
  - 出海 — [jargon] 中国企业向海外市场拓展业务的说法，尤其指面向东南亚、非洲、中东、拉美等新兴市场开展本地化经营。

---BEGIN DOCUMENT---
### 1.1 品牌定位与使命
- 官网：颂量ITNIO-国际短信|AI语音|短信验证|一站式全球通讯服务平台 - 品牌定位：全球出海企业一站式云通信 CPaaS 服务商，国际短信语音服务引领者 - 平台定义：颂量 ITNIO TECH 一站式 CPaaS 平台，整合短信、语音、双向消息、云呼叫中心等全渠道通信能力，为出海企业提供智能身份认证、营销推广、全场景信息通知等标准化云通讯解决方案。 - 企业使命：专注服务全球出海企业，打通跨境通信链路，提供低成本、高稳定、全覆盖的用户触达工具，助力企业高效连接全球终端用户。

### 1.2 全球布局与团队实力
1. 总部：中国深圳 2. 全球分支机构：全球 10 + 国家与地区设立线下分支 - 亚洲：深圳、香港（中国）、新加坡、印尼雅加达、越南北宁、菲律宾马尼拉、孟加拉达卡、泰国曼谷、印度 - 北美洲：美国洛杉矶 - 非洲：肯尼亚内罗毕、尼日利亚拉格斯 - 拉美：巴西圣保罗 3. 团队积淀：核心团队拥有近 20 年云通讯行业深耕经验，，员工人数高达600+人，其中研发团队250+人、策略运营团队150+人。 4. 市场覆盖范围：业务辐射全球 200 + 国家和地区，聚焦东南亚、非洲、中东、拉美、南亚五大热门出海赛道，同步覆盖欧美成熟市场。

### 2.3 一站式 CPaaS 管理平台核心功能
- 服务覆盖与规模 - 覆盖范围：覆盖200+国家和地区。 - 运营商资源：拥有100+家运营商直连，整合全球500+优质运营商资源。 - 核心技术亮点 - 自研智能路由与通道自动切换，保障高到达率 - 内建反欺诈保护机制 - 断网自动重连 - 防盗刷 + 风险预警机制 - 分布式加密存储 - SIP 标准中继能力 - 自动生成可视化统计报表 - 开发者支持 - 提供完善API与易用SDK，可在短时间内启动并运行我们的服务 - 支持HTTP Basic Authentication。 - 提供免费试用。 - 具备请求频率控制等安全功能。

## 三、平台核心优势
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
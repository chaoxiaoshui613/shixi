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

Document: 颂量 ITNIO TECH 一站式 CPaaS 平台.md [part 1]

Known glossary terms (extract relations ONLY between these):
  - 颂量ITNIOTECH — [product] aliases=ITNIOTECH,颂量,颂量ITNIO 颂量（ITNIO TECH）品牌名称，指代该公司的产品与服务。
  - CPaaS平台 — [concept] aliases=CPaaS,一站式CPaas平台 通信平台即服务，提供短信、语音等通讯能力的云平台
  - 国际短信 — [product] 一种跨国短信发送服务，属于通讯产品。
  - 短信验证码 — [product] 通过短信发送的验证码服务，用于身份验证。
  - 通知短信 — [product] 用于向用户发送通知类信息的短信服务
  - 营销短信 — [product] 用于营销推广的短信服务类型。
  - 双向短信 — [product] 支持用户上行和企业下行双向消息传输的短信服务
  - 云呼叫中心 — [product] 基于云的呼叫中心服务，支持人工和自动外呼。
  - AI语音 — [product] 使用AI机器人代替人工进行电话对话的服务。
  - API — [concept] aliases=API接入方式 应用程序编程接口，用于开发者调用服务
  - 云通讯 — [concept] 基于云计算的通信服务
  - 出海企业 — [concept] 面向海外市场拓展业务的企业

---BEGIN DOCUMENT---
### 1.1 品牌定位与使命
- 官网：颂量ITNIO-国际短信|AI语音|短信验证|一站式全球通讯服务平台 - 品牌定位：全球出海企业一站式云通信 CPaaS 服务商，国际短信语音服务引领者 - 平台定义：颂量 ITNIO TECH 一站式 CPaaS 平台，整合短信、语音、双向消息、云呼叫中心等全渠道通信能力，为出海企业提供智能身份认证、营销推广、全场景信息通知等标准化云通讯解决方案。 - 企业使命：专注服务全球出海企业，打通跨境通信链路，提供低成本、高稳定、全覆盖的用户触达工具，助力企业高效连接全球终端用户。
### 1.2 全球布局与团队实力
1. 总部：中国深圳
2. 全球分支机构：全球 10 + 国家与地区设立线下分支
- 亚洲：深圳、香港（中国）、新加坡、印尼雅加达、越南北宁、菲律宾马尼拉、孟加拉达卡、泰国曼谷、印度 - 北美洲：美国洛杉矶 - 非洲：肯尼亚内罗毕、尼日利亚拉格斯 - 拉美：巴西圣保罗
3. 团队积淀：核心团队拥有近 20 年云通讯行业深耕经验，，员工人数高达600+人，其中研发团队250+人、策略运营团队150+人。
4. 市场覆盖范围：业务辐射全球 200 + 国家和地区，聚焦东南亚、非洲、中东、拉美、南亚五大热门出海赛道，同步覆盖欧美成熟市场。
### 2.1 国际短信四大产品线
表格1：
列包括：产品、服务特色、落地应用场景、对接方式。
产品为短信验证码；服务特色为智能优化全球路由，身份验证下发高效、回填率高；落地应用场景为海外用户注册、账号身份确认、找回密码、随机安全密码、跨境交易核验；对接方式为API。
产品为通知短信；服务特色为定时 / 批量触发，在合适节点向目标客户推送提醒消息；落地应用场景为物流节点通知、支付交易通知、会员活动确认、系统运维通知、会员关怀触达；对接方式为API / 开箱即用后台。
产品为营销短信；服务特色为多国家专属通信通道，精准匹配区域客群，合规触达海外用户；落地应用场景为新品上市推广、拉新获客、店铺活动促销、存量客户二次营销；对接方式为API / 开箱即用后台。
产品为双向短信；服务特色为支持用户上行 + 企业下行双向消息传输，数据全程加密私密，搭建长效客户沟通链路；落地应用场景为线下预约确认、用户意见反馈、线上问卷信息收集、客户主动咨询回复；对接方式为API / 开箱即用后台。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
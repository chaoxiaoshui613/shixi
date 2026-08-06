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
  - CPaaS — [concept] 通信平台即服务（Communications Platform as a Service），一种云服务模式，将短信、语音、视频等通信能力封装为API供开发者集成，帮助企业快速构建通信功能。
  - 短信验证码 — [concept] 通过短信发送的一次性数字或字母验证码，用于验证用户身份，常见于注册、登录、密码找回等场景。
  - 通知短信 — [concept] 向用户发送的提醒或告知类短信，如物流通知、支付确认等，不包含营销内容。
  - 营销短信 — [concept] 用于推广产品或服务的短信，通常包含促销信息、活动通知等，需遵守相关法规。
  - 双向短信 — [concept] 支持用户上行（发送）和企业下行（接收）的短信服务，实现双向交互，常用于客服、问卷等场景。
  - 云呼叫中心 — [concept] 基于云技术的呼叫中心系统，支持电话呼入呼出、坐席管理等功能，无需本地硬件部署。
  - AI语音 — [concept] 使用机器人代替人工进行电话对话，根据预设意向设置生成后台数据，用于智能客服和精准营销。
  - API — [acronym] 应用程序编程接口（Application Programming Interface），允许不同软件系统之间进行交互和通信。
  - 出海企业 — [jargon] 指将业务拓展到海外市场的中国企业，通常需要跨境通信服务。
  - 云通讯 — [concept] 基于云计算技术的通信服务，包括短信、语音、视频等，企业可通过API或平台使用。
  - 全渠道通信 — [concept] 整合多种通信渠道（如短信、语音、社交媒体等）的统一通信解决方案。
  - 身份认证 — [concept] 验证用户身份的过程，通常通过验证码、密码等方式实现。
  - 回填率 — [jargon] 用户收到验证码后成功填写并提交的比例，是衡量验证码送达和用户体验的重要指标。
  - 国际短信 — [concept] 跨境发送的短信服务，包括验证码、通知和营销短信，需优化路由以提升送达率。
  - 出海 — [jargon] 指中国企业拓展海外市场的业务行为，此处特指面向东南亚、非洲等新兴市场的国际化经营。
  - 智能优化全球路由 — [term] 自动从事实抽取创建（作为目标）: 短信验证码 → provides
  - 多国家专属通信通道 — [term] 自动从事实抽取创建（作为目标）: 营销短信 → provides
  - 覆盖欧美成熟市场 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 智能身份认证 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 全场景信息通知 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 高效连接全球终端用户 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides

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
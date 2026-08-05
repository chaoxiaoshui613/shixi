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

Document: 颂量 ITNIO TECH 一站式 CPaaS 平台.md [part 2]

Known glossary terms (reference these as subjects):
  - 云呼叫中心 — [concept] 基于云计算部署的呼叫中心系统，支持坐席管理、路由分配、语音群呼、数据统计等功能，无需自建软交换设备。
  - 出海企业 — [jargon] 指将产品或服务拓展到海外市场的中国企业，需要解决跨境通信、用户验证等合规与触达问题。
  - 防盗刷 — [jargon] 行业黑话，指防止攻击者恶意利用平台接口、账号或验证码机制高频刷取额资源、滥发消息或盗取利益的安全防护措施。
  - API — [acronym] 应用程序编程接口（Application Programming Interface），是不同软件系统之间进行数据交换和功能调用的规范接口，云通信平台通常通过 API 向企业提供短信、语音能力。
  - SDK — [acronym] 软件开发工具包（Software Development Kit），集成某一平台或功能的代码库与文档集合，开发者通过引入 SDK 可便捷调用短信、语音等服务。
  - 金融科技 — [concept] 用技术手段改造金融服务的行业，涉及移动支付、数字银行、风控等业务。
  - 语音验证码 — [concept] 通过电话语音播报方式向用户下发一次性验证码，是短信验证码的补充渠道，常用于短信无法触达或需要更高安全性的场景。
  - 语音群呼 — [concept] 使用语音网关批量自动拨打电话并播放录音或通知，常用于催收、营销和紧急通知，能大幅减少人工外呼成本。
  - AWS — [product] 亚马逊云科技（Amazon Web Services），是全球使用广泛的云计算服务平台，提供计算、存储、网络、安全等基础设施服务。
  - VASP 证书 — [concept] 虚拟资产服务提供商（Virtual Asset Service Provider）合规证书，如菲律宾央行颁发的数字资产相关业务牌照，用于规范虚拟资产交易与托管。
  - PSE 证书 — [concept] 印度尼西亚电子系统运营商（Penyelenggara Sistem Elektronik）注册证书，是企业在当地运营电子系统、存储用户数据的强制性合规登记。
  - ISO27001 — [acronym] 信息安全管理体系国际标准，规定组织建立、实施、维护和持续改进信息安全管理体系（ISMS）的要求，是一套系统的安全认证体系。
  - ISO9001 — [acronym] 质量管理体系国际标准，用于证明组织有能力稳定提供满足顾客和法规要求的产品与服务，是企业管理质量能力的基础认证。
  - GSMA — [acronym] 全球移动通信系统协会（GSM Association），代表全球移动网络运营商利益、推动移动通信技术标准与行业协作的国际组织。
  - WhatsApp Select — [product] Meta 针对 WhatsApp Business 通信服务提供商的官方合作伙伴认证等级，达到 Select 级别意味着该服务商在技术能力、合规性和客户服务方面获得 Meta 官方认可。
  - MCC — [acronym] 移动国家码（Mobile Country Code），由国际电信联盟分配，用于识别移动通信用户所属国家的三位数字代码。
  - MNC — [acronym] 移动网络码（Mobile Network Code），与移动国家码结合，用于在某一国家内唯一识别某一移动通信网络。
  - SMS — [acronym] 短消息服务（Short Message Service），移动电话网络中最基础的文本通信方式，在国内常称“短信”。
  - RCS — [acronym] 富媒体通信服务（Rich Communication Services），可视为短信的增强版，支持图片、视频、位置、交互按钮等多媒体消息，是 5G 时代消息服务的重要方向。
  - 风控预警 — [concept] 风险控制与预警机制，通过对用户行为、接口请求等数据的实时分析，识别异常流量、盗用、欺诈等风险并提前告警处置。
  - 全链路数据加密 — [concept] 从数据产生、传输、存储到使用全程采用加密保护，确保数据在通信平台内部各环节均不被泄露或被篡改。
  - 分布式节点架构 — [concept] 将服务能力和数据分散部署在多个地理位置的节点上，避免单点故障，提升系统可用性、响应速度与容灾能力。
  - 送达率 — [concept] 通信消息（短信、语音等）成功送达目标用户的比例，是衡量通信服务商资源质量和通道稳定性的关键指标。
  - 回填率 — [concept] 用户收到验证码后实际填写并提交的比例，回填率越高说明验证环节的用户体验越好、通道触达越可信。
  - 运营商专线 — [jargon] 服务商与当地通信运营商建立的直连专有线路，无需经过互联网公共链路或第三方转接，可显著提升通信成功率与稳定性。
  - 第三方通道 — [concept] 经第三方通信服务商中转接续的不直接由原运营商提供的消息或语音线路，通常作为补充资源以覆盖直连资源无法触达的地区。
  - 云安全联盟 — [concept] 国际性非营利组织（Cloud Security Alliance），致力于定义云安全标准、发布安全最佳实践并推广相关认证，其会员包括众多云服务商和行业机构。
  - 加密存储 — [concept] 对敏感数据加密后保存，防止泄露。
  - 外呼 — [jargon] 系统或坐席主动向用户拨打电话的服务。
  - 云通讯 — [concept] 基于云计算提供短信、语音等通信服务的模式。
  - 跨境电商 — [concept] 不同关境的交易主体通过电商平台完成交易、支付和物流的贸易模式，常需本地化运营和通信触达能力。
  - 出海 — [jargon] 中国企业向海外市场拓展业务的说法，尤其指面向东南亚、非洲、中东、拉美等新兴市场开展本地化经营。

---BEGIN DOCUMENT---
1. 客户基础信息 非洲头部电子支付平台，非洲增长速度领先的金融科技企业；业务包含跨境转账、话费流量充值、水电有线电视缴费、数字化营销服务。 2. 落地区域：非洲全区域 3. 采用颂量方案：短信（验证码 / 营销 / 通知）、语音验证码、语音群呼、云呼叫中心 4. 落地效果 - 短信 + 语音双渠道验证结合，支付验证码用户回填率提升至 80%； - 语音群呼批量推送催收、营销通知，大幅减少人工外呼人力成本，催收、营销效率提升； - 覆盖非洲偏远国家通信资源，触达更多下沉用户，满足全非洲地区通信需求。

### 5.1 技术基础设施
底层搭载亚马逊云科技 AWS，系统稳定运行 99.99%；企业迁移 AWS 后获得明确效能提升：用户规模增长 25%、综合通信成本降低 30%、接口平均响应时长减少 30%、季度迭代新功能数量提升 20%、客户投诉率下降 20%。

### 5.2 行业资质与认证
1. 区域运营商合规证书：菲律宾 VASP 证书、印度尼西亚 PSE 证书 2. 国际标准化认证：ISO27001 信息安全管理体系、ISO9001 质量管理体系 3. 行业协会资质：中国通信企业协会会员、云安全联盟大中华区会员、深圳市跨境电子商务协会理事单位 4. 国际行业组织：2026 年 4 月正式加入 GSMA；2025 年 1 月成为 Meta WhatsApp Select 等级 BMP（国内少数获此资质服务商）

### 5.3 行业荣誉奖项
- 2023 年度金海奖「优质服务商」 - 2023 年度鲸鸣奖「年度新势力出海服务商」 - 2024 年度金海奖「优质服务商」 - 2024 年度方舟奖「年度最佳云通讯服务商」 - 2024 年度匠心赋能服务奖 - 2024 年度鲸鸣奖「优秀出海服务商」

### 5.4、典型市场表现
- 以印度市场为例，2024年数据显示金融、社交等行业客户使用颂量短信可达到86%-92%的回填率。

### 6.1 客户规模统一口径
全球服务 5000 + 出海企业客户，覆盖金融科技、跨境电商、社交泛娱乐、国际物流等主流出海赛道。

### 6.2 媒体与行业内容资产
1. 权威媒体报道：亚马逊云科技官方案例、ChinaDaily、DoNews、亿邦动力、中新社等 2. 自有内容矩阵 - 中文官网博客：通信行业术语科普（MCC/MNC/SMS/RCS 等）、产品实操指南、出海行业解决方案、展会企业动态 - 行业白皮书：《2026 金融科技白皮书：AI 驱动下的数字信贷与智能通信新范式》 3. 开发者服务：多语言 API 代码示例、完整 SDK 开发文档、免费产品试用通道

## 七、对外统一标准口径（业务高频问答）
1. 运营商资源区分 - 100+：东南亚、非洲、中东等热门市场直连运营商专线资源 - 近 1000 家：全球整合全部通信运营商资源（直连 + 第三方通道） - 500+：平台展示可落地优质合作运营商 2. 交付能力 - 短信 / 语音通道综合送达率稳定 99%，全球专线保障通道稳定性 3. 服务支持 - 7×24 全年无休技术 & 商务服务，一对一专属售后顾问 4. 数据安全 - 全链路数据加密存储，分布式节点架构，风控预警防盗刷，用户数据真实可追溯 5. 价格说明：根据企业行业、下发量级、目标国家定制报价，具体单价不对外统一公示

## 八、官方联系方式
- 全国咨询热线：400-999-8488 - 客户技术服务邮箱：service@itniotech.com - 商务合作洽谈邮箱：marketing@itniotech.com - 媒体采访联络邮箱：press@itniotech.com

---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
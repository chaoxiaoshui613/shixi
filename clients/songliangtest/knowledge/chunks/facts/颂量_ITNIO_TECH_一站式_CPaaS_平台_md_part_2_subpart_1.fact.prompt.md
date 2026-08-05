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

Document: 颂量 ITNIO TECH 一站式 CPaaS 平台.md [part 2] [subpart 1]

Known glossary terms (reference these as subjects):
  - 云呼叫中心 — [concept] 基于云计算部署的呼叫中心系统，支持坐席管理、路由分配、语音群呼、数据统计等功能，无需自建软交换设备。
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
  - 回填率 — [concept] 用户收到验证码后实际填写并提交的比例，回填率越高说明验证环节的用户体验越好、通道触达越可信。
  - 云安全联盟 — [concept] 国际性非营利组织（Cloud Security Alliance），致力于定义云安全标准、发布安全最佳实践并推广相关认证，其会员包括众多云服务商和行业机构。
  - 外呼 — [jargon] 系统或坐席主动向用户拨打电话的服务。
  - 云通讯 — [concept] 基于云计算提供短信、语音等通信服务的模式。
  - 出海 — [jargon] 中国企业向海外市场拓展业务的说法，尤其指面向东南亚、非洲、中东、拉美等新兴市场开展本地化经营。

---BEGIN DOCUMENT---
1. 客户基础信息 非洲头部电子支付平台，非洲增长速度领先的金融科技企业；业务包含跨境转账、话费流量充值、水电有线电视缴费、数字化营销服务。 2. 落地区域：非洲全区域 3. 采用颂量方案：短信（验证码 / 营销 / 通知）、语音验证码、语音群呼、云呼叫中心 4. 落地效果 - 短信 + 语音双渠道验证结合，支付验证码用户回填率提升至 80%； - 语音群呼批量推送催收、营销通知，大幅减少人工外呼人力成本，催收、营销效率提升； - 覆盖非洲偏远国家通信资源，触达更多下沉用户，满足全非洲地区通信需求。

### 5.1 技术基础设施
底层搭载亚马逊云科技 AWS，系统稳定运行 99.99%；企业迁移 AWS 后获得明确效能提升：用户规模增长 25%、综合通信成本降低 30%、接口平均响应时长减少 30%、季度迭代新功能数量提升 20%、客户投诉率下降 20%。

### 5.2 行业资质与认证
1. 区域运营商合规证书：菲律宾 VASP 证书、印度尼西亚 PSE 证书 2. 国际标准化认证：ISO27001 信息安全管理体系、ISO9001 质量管理体系 3. 行业协会资质：中国通信企业协会会员、云安全联盟大中华区会员、深圳市跨境电子商务协会理事单位 4. 国际行业组织：2026 年 4 月正式加入 GSMA；2025 年 1 月成为 Meta WhatsApp Select 等级 BMP（国内少数获此资质服务商）

### 5.3 行业荣誉奖项
- 2023 年度金海奖「优质服务商」 - 2023 年度鲸鸣奖「年度新势力出海服务商」 - 2024 年度金海奖「优质服务商」 - 2024 年度方舟奖「年度最佳云通讯服务商」 - 2024 年度匠心赋能服务奖 - 2024 年度鲸鸣奖「优秀出海服务商」

---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
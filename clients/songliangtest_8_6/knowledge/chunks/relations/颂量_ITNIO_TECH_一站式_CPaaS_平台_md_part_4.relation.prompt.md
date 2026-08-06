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

Document: 颂量 ITNIO TECH 一站式 CPaaS 平台.md [part 4]

Known glossary terms (extract relations ONLY between these):
  - 云呼叫中心 — [concept] 基于云技术的呼叫中心系统，支持电话呼入呼出、坐席管理等功能，无需本地硬件部署。
  - 语音群呼 — [concept] 批量向多个用户发起语音呼叫，常用于通知、催收、营销等场景，可节省人工外呼成本。
  - 语音验证码 — [concept] 通过电话语音播报方式发送的验证码，适用于短信无法送达或用户不便阅读的场景。
  - 出海企业 — [jargon] 指将业务拓展到海外市场的中国企业，通常需要跨境通信服务。
  - 云通讯 — [concept] 基于云计算技术的通信服务，包括短信、语音、视频等，企业可通过API或平台使用。
  - 回填率 — [jargon] 用户收到验证码后成功填写并提交的比例，是衡量验证码送达和用户体验的重要指标。
  - 跨境电商 — [concept] 跨境电子商务，指不同国家或地区之间的在线交易活动，涉及国际物流、支付、海关等环节。
  - 金融科技 — [concept] 金融科技（Financial Technology），利用技术改进金融服务的行业，如移动支付、数字信贷等。
  - 下沉用户 — [jargon] 指三四线城市及以下或偏远地区的用户群体，通常互联网渗透率较低，但增长潜力大。
  - AWS — [acronym] 亚马逊云科技（Amazon Web Services），全球领先的云计算服务平台，提供计算、存储、数据库等服务。
  - ISO27001 — [acronym] 信息安全管理体系国际标准，规定组织建立、实施、维护和改进信息安全管理的要求。
  - ISO9001 — [acronym] 质量管理体系国际标准，规定组织满足客户要求和提升客户满意度的质量管理要求。
  - GSMA — [acronym] 全球移动通信系统协会（GSM Association），代表全球移动运营商利益的行业组织。
  - BMP — [acronym] 业务管理平台（Business Management Platform），此处指Meta WhatsApp的合作伙伴资质等级，Select级别为较高认证。
  - 社交泛娱乐 — [concept] 涵盖社交和娱乐应用的行业，如直播、游戏等，需大量用户验证和通知服务。
  - 出海 — [jargon] 指中国企业拓展海外市场的业务行为，此处特指面向东南亚、非洲等新兴市场的国际化经营。
  - 云安全联盟 — [concept] 国际性云计算安全组织，致力于推广云安全最佳实践和标准，大中华区设有分会。
  - 数字化营销服务 — [concept] 利用数字渠道和技术手段开展的营销活动，包括短信营销、社交媒体推广等。
  - 催收 — [jargon] 金融机构对逾期欠款客户进行提醒和追讨的行为，常通过电话、短信等方式进行。
  - 通信资源 — [concept] 指短信、语音等通信服务所需的运营商网络资源，包括通道、号码等。
  - 云安全联盟大中华区 — [term] 自动从事实抽取创建（作为目标）: cpaas → part_of
  - 行业荣誉奖项 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 深圳市跨境电子商务协会理事单位 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → part_of
  - 中国通信企业协会 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → part_of
  - 深圳市跨境电子商务协会 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → part_of
  - 国际物流 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in
  - 非洲全区域 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in

---BEGIN DOCUMENT---
### 4.3 案例 3：澎贝数科 PalmPay（非洲金融科技）
1. 客户基础信息
非洲头部电子支付平台，非洲增长速度领先的金融科技企业；业务包含跨境转账、话费流量充值、水电有线电视缴费、数字化营销服务。
2. 落地区域：非洲全区域
3. 采用颂量方案：短信（验证码 / 营销 / 通知）、语音验证码、语音群呼、云呼叫中心
4. 落地效果
- 短信 + 语音双渠道验证结合，支付验证码用户回填率提升至 80%； - 语音群呼批量推送催收、营销通知，大幅减少人工外呼人力成本，催收、营销效率提升； - 覆盖非洲偏远国家通信资源，触达更多下沉用户，满足全非洲地区通信需求。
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
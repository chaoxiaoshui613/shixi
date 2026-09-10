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
  - 颂量ITNIOTECH — [product] aliases=ITNIOTECH,颂量,颂量ITNIO 颂量（ITNIO TECH）品牌名称，指代该公司的产品与服务。
  - 云呼叫中心 — [product] 基于云的呼叫中心服务，支持人工和自动外呼。
  - 语音群呼 — [product] 批量外呼服务，支持群呼后发送短信和转接人工。
  - 语音验证码 — [product] 通过语音电话播报的验证码，用于身份验证
  - 云通讯 — [concept] 基于云计算的通信服务
  - 出海企业 — [concept] 面向海外市场拓展业务的企业
  - 澎贝数科 — [product] aliases=PalmPay,澎贝数科PalmPay 服务于非洲用户的电子支付平台，金融科技企业。
  - 电子支付平台 — [concept] 提供电子支付服务的平台。
  - 跨境转账 — [concept] 跨越国境的资金转账服务
  - 话费流量充值 — [concept] 为手机话费和流量进行充值服务
  - 水电有线电视缴费 — [concept] 缴纳水电费和有线电视费用的服务
  - 数字化营销服务 — [concept] 利用数字技术进行的营销服务。
  - 亚马逊云科技 — [product] aliases=AWS 亚马逊旗下的云计算服务平台
  - ISO27001信息安全管理体系认证 — [jargon] aliases=ISO27001 信息安全管理体系的国际标准认证。
  - ISO9001质量管理体系认证 — [jargon] aliases=ISO9001 质量管理体系的国际标准认证。
  - GSMA — [acronym] 全球移动通信系统协会
  - 跨境电商 — [concept] 行业类别，指跨境电子商务。
  - 金融科技 — [concept] 行业类别，指金融与科技结合。
  - 社交泛娱乐 — [concept] 行业类别，指社交和泛娱乐领域。
  - 电子支付 — [concept] 通过电子方式进行的支付服务。
  - 深圳市跨境电子商务协会理事单位 — [jargon] 深圳市跨境电子商务协会的理事单位资格。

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
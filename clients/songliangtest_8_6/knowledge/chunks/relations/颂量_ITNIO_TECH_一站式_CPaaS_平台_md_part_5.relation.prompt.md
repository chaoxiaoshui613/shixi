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

Document: 颂量 ITNIO TECH 一站式 CPaaS 平台.md [part 5]

Known glossary terms (extract relations ONLY between these):
  - 防盗刷 — [concept] 防止恶意攻击者利用系统漏洞或盗取凭证进行非法操作，如批量发送短信造成经济损失。
  - API — [acronym] 应用程序编程接口（Application Programming Interface），允许不同软件系统之间进行交互和通信。
  - SDK — [acronym] 软件开发工具包（Software Development Kit），提供开发所需的工具、库和文档，便于集成特定服务。
  - 金融科技 — [concept] 金融科技（Financial Technology），利用技术改进金融服务的行业，如移动支付、数字信贷等。
  - MCC/MNC — [acronym] 移动国家码/移动网络码（Mobile Country Code / Mobile Network Code），用于唯一标识移动网络运营商。
  - SMS — [acronym] 短消息服务（Short Message Service），即传统短信服务。
  - RCS — [acronym] 富通信服务（Rich Communication Services），新一代短信标准，支持多媒体、交互等功能。
  - 白皮书 — [concept] 权威机构发布的报告或指南，通常介绍某一领域的技术、趋势或解决方案。
  - 直连运营商专线 — [concept] 直接与电信运营商建立专用网络连接，用于传输短信或语音流量，通常能提供更高的稳定性和送达率。
  - 第三方通道 — [concept] 通过中间服务商而非直接运营商来发送短信或语音，可能影响送达率和成本。
  - 送达率 — [concept] 短信或语音消息成功发送到目标用户的比例，是衡量通信服务质量的关键指标。
  - 全链路数据加密 — [concept] 数据从发送端到接收端的整个传输过程中都进行加密，确保数据在传输中不被窃取或篡改。
  - 分布式节点架构 — [concept] 将服务部署在多个地理位置不同的服务器节点上，以提高系统的可用性、扩展性和容错能力。
  - 风控预警 — [concept] 通过监控和分析异常行为，提前发现并防范潜在风险（如盗刷、滥用）的机制。
  - 可追溯 — [concept] 能够追踪和验证数据的来源、流向和操作记录，确保数据的真实性和完整性。
  - 下发量级 — [jargon] 企业发送短信或语音消息的数量规模，通常影响服务定价和资源分配。
  - 出海 — [jargon] 指中国企业拓展海外市场的业务行为，此处特指面向东南亚、非洲等新兴市场的国际化经营。
  - 免费产品试用 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 一对一专属售后 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 通信行业术语科普 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 出海行业解决方案 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 产品实操指南 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 展会企业动态 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 权威媒体报道 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 全国咨询热线 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 技术服务邮箱 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 数据加密存储 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 全球专线保障 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 风控预警防盗刷 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 用户数据真实可追溯 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 免费产品试用通道 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 加密存储 — [term] 自动从事实抽取创建（作为目标）: cpaas → has_capability

---BEGIN DOCUMENT---
### 6.2 媒体与行业内容资产
1. 权威媒体报道：亚马逊云科技官方案例、ChinaDaily、DoNews、亿邦动力、中新社等
2. 自有内容矩阵
- 中文官网博客：通信行业术语科普（MCC/MNC/SMS/RCS 等）、产品实操指南、出海行业解决方案、展会企业动态 - 行业白皮书：《2026 金融科技白皮书：AI 驱动下的数字信贷与智能通信新范式》
3. 开发者服务：多语言 API 代码示例、完整 SDK 开发文档、免费产品试用通道
## 七、对外统一标准口径（业务高频问答）
1. 运营商资源区分
- 100+：东南亚、非洲、中东等热门市场直连运营商专线资源 - 近 1000 家：全球整合全部通信运营商资源（直连 + 第三方通道） - 500+：平台展示可落地优质合作运营商
2. 交付能力
- 短信 / 语音通道综合送达率稳定 99%，全球专线保障通道稳定性
3. 服务支持
- 7×24 全年无休技术 & 商务服务，一对一专属售后顾问
4. 数据安全
- 全链路数据加密存储，分布式节点架构，风控预警防盗刷，用户数据真实可追溯
5. 价格说明：根据企业行业、下发量级、目标国家定制报价，具体单价不对外统一公示
## 八、官方联系方式
- 全国咨询热线：400-999-8488 - 客户技术服务邮箱：service@itniotech.com - 商务合作洽谈邮箱：marketing@itniotech.com - 媒体采访联络邮箱：press@itniotech.com
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
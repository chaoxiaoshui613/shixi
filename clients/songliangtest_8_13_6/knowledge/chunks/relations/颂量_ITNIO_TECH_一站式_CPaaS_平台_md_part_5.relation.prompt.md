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
  - 颂量ITNIOTECH — [product] aliases=ITNIOTECH,颂量,颂量ITNIO 颂量（ITNIO TECH）品牌名称，指代该公司的产品与服务。
  - API — [concept] aliases=API接入方式 应用程序编程接口，用于开发者调用服务
  - SDK — [acronym] aliases=软件开发工具包 软件开发工具包，用于集成开发者服务
  - 防盗刷 — [concept] 防止恶意刷取或滥用的机制
  - 风险预警 — [concept] aliases=风控预警 对潜在风险进行提前警示的机制
  - 亚马逊云科技 — [product] aliases=AWS 亚马逊旗下的云计算服务平台
  - 运营商专线 — [concept] 直接连接的运营商通信线路资源
  - 第三方通道 — [concept] 非直连的第三方通信通道资源
  - 送达率 — [concept] 消息成功送达的比例指标
  - 全链路数据加密 — [concept] 整个数据链路进行加密处理的安全措施
  - 分布式节点架构 — [concept] 采用分布式节点部署的系统架构
  - 加密存储 — [concept] 平台数据加密存储功能。
  - 金融科技 — [concept] 行业类别，指金融与科技结合。
  - 全国咨询热线:400-999-8488 — [contact] aliases=全国咨询热线 公开联系方式：全国咨询热线=400-999-8488
  - 客户技术服务邮箱:service@itniotech.com — [contact] aliases=客户技术服务邮箱 公开联系方式：客户技术服务邮箱=service@itniotech.com
  - 商务合作洽谈邮箱:marketing@itniotech.com — [contact] aliases=商务合作洽谈邮箱 公开联系方式：商务合作洽谈邮箱=marketing@itniotech.com
  - 媒体采访联络邮箱:press@itniotech.com — [contact] aliases=媒体采访联络邮箱 公开联系方式：媒体采访联络邮箱=press@itniotech.com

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
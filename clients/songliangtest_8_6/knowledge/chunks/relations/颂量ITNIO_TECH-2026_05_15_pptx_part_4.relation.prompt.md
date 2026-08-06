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

Document: 颂量ITNIO TECH-2026.05.15.pptx [part 4]

Known glossary terms (extract relations ONLY between these):
  - CPaaS — [concept] 通信平台即服务（Communications Platform as a Service），一种云服务模式，将短信、语音、视频等通信能力封装为API供开发者集成，帮助企业快速构建通信功能。
  - 云呼叫中心 — [concept] 基于云技术的呼叫中心系统，支持电话呼入呼出、坐席管理等功能，无需本地硬件部署。
  - 语音群呼 — [concept] 批量向多个用户发起语音呼叫，常用于通知、催收、营销等场景，可节省人工外呼成本。
  - 语音验证码 — [concept] 通过电话语音播报方式发送的验证码，适用于短信无法送达或用户不便阅读的场景。
  - 分布式加密存储 — [concept] 将数据分散存储在多个节点，并采用加密技术保护数据安全，防止单点故障和数据泄露。
  - 云通讯 — [concept] 基于云计算技术的通信服务，包括短信、语音、视频等，企业可通过API或平台使用。
  - 回填率 — [jargon] 用户收到验证码后成功填写并提交的比例，是衡量验证码送达和用户体验的重要指标。
  - 直连资源 — [concept] 与运营商直接对接的通信通道资源，相比间接转接具有更高稳定性和送达率。
  - 金融科技 — [concept] 金融科技（Financial Technology），利用技术改进金融服务的行业，如移动支付、数字信贷等。
  - 出海 — [jargon] 指中国企业拓展海外市场的业务行为，此处特指面向东南亚、非洲等新兴市场的国际化经营。
  - 数字化营销服务 — [concept] 利用数字渠道和技术手段开展的营销活动，包括短信营销、社交媒体推广等。
  - 外呼成本 — [jargon] 企业主动拨打客户电话进行营销或服务所产生的费用，包括人力成本和通信费用。
  - 催收 — [jargon] 金融机构对逾期欠款客户进行提醒和追讨的行为，常通过电话、短信等方式进行。
  - 通信资源 — [concept] 指短信、语音等通信服务所需的运营商网络资源，包括通道、号码等。
  - 多区域多节点分布式加密存储 — [concept] 将数据分散存储在多个地理位置和节点，并采用加密技术保护数据安全的存储方式。
  - 顾问式客户服务 — [concept] 以顾问角色为客户提供专业建议和解决方案的服务模式，而非简单的售后支持。
  - 近1000家运营商资源 — [term] 自动从事实抽取创建（作为目标）: cpaas → uses
  - 重点国家直连资源 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 加密存储 — [term] 自动从事实抽取创建（作为目标）: cpaas → has_capability
  - 20年云通讯行业沉淀 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → has_capability
  - 集合近1000家运营商资源 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → has_capability
  - 验证信息回填率提高至80% — [term] 自动从事实抽取创建（作为目标）: 短信验证码 → provides
  - 非洲全区域 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in
  - 东南亚、中东、南美洲、非洲 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in

---BEGIN DOCUMENT---
## **3.1 行业案例-澎贝数科PalmPay**
**客户**：**澎贝数科PalmPay**
**行业**：金融科技
**概况**：**服务于非洲用户的电子支付平台**，非洲增长最快的金融科技企业，提供电子支付、转账汇款、手机话费及流量充值、水电煤及有线电视缴费等服务，满足多方位支付需求并提供**数字化营销服务**。
方案应用
**应用区域：非洲全区域**
短信（验证码、营销、通知）
语音验证码
云呼叫中心
语音群呼
**颂量方案**：
达成效果
短信+语音结合，**验证信息回填率提高至80%**；
语音群呼向客户传递营销/通知信息，**催收/营销效率提升**，**节省人工外呼成本**；
借助颂量通讯资源，信息触达范围更广，**满足**更多**偏远地区通信需求**。
12
**e7d195523061f1c0859b7cdd7aa4ed7f59b9c7161f3af37f0BDF2582CD93AA24E9018C3B25F5385FA56D470EC8B0305D4B45E7D748633E730D153E6489994AF4EF700BA2C800A5572795684B1ADA125391FD79B07F4543FC4BEB9F1C00A2FE5470F894C326760DEDFCF3C6CF2D3811A734E5F127DC9578D344C30CC4257ED74204D186F495224879**
**四、 我们的优势**
**20年云通讯行业沉淀**
核心团队深耕行业近20年，深刻洞察主流出海市场政策和需求
**01**
**全球优质通信资源**
集合近1000家运营商资源，快速匹配需求
**03**
**高效、安全的CPaaS平台**
集合短信、语音等服务，多区域多节点分布式加密存储
**05**
我们的优势
**02**
**10多个全球分支机构**
业务覆盖全球200+国家和地区
**04**
**重点国家直连资源**
东南亚、中东、南美洲、非洲等热门出海市场100+直连资源
**06**
**7/24/365·客户服务**
顾问式客户服务快速解决问题
13
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
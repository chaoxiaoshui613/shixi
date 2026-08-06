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

Document: 颂量 ITNIO TECH 一站式 CPaaS 平台.md [part 3]

Known glossary terms (extract relations ONLY between these):
  - CPaaS — [concept] 通信平台即服务（Communications Platform as a Service），一种云服务模式，将短信、语音、视频等通信能力封装为API供开发者集成，帮助企业快速构建通信功能。
  - 短信验证码 — [concept] 通过短信发送的一次性数字或字母验证码，用于验证用户身份，常见于注册、登录、密码找回等场景。
  - 通知短信 — [concept] 向用户发送的提醒或告知类短信，如物流通知、支付确认等，不包含营销内容。
  - 营销短信 — [concept] 用于推广产品或服务的短信，通常包含促销信息、活动通知等，需遵守相关法规。
  - 云通讯 — [concept] 基于云计算技术的通信服务，包括短信、语音、视频等，企业可通过API或平台使用。
  - 回填率 — [jargon] 用户收到验证码后成功填写并提交的比例，是衡量验证码送达和用户体验的重要指标。
  - Sender-ID — [concept] 短信发送者标识，用于在短信中显示发送方名称或号码，可提升品牌认知度和用户信任度。
  - 直连资源 — [concept] 与运营商直接对接的通信通道资源，相比间接转接具有更高稳定性和送达率。
  - 反欺诈风控体系 — [concept] 用于识别和防范短信、语音等通信业务中的欺诈行为（如刷量、盗用）的安全机制。
  - 可用性 — [concept] 系统在给定时间内正常运行的时间比例，99.99%表示年停机时间不超过约52.6分钟。
  - ERP — [acronym] 企业资源计划（Enterprise Resource Planning），一种集成管理企业核心业务流程的软件系统。
  - 跨境电商 — [concept] 跨境电子商务，指不同国家或地区之间的在线交易活动，涉及国际物流、支付、海关等环节。
  - 送达率 — [concept] 短信或语音消息成功发送到目标用户的比例，是衡量通信服务质量的关键指标。
  - 国际语音 — [concept] 跨境语音通信服务，包括云呼叫中心、语音群呼、DID号码和AI语音等。
  - 智能摄像头 — [product] 具备联网和智能分析功能的摄像头，用于安全监控，是技威时代的产品之一。
  - 可视门铃 — [product] 带视频功能的门铃，用户可通过手机查看访客，属于智能家居安全产品。
  - 智能泛光灯 — [product] 具备智能控制功能的照明设备，常用于安防场景，可联动摄像头。
  - 出海 — [jargon] 指中国企业拓展海外市场的业务行为，此处特指面向东南亚、非洲等新兴市场的国际化经营。
  - 近1000家运营商资源 — [term] 自动从事实抽取创建（作为目标）: cpaas → uses
  - 多区域多节点部署 — [term] 自动从事实抽取创建（作为目标）: cpaas → has_capability
  - 重点国家直连资源 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 数据加密存储 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 内置反欺诈风控体系 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 系统稳定运行保障 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 一对一售后专属服务 — [term] 自动从事实抽取创建（作为目标）: cpaas → provides
  - 加密存储 — [term] 自动从事实抽取创建（作为目标）: cpaas → has_capability
  - 20年云通讯行业沉淀 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → has_capability
  - 集合近1000家运营商资源 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → has_capability
  - 提升品牌影响力 — [term] 自动从事实抽取创建（作为目标）: sender-id → provides
  - 东南亚地区 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in
  - 东南亚、中东、南美洲、非洲 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in
  - 智能摄像头、可视门铃、智能泛光灯 — [term] 自动从事实抽取创建（作为目标）: 颂量itnio_tech → used_in

---BEGIN DOCUMENT---
## 三、平台核心优势
具体优势要点：
1. 行业沉淀：20年云通讯行业沉淀，核心团队深耕行业近20年，深刻洞察主流出海市场政策和需求。
2. 全球布局：10多个全球分支机构，业务覆盖全球200+国家和地区。
3. 资源规模：全球优质通讯资源，集合近1000家运营商资源，快速匹配需求。
4. 直连优势：重点国家直连资源，东南亚、中东、南美洲、非洲等热门出海市场拥有100+直连资源。
重点直连区域：
- 东南亚：印尼、越南、菲律宾、泰国 - 中东：沙特、阿联酋、土耳其 - 拉美：墨西哥、巴西、秘鲁、哥伦比亚 - 非洲：尼日利亚、肯尼亚、加纳、埃及 - 南亚：印度、孟加拉、巴基斯坦
5. 平台安全：高效、安全的CPaaS平台，多区域多节点部署架构，短信、语音业务统一集成；数据加密存储，内置反欺诈风控体系，系统稳定运行保障 99.99% 可用性。
6. 客户服务：7/24/365+客户服务，全天候专属商务 + 技术顾问对接，快速排查通道、接口、送达率等各类业务问题，一对一售后专属服务。
### 4.1 案例 1：技威时代 GWELTIMES（互联网智能硬件科技）
1. 客户基础信息
成立 2012 年，主营智能摄像头、可视门铃、智能泛光灯等海外智能安防产品；业务覆盖全球 209 个国家地区，旗下海外 App 累计 8000 万 + 终端用户。
2. 落地区域：东南亚地区
3. 采用颂量方案：短信验证码、通知短信、营销短信
4. 落地效果
- 品牌专属 Sender-ID 下发短信，强化海外用户品牌认知，提升品牌影响力； - 营销短信助力新品海外推广，产品触达用户范围显著拓宽； - 短信验证服务落地后，东南亚各国用户验证码回填率提升至 80% 以上。
### 4.2 案例 2：BigSeller 店小秘 ERP（跨境电商）
1. 客户基础信息
店小秘旗下东南亚本土电商 ERP 服务商，提供商品采集刊登、订单处理、进销存全链路管理；年处理订单超 15 亿笔，年交易总额超 134 亿美金。
2. 落地区域：东南亚地区
3. 采用颂量方案：短信验证码
4. 落地效果
- 短信验证筛选真实海外买家，平台用户数据真实性提升 60%； - 配套国际语音外呼工具，订单售后二次客户沟通成功率提升至 80%。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
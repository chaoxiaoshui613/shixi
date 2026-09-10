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
  - 颂量ITNIOTECH — [product] aliases=ITNIOTECH,颂量,颂量ITNIO 颂量（ITNIO TECH）品牌名称，指代该公司的产品与服务。
  - CPaaS平台 — [concept] aliases=CPaaS,一站式CPaas平台 通信平台即服务，提供短信、语音等通讯能力的云平台
  - 短信验证码 — [product] 通过短信发送的验证码服务，用于身份验证。
  - 通知短信 — [product] 用于向用户发送通知类信息的短信服务
  - 营销短信 — [product] 用于营销推广的短信服务类型。
  - 国际语音 — [product] 一种跨国语音通话服务，属于通讯产品。
  - 云通讯 — [concept] 基于云计算的通信服务
  - Sender-ID — [concept] 短信发送者标识，用于品牌展示。
  - 技威时代 — [product] aliases=GWELLTIMES,GWELTIMES,技威时代GWELLTIMES 客户公司名称，专注于移动互联智能安全产品。
  - 智能摄像头 — [product] 具备智能功能的摄像头产品
  - 可视门铃 — [product] 具备可视功能的门铃产品
  - 智能泛光灯 — [product] 具备智能功能的泛光灯产品
  - BigSeller — [product] aliases=店小秘ERP 店小秘旗下专为东南亚卖家打造的本土电商ERP产品。
  - 本土电商ERP — [concept] aliases=ERP 专为特定地区卖家设计的电商企业资源计划系统。
  - 商品采集刊登 — [concept] aliases=产品刊登 电商ERP中的商品采集和刊登功能
  - 订单处理 — [concept] 电商ERP中用于处理订单的功能。
  - 进销存 — [concept] aliases=进销存管理 电商ERP中用于进货、销售和库存管理的功能。
  - 送达率 — [concept] 消息成功送达的比例指标
  - 加密存储 — [concept] 平台数据加密存储功能。
  - 跨境电商 — [concept] 行业类别，指跨境电子商务。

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
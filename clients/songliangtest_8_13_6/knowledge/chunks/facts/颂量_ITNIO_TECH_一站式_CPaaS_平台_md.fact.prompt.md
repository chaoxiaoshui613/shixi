You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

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
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like.
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. For an explicit public contact endpoint written as 'label: value', emit a has_contact fact. Keep the label and exact value together as the object; contact endpoints may become entities.
   Only an explicit public contact endpoint written as 'label: value' may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
6. Only extract facts with clear supporting text — don't invent
7. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: 颂量 ITNIO TECH 一站式 CPaaS 平台.md

Known glossary terms (reference these as subjects):
  - 颂量ITNIOTECH — [product] aliases=ITNIOTECH,颂量,颂量ITNIO 颂量（ITNIO TECH）品牌名称，指代该公司的产品与服务。
  - CPaaS平台 — [concept] aliases=CPaaS,一站式CPaas平台 通信平台即服务，提供短信、语音等通讯能力的云平台
  - 国际短信 — [product] 一种跨国短信发送服务，属于通讯产品。
  - 短信验证码 — [product] 通过短信发送的验证码服务，用于身份验证。
  - 通知短信 — [product] 用于向用户发送通知类信息的短信服务
  - 营销短信 — [product] 用于营销推广的短信服务类型。
  - 双向短信 — [product] 支持用户上行和企业下行双向消息传输的短信服务
  - 国际语音 — [product] 一种跨国语音通话服务，属于通讯产品。
  - 云呼叫中心 — [product] 基于云的呼叫中心服务，支持人工和自动外呼。
  - 语音群呼 — [product] 批量外呼服务，支持群呼后发送短信和转接人工。
  - AI语音 — [product] 使用AI机器人代替人工进行电话对话的服务。
  - 语音验证码 — [product] 通过语音电话播报的验证码，用于身份验证
  - API — [concept] aliases=API接入方式 应用程序编程接口，用于开发者调用服务
  - SDK — [acronym] aliases=软件开发工具包 软件开发工具包，用于集成开发者服务
  - 智能路由 — [concept] aliases=智能路由调度 平台功能，用于优化通信路由。
  - 反欺诈保护 — [concept] 防止欺诈行为的保护机制
  - 分布式加密存储 — [concept] 分布式架构下的加密数据存储方式
  - 可视化统计报表 — [concept] 以可视化形式呈现的统计数据报表
  - 云通讯 — [concept] 基于云计算的通信服务
  - 出海企业 — [concept] 面向海外市场拓展业务的企业
  - 运营商直连 — [concept] aliases=运营商直连通道 与运营商直接连接的通信资源通道。
  - 断网自动重连 — [concept] aliases=断网重连 平台功能，网络断开后自动重连。
  - 防盗刷 — [concept] 防止恶意刷取或滥用的机制
  - 风险预警 — [concept] aliases=风控预警 对潜在风险进行提前警示的机制
  - 请求频率控制 — [concept] 限制请求频率以保障系统安全的功能
  - 免费试用 — [concept] 允许用户免费体验服务的模式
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
  - 运营商专线 — [concept] 直接连接的运营商通信线路资源
  - 第三方通道 — [concept] 非直连的第三方通信通道资源
  - 送达率 — [concept] 消息成功送达的比例指标
  - 全链路数据加密 — [concept] 整个数据链路进行加密处理的安全措施
  - 分布式节点架构 — [concept] 采用分布式节点部署的系统架构
  - 加密存储 — [concept] 平台数据加密存储功能。
  - 跨境电商 — [concept] 行业类别，指跨境电子商务。
  - 金融科技 — [concept] 行业类别，指金融与科技结合。
  - 社交泛娱乐 — [concept] 行业类别，指社交和泛娱乐领域。
  - 电子支付 — [concept] 通过电子方式进行的支付服务。
  - 深圳市跨境电子商务协会理事单位 — [jargon] 深圳市跨境电子商务协会的理事单位资格。
  - 全国咨询热线:400-999-8488 — [contact] aliases=全国咨询热线 公开联系方式：全国咨询热线=400-999-8488
  - 客户技术服务邮箱:service@itniotech.com — [contact] aliases=客户技术服务邮箱 公开联系方式：客户技术服务邮箱=service@itniotech.com
  - 商务合作洽谈邮箱:marketing@itniotech.com — [contact] aliases=商务合作洽谈邮箱 公开联系方式：商务合作洽谈邮箱=marketing@itniotech.com
  - 媒体采访联络邮箱:press@itniotech.com — [contact] aliases=媒体采访联络邮箱 公开联系方式：媒体采访联络邮箱=press@itniotech.com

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
### 2.2 国际语音五大产品线
表格1：
列包括：产品、服务特色、落地应用场景、对接方式。
产品为云呼叫中心；服务特色为网页端内置软电话，支持人工主动外呼、系统自动外呼，外呼接通后人工接听双向对话；落地应用场景为跨境客户双向客服沟通、海外营销推广、用户调研回访；对接方式为SIP / API / 开箱即用后台。
产品为语音群呼；服务特色为企业自主上传录音文件批量外呼，群呼完成后可自动补发短信、一键转接人工坐席；落地应用场景为单向消息通知、营销拉新、海外活动推广、账单提醒通知；对接方式为API / 开箱即用后台。
产品为DID 号码；服务特色为“号码自带专属线路”，分配本地固定外显接听号码，支持本地主叫、被叫全流程通话；落地应用场景为海外售后技术咨询、客户客诉处理、长期品牌营销外呼；对接方式为SIP / API / 开箱即用后台。
产品为AI 语音；服务特色为智能机器人替代人工外呼，自动和海外客户对话交互，识别客户意向并后台自动生成意向数据；落地应用场景为智能自动客服、精准电话营销、存量客户回访调研；对接方式为SIP / API / 开箱即用后台。
产品为语音验证码；服务特色为通过境外语音电话播报数字验证码，作为短信验证补充渠道；落地应用场景为海外账号注册、密码找回、高安全等级身份核验；对接方式为API。
### 2.3 一站式 CPaaS 管理平台核心功能
- 服务覆盖与规模
- 覆盖范围：覆盖200+国家和地区。 - 运营商资源：拥有100+家运营商直连，整合全球500+优质运营商资源。
- 核心技术亮点
- 自研智能路由与通道自动切换，保障高到达率 - 内建反欺诈保护机制 - 断网自动重连 - 防盗刷 + 风险预警机制 - 分布式加密存储 - SIP 标准中继能力 - 自动生成可视化统计报表
- 开发者支持
- 提供完善API与易用SDK，可在短时间内启动并运行我们的服务 - 支持HTTP Basic Authentication。 - 提供免费试用。 - 具备请求频率控制等安全功能。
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

Extract fact cards. Return ONLY valid JSON per the schema.
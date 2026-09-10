You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

Use these predicate types:
- has_attribute   — 具有静态属性、指标或描述
- has_event       — 发生带时间锚点的事件或状态变化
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
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like. The only exception is has_event: its object is a concise event name and the pipeline will materialize an event node after validating the evidence.
3. Choose the representation that matches the assertion, not the document title or domain:
   - has_event: a real action, state transition, achievement, release, approval, failure, or other occurrence with an explicit temporal anchor. The object is the short event name WITHOUT the date; the context must retain the exact date/period and event wording.
   - has_attribute: a static property, metric, literal value, description, contact detail, or other fact that should remain attached to the subject rather than becoming a node.
   - Other predicates: a supported semantic relation. Do not select part_of, depends_on, uses, or has_capability merely because entities occur in the same dated list or table row.
   - Record metadata alone (certificate number, patent number, application/issue/expiry date, model number, report field) is not an event. Keep it as has_attribute evidence unless the source explicitly states a real change or achievement.
4. confidence: high = explicitly stated, medium = clearly implied, low = inferred
5. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
6. Use has_contact only for a real public contact endpoint: a phone, email, website, or similar reachable entry paired with a contact label such as phone, hotline, email, website, or customer service. Keep the label and exact value together as the object; contact endpoints may become entities. A generic 'label: value' pattern is not contact. Dates, people, certificate/patent/report numbers, model numbers, addresses in records, and arbitrary table fields must never use has_contact.
   Only a real explicit public contact endpoint may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities. A dated achievement is still allowed as has_event; the metric belongs in that event's evidence.
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
7. Only extract facts with clear supporting text — don't invent
8. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "has_event|has_attribute|provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "event|attribute|capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: 白山云零信任Access2.0.pdf [part 1]

Known glossary terms (reference these as subjects):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 威胁情报 — [concept] 用于识别和防护恶意软件、勒索病毒等威胁的情报信息
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - .a — [concept] iOS静态库文件格式
  - 纵深防御 — [concept] 一种安全防护机制，在请求检测和响应检测阶段都有检测模块介入。
  - 访问策略 — [concept] 针对不同应用场景制定的访问控制规则
  - 访问规则 — [concept] 用于控制访问请求的完整规则
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - SaaS — [acronym] aliases=软件即服务 软件即服务模式
  - 普通 — [concept] 漏洞攻击防护的等级之一，较为宽松，基本无误防。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 安全接入 — [concept] 确保网络访问安全的技术概念
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - 智能选路 — [concept] 智能选择网络路径的技术
  - 智能调度模块 — [concept] aliases=智能调度 融合边缘平台中用于为终端分配服务节点的模块
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 安全加固 — [concept] 提升系统安全性的措施
  - 勒索病毒 — [concept] 一种恶意软件，感染后勒索用户
  - 影子资产 — [concept] 企业未管理的、可能带来安全隐患的数字资产
  - SASE成熟度 — [concept] 安全访问服务边缘成熟度认证等级
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 白山云零信任Access2.0 — [product] aliases=Access2.0 白山云推出的基于零信任理念的安全产品，版本为2.0
  - 关键信息基础设施 — [concept] 国家网络安全法中的概念，指对国家安全、经济等至关重要的信息基础设施
  - 网络空间主权 — [concept] 国家在网络空间的主权概念
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 总体国家安全观 — [concept] 中国国家安全领域的总体指导思想
  - 数据安全治理体系 — [concept] 用于保障数据安全的治理体系
  - 网络安全战略 — [concept] 国家制定的网络安全方面的战略
  - 网络安全风险 — [concept] 来自境内外的网络安全风险
  - 政务数据安全 — [concept] 政务领域的数据安全概念
  - 数据安全制度 — [concept] 数据安全相关的制度
  - 数据安全保护义务 — [concept] 数据安全法规定的保护义务
  - 网络运行安全 — [concept] 网络安全法中的概念，指网络运行方面的安全
  - 网络信息安全 — [concept] 网络安全法中的概念，指网络信息方面的安全
  - 监测预警 — [concept] 网络安全法中的概念，指对网络安全风险的监测和预警
  - 应急处置 — [concept] 网络安全法中的概念，指对网络安全事件的应急处置
  - 法律责任 — [concept] 法律概念，指违反法律应承担的责任
  - 总则 — [concept] 法律文件中的总则部分
  - 附则 — [concept] 法律文件中的附则部分
  - 数据安全保护 — [concept] 数据安全法中的概念，指对数据的保护
  - 网络安全保障体系 — [concept] 用于保障网络安全的体系
  - 网络安全保护能力 — [concept] 保护网络安全的能力
  - 网络安全政策 — [concept] 国家制定的网络安全政策
  - Gartner — [product] 全球知名的信息技术研究和咨询公司
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - 零信任网络 — [concept] 基于零信任理念构建的网络
  - ForresterResearch — [product] 研究和咨询公司，提出零信任概念
  - 零信任SASE成熟度能力评估 — [concept] 评估零信任SASE成熟度的认证
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - 边缘节点统一管控 — [concept] 对边缘节点进行统一管理的功能
  - 边缘链路智能选路 — [concept] 智能选择边缘链路的功能
  - 协议优化 — [concept] 优化网络协议以提升性能
  - 智能监控 — [concept] 利用智能技术进行监控
  - 智能灾备 — [concept] 利用智能技术进行灾难备份
  - 权威威胁情报 — [concept] 来自权威来源的威胁情报
  - 统一应用门户 — [concept] 统一的应用访问入口
  - 单点登录 — [concept] 一次登录访问多个应用的身份认证方式
  - 联合身份认证 — [concept] 多个系统联合进行身份认证
  - 身份认证体系 — [concept] 用于身份认证的系统
  - 智能调度引擎 — [concept] 智能调度资源的引擎
  - 访问控制引擎 — [concept] 控制访问的引擎
  - 访问策略引擎 — [concept] 管理访问策略的引擎
  - 白山云Access产品架构 — [concept] 白山云Access产品的架构
  - 白山云Access场景架构 — [concept] 白山云Access在不同场景下的架构
  - 白山云Access安全体系 — [concept] 白山云Access的安全体系
  - 内网隐身 — [concept] 隐藏内网IP和端口，使内网不可见的安全能力
  - 可信身份体系 — [concept] 通过一键免密登录构建的可信身份认证体系
  - 最小粒度动态授权 — [concept] 基于多维度属性动态构建细粒度访问控制策略的授权机制
  - 策略引擎 — [concept] 根据用户、设备、应用及上下文构建访问控制策略的引擎
  - 访问基线设定 — [concept] 设定普通应用和敏感应用访问所需满足的安全条件
  - 链路安全加固保护 — [concept] 基于边缘云融合安全能力对链路进行安全加固的保护措施
  - 白山边缘云 — [product] 提供融合安全能力的边缘云平台
  - 数据安全可控 — [concept] 基于AI实现数据可视、流转监测、风险感知、泄密追溯和加密使用的安全能力
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 抗DDoS — [concept] 分布式拒绝服务攻击防护能力
  - SIEM — [acronym] 安全信息和事件管理，用于日志分析和安全监控
  - UEBA — [acronym] 用户和实体行为分析，用于检测异常行为
  - 连接器 — [concept] 零信任架构中用于建立安全连接的组件
  - 动态授权 — [concept] 基于身份和上下文动态调整授权
  - 白山云零信任 — [product] 白山云提供的零信任安全产品/方案
  - Access2.0 — [product] 白山云零信任产品的版本名称
  - 最小授权 — [concept] 安全原则，只授予完成任务所需的最小权限
  - BaishanCanvas平台 — [product] aliases=BaishanCanvas 白山云的核心平台，提供网络、安全、算力能力
  - SASE成熟度能力 — [concept] 对SASE能力的成熟度评估。
  - IaaS — [acronym] 基础设施即服务，云服务的一种模式
  - PaaS — [acronym] 平台即服务，云服务的一种模式
  - 个人信息保护法 — [concept] 中国关于个人信息保护的法律
  - 数据安全法 — [concept] 中国关于数据安全的法律
  - 工信部 — [acronym] 中华人民共和国工业和信息化部的简称
  - 互联网 — [concept] 全球性的计算机网络系统
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 白山云零信任Access2.0
基于零信任理念的全新安全架构体系
2 0 2 3 年 1 月
## 目录
背景和挑战 
基于零信任的解决方案 
应用场景及实践案例 
关于白山
## 01 背景和挑战
数字化时代下的挑战国家政策/市场预测
## 数字化时代企业IT架构变化
网络边界逐渐消失，传统安全架构无法满足业务发展需求
## 数字化时代新IT架构带来的挑战
数据泄露非法攻击“内鬼”影子资产层层跳转资源维护换网掉线访问延时内部员工外部伙伴内外资源行为管控
传统方式已经无法满足新IT架构的变化。安全和用户体验如何平衡？牺牲安全提升用户体验，还是降低用户体验提升安全性？
## 中华人民共和国网络安全法
(2016年11月7日第十二届全国人民代表大会常务委员会第二十四次会议通过）
目 录
健康发展，制定本法。
第一章总 则
第二章 网络安全支持与促进营、维护和使用网络，以及网络安全的监督管理，适用本法。
第三章 网络运行安全第一节 一般规定
第二节 关键信息基础设施的运行安全第四章 网络信息安全
第五章 监测预警与应急处置第六章 法律责任
第七章 附 则
全人才，建立健全网络安全保障体系，提高网络安全保护能力。
第一章 总 则
第一条为了保障网络安全，维护网络空间主权和国家安全、社会公共利益，保护公民、法人和其他组织的合法权益，促进经济社会信息化
第四条 国家制定并不断完善网络安全战略，明确保障网络安全的基本要求和主要目标，提出重点领域的网络安全政策、工作任务和措施。
第五条国家采取措施，监测、防御、处置来源于中华人民共和国境内外的网络安全风险和— 899 —
## 中华人民共和国主席令
第五十三号
《中华人民共和国网络安全法》已由中华人民共和国第十二届全国人民代表大会常务委员会第二十四次会议于2016年11月7日通过，现予公布，自2017年6月1日起施行。
中华人民共和国主席习近平2016年11月7日
## 中华人民共和国网络安全法
(2016年11月7日第十二届全国人民代表大会常务委员会第二十四次会议通过）
目 录
健康发展，制定本法。
第一章总 则
第二章 网络安全支持与促进营、维护和使用网络，以及网络安全的监督管理，适用本法。
第三章 网络运行安全第一节 一般规定
第二节 关键信息基础设施的运行安全第四章 网络信息安全
第五章 监测预警与应急处置第六章 法律责任
第七章 附 则
全人才，建立健全网络安全保障体系，提高网络安全保护能力。
第一章 总 则
第一条为了保障网络安全，维护网络空间主权和国家安全、社会公共利益，保护公民、法人和其他组织的合法权益，促进经济社会信息化
第四条 国家制定并不断完善网络安全战略，明确保障网络安全的基本要求和主要目标，提出重点领域的网络安全政策、工作任务和措施。
第五条国家采取措施，监测、防御、处置来源于中华人民共和国境内外的网络安全风险和— 899 —
## 中华人民共和国数据安全法
(2021年6月10日第十三届全国人民代表大会常务委员会第二十九次会议通过）
目 录
第一章 总则
## 中华人民共和国主席令
第八十四号
《中华人民共和国数据安全法》已由中华人民共和国第十三届全国人民代表大会常务委员会第二十九次会议于2021年6月10日通过，现予公布，自2021年9月1日起施行。
中华人民共和国主席习近平
2021年6月10日
## 中华人民共和国数据安全法
(2021年6月10日第十三届全国人民代表大会常务委员会第二十九次会议通过）
目 录
第一章 总则
## 中华人民共和国个人信息保护法
第二章 数据安全与发展
第三章 数据安全制度
## 2016年11月7日
第六章 法律责任
第四章 数据安全保护义务
第七章 附 则
第五章 政务数据安全与开放
## 第一章 总 则
第一条 为了规范数据处理活动，保障数据安全，促进数据开发利用，保护个人、组织的合法权益，维护国家主权、安全和发展利益，制定本法。
第二条 在中华人民共和国境内开展数据处理活动及其安全监管，适用本法在中华人民共和国境外开展数据处理活动，损害中华人民共和国国家安全、公共利益或者公民、组织合法权益的，依法追究法律责任第三条 本法所称数据，是指任何以电子或者其他方式对信息的记录。数据处理，包括数据的收集、存储、使用加工、传输、提供、公开等。数据安全，是指通过采取必要措施，确保数据处于有效保护和合法利用的状态，以及具条保障持续安全状态的能力。第四条 维护数据安全，应当坚持总体国家安全观，建立健全数据安全治理体系，提高数据安全保障能力。
## 中华人民共和国主席令
第九十一号
《中华人民共和国个人信息保护法》已由中华人民共和国第十三届全国人民代表大会常务委员会第三十次会议于2021年8月20日通过，现予公布，自2021年11月1日起施行。
中华人民共和国主席习近平
2021年8月20日
## 中华人民共和国个人信息保护法
(2021年8月20日第十三届全国人民代表大会常务委员会第三十次会议通过)
目 录
第一章 总 则
第二章 个人信息处理规则第一节 一般规定
第二节 敏感个人信息的处理规则
第一章 总 则
第三节 国家机关处理个人信息的特别规定
第一条 为了保护个人信息权益，规范个人
信息处理活动，促进个人信息合理利用，根据宪法，制定本法。
第三章 个人信息跨境提供的规则
第二条 自然人的个人信息受法律保护，任
第四章个人在个人信息处理活动中的权利
第五章 个人信息处理者的义务
第六章 履行个人信息保护职责的部门第七章 法律责任
何组织、个人不得侵害自然人的个人信息权益。第三条 在中华人民共和国境内处理自然人个人信息的活动，适用本法。
第八章 附 则
在中华人民共和国境外处理中华人民共和国境内自然人个人信息的活动，有下列情形之一的，也适用本法：
(一）以向境内自然人提供产品或者服务为目的；
## 国家层面
2019年9月，工信部发布《关于促进网络安全产业发展的指导意见（征求意见稿》中将“零信任安全”列入需要“着力突破的安全关键技术”。
2021年8月，工信部发布的《关于开展2020年网络安全技术应用试点示范工作的通知》中将“零信任”列为具有前沿性、创新性、先导性的重大网络安全技术理念。等级保护2.0新标准中明确规定针对云计算安全扩展要求，从安全通信网络、安全区域边界、安全计算环境、安全建设管理等几个方面进行评估。
## 据Gartner预测
• 2022年，80%向生态圈合作伙伴开放的数字业务应用程序通过零信任访问；
2023年，60%的企业将淘汰大部分VPN，转而使用零信任网络；
• 2023年，40%的企业将把零信任网络用于报告中描述和的其他使用场景；
## 据IDC预测
随着应用从集中式数据中心向边缘的IaaS/PaaS/SaaS迁移，
到2022年，企业采购遵循零信任规则的软件定义安全访问解决方案的预算将成倍增长，替代传统VPN。
## 零信任的发展历程
零信任理念默认一切不可信任，网络边界不再是安全边界
十多年前，Forrester Research提出了零信任的概念。其主要分析师之一约翰·金德瓦格（JohnKindervag）设计了原始的“零信任”框架。“零信任”提出应消除可信内部网络区域和不可信外部网络区域的概念。本质上，任何数据流量都不能被信任。当数据流过您的网络时，至关重要的是，所有相关方都必须在每一点进行限制，重新认证和验证。
## 国内首批零信任专业认证
零信任SASE成熟度能力评估：先进级
零信任标准推进和测评实验室 副理事长单位
## 02 基于零信任理念的解决方案
白山云Access产品及解决方案
## 白山云零信任关键组件
• 边缘节点统一管控
• 边缘链路智能选路
• 协议优化
• 智能监控、智能灾备
## 权威威胁情报
• 恶意远控地址
• 挖矿地址
• 钓鱼仿冒地址
• 可疑恶意站点
## 统一应用门户
• 统一访问入口域名
• 统一应用访问Portal
• 门户界面定义
• 门户访问规则
• 账户身份/用户组管理
• 身份验证、授权
• 访问域名控制
• 单点登录、联合身份认证
8
## 身份认证体系
智能调度引擎
访问控制引擎
访问策略引擎
• 用户访问策略校验
• 访问链路管控
• 访问资源管控
• 审计管控
## 服务连接器
• 多数据中心连接（云上云下）
• 各类应用服务注册管理
• 应用代理
• 应用访问统一入口
• 访问策略定制
• 持续评估
• 动态调整授权
• 评估结果动态调整控制策略
## 白山云Access产品架构
• 基于代理服务，隐藏内部服务；
• 禁止外部向企业内部的入向访问连接，确保内部服务安全。
## 白山云Access场景架构
为企业提供简单、快速、安全的内网和互联网访问服务，确保分布在全球各地的用户都能随时随地、快速安全地访问企业本地和云上资源。
## 白山云Access安全体系
基于零信任理念，构建端到端的五维安全纵深防御体系，保障网络安全性、访问安全性。
## 安全联动
SASE：Baishan Canvas统一平台能力/第三方能力：SIEM、SOAR、UEBA多平台协作（按需集成）
## 安全加固
Baishan Canvas统一平台WAF、抗DDoS（按需开通）
## 最小授权
应用粒度授权，仅针对校验有权限的用户建立连接
## 身份认证
单点登录、联合身份认证、自动化服务认证
## 内网隐身
连接器单向连接，隐藏内网IP和端口
## 应用服务安全隐身
隐藏企业内的应用及服务，外界找不到攻击对象
## 构建可信身份体系
一键免密登录，安全访问所有应用服务
## 最小粒度动态授权
策略引擎根据用户、设备、应用、以及上下文，构建端到端多维度属性的动态细粒度访问控制策略，实现最小粒度授权，保障内网应用安全。
## 访问基线设定
普通应用访问：
是否安装杀毒软件
 网络环境是否安全 ✓
连接IP是否为IP库异常IP
## 敏感应用访问：
 是否安装杀毒软件 ✓
 是否打开系统防火墙 ✓
 是否安全最新的系统补丁 ✓
 网络环境是否安全✓
 连接IP是否为IP库异常IP ✓
 用户行为是否异常 ✓
## 基于威胁情报实现安全接入互联网
确保任何一台终端、任何一个办公职场安全地接入到互联网，有效防护恶意软件、勒索病毒、APT攻击、钓鱼链接、非法站点等多种新型高级威胁，实现检测、拦截、定位、取证一体化。
## 链路安全加固保护
基于白山边缘云的“一网”融合安全能力（SASE）
## 数据安全可控
基于AI构筑 “数据能看清、流转可监测、风险能感知、泄密可追溯、加密可使用”的核心能力
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
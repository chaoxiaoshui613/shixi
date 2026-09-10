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

Document: 安全加速SDK产品介绍v20210326.pptx [part 2]

Known glossary terms (reference these as subjects):
  - DDoS/CC — [concept] 分布式拒绝服务攻击和CC攻击。
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - Android — [concept] 安卓操作系统平台
  - .a — [concept] iOS静态库文件格式
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - 访客区域 — [concept] 访客所在区域，作为匹配字段
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - BGP — [acronym] 边界网关协议，用于路由通告
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 大数据 — [concept] 用于安全分析的技术
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 分组 — [concept] 网站分组
  - 缓存 — [concept] 缓存数据
  - 统计报表 — [concept] 用于查看各项监控指标和数据的报表功能
  - 操作记录 — [concept] 查看和查询Web安全加速操作日志的功能
  - CC攻击防护 — [concept] aliases=CC防护 针对CC攻击的防护功能，支持人机验证和防护力度级别。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 边缘安全 — [concept] 边缘计算环境下的安全防护概念
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - QPS — [concept] 每秒查询数，产品性能指标
  - 节点池 — [concept] 由多个防护节点组成的资源池
  - 调度系统 — [concept] 负责节点调度分配的系统
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - 端边云一体化架构 — [concept] 结合终端、边缘和云端的整体架构
  - 设备风险识别 — [concept] 识别设备风险状态的功能
  - 链路加密 — [concept] 对通信链路进行加密的技术
  - 可信通信 — [concept] 确保通信过程可信的技术
  - 一机一密 — [concept] 每台设备使用独立密钥的加密机制
  - 一链一密 — [concept] 每个TCP连接使用独立密钥的加密机制
  - 加密隧道 — [concept] 安全加速SDK与防护节点之间建立的加密通信通道
  - 全网安全加速 — [concept] 提供全网范围内的安全加速功能
  - 多云BGP分布式节点 — [concept] 基于多云和BGP协议的分布式节点
  - 智能选路 — [concept] 智能选择网络路径的技术
  - 弱网加速 — [concept] 在弱网络环境下提升传输速度的技术
  - UDP多路传输 — [concept] 使用UDP协议进行多路传输的技术。
  - 拥塞调度 — [concept] 根据网络拥塞状况进行调度
  - 智能调度模块 — [concept] aliases=智能调度 融合边缘平台中用于为终端分配服务节点的模块
  - 设备粒度调度 — [concept] 以设备为单位的调度方式
  - DDoS流量清洗 — [concept] 对DDoS攻击流量进行清洗的技术
  - 全链路纵深对抗 — [concept] 从客户端到服务端的整体安全防御策略
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - AI安全大脑 — [product] 基于人工智能的安全分析决策系统
  - 安全运营中心 — [concept] 集中监控和管理安全事件的中心
  - 边缘安全加速节点 — [concept] 部署在网络边缘的安全加速节点
  - 高防流量清洗 — [concept] 对高流量攻击进行清洗过滤的技术
  - 全网加速 — [concept] 覆盖全球的网络加速服务
  - 专用安全客户端 — [product] 专门用于安全防护的客户端软件
  - 替身+隐身 — [concept] 一种双路安全防护模式
  - 双路安全 — [concept] 同时采用替身和隐身两种方式的安全防护
  - 离线挖掘 — [concept] 对离线数据进行分析挖掘的技术
  - 决策优化 — [concept] 优化决策过程的技术
  - 专家研判 — [concept] 由专家进行分析判断的过程
  - 策略下发 — [concept] 将安全策略下发到各节点的过程
  - 双栈防护 — [concept] 同时防护应用层和网络层的安全防护模式
  - 一体架构 — [concept] 将终端和边缘整合在一起的架构
  - 一站护航 — [concept] 提供安全与业务的一站式护航服务
  - 实时决策 — [concept] 基于实时数据做出决策的能力
  - 二次验证 — [concept] 对身份进行二次验证的机制
  - 链路防护 — [concept] 对网络链路进行安全防护
  - 链接加签加密 — [concept] 对链接进行签名和加密处理
  - 端防护 — [concept] 对终端进行安全防护
  - 设备指纹 — [concept] 用于识别设备的唯一标识信息。
  - 终端风险类型 — [concept] 终端设备存在的风险分类。
  - CPU架构 — [concept] 中央处理器的指令集架构。
  - 多版本SDK — [product] 支持多种终端平台的SDK版本。
  - IOS — [concept] 苹果公司的移动操作系统。
  - Andorid — [concept] aliases=Android 安卓操作系统，原文拼写如此。
  - Windows — [concept] 微软公司开发的操作系统
  - 终端设备 — [concept] 用户使用的设备，如手机、电脑等。
  - 环境检测 — [concept] 检测终端运行环境的安全状态。
  - 业务流量 — [concept] 业务系统产生的网络流量。
  - 节点资源池 — [concept] 由多个节点组成的资源集合。
  - 加速节点池 — [concept] 用于加速的节点集合。
  - 高防节点池 — [concept] 提供高防御能力的节点集合。
  - 正常流量 — [concept] 合法的、非攻击性的网络流量。
  - 业务服务器 — [concept] 承载业务应用的服务器。
  - DDoS无限防 — [concept] 产品优势，宣称可无限防御DDoS攻击。
  - 风险隔离 — [concept] 对风险用户进行隔离的安全机制。
  - 灵活调度 — [concept] 灵活地调度资源。
  - 高防兜底 — [concept] 提供高防御能力作为最后保障。
  - 多云BGP节点 — [concept] 跨多个云服务商的BGP网络节点
  - AntiDDoS-SDK — [product] aliases=安全加速SDK 安全加速SDK中嵌入到APP的SDK组件，用于终端环境检测和应用安全管控。
  - 融合边缘平台 — [concept] 防护体系四大模块之一，提供边缘计算和防护能力。
  - 数据加密传输 — [concept] SDK提供的数据加密传输功能模块。
  - 终端风险检测 — [concept] 对终端设备进行风险检测的能力。
  - 可信访问 — [concept] 基于身份访问的安全机制，确保访问可信。
  - 撞库 — [concept] 一种业务安全威胁，指使用已泄露的账号密码尝试登录。
  - 暴力破解 — [concept] 通过尝试大量口令组合来破解用户凭证的攻击方式
  - 自研加密算法 — [concept] 自主研发的加密算法，用于对业务数据进行加密处理
  - 设备信誉值 — [concept] aliases=终端信誉值 用于评估终端设备可信度的数值
  - DNS缓存 — [concept] DNS解析结果的缓存机制
  - 大数据分析 — [concept] 对访问及防护日志进行的大规模数据分析
  - 攻击溯源 — [concept] 追溯攻击来源和攻击事件的过程
  - 设备信誉等级 — [concept] 对终端设备可信度的分级评估
  - 设备信誉 — [concept] 设备信誉等级，如普通、优质、风险
  - 调度策略 — [concept] 决定流量调度方式的策略
  - 防护策略 — [concept] 用于配置防护行为的策略
  - 防护节点 — [concept] 提供防护功能的网络节点
  - 攻击目标 — [concept] 黑客试图攻击的对象
  - 攻击URL — [concept] 被攻击的URL地址
  - 精准运营 — [concept] 基于精确数据进行的运营活动
  - 高防 — [jargon] 高防IP或高防服务
  - 原生APP — [concept] 原生应用程序
  - 安全加固 — [concept] 提升系统安全性的措施
  - 安全防御 — [concept] 防御网络攻击的能力
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 数据可视化 — [concept] 提供以用户和应用为中心的可视化报表和日志记录的功能
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 多云 — [concept] 使用多个云服务提供商的环境
  - 访问加速 — [concept] 加速访问速度的功能
  - 互联网 — [concept] 全球性的计算机网络系统
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 游戏 — [concept] 电子游戏或网络游戏
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## **防御思路演进**
• - 实现了源服务器隐藏，云防护节点可以隐藏么？
• - 如何打破资源对抗的防御瓶颈？
• - 有没有一种方法可以取代DNS？
• - 如何进一步提升防御精准度？
**基于SDK的防护方案**
CONTENT.
目录
*P01.*
产品背景
*P02.*
功能&架构
*P03.*
应用场景
*P04.*
产品优势
*P05.*
客户案例
• - **产品功能**
**产品定位**
基于端边云一体化架构，解决PC客户端、移动端、IoT新场景下的DDoS/CC攻击和业务安全问题。
**产品功能**
**设备风险识别**
精准识别调试/注入/Hook/DUMP、设备篡改、系统Root、网络环境、App篡改、模拟器运行、多开运行、群控运行，提供精准访问控制能力
**链路加密和可信通信**
高强度动态加密算法实现一机一密，一链一密，加密隧道保证数据传输安全，黑客无法抓包获取业务相关数据，无法做任何伪造和重放攻击请求
**全网安全加速**
全球 1000+多云BGP分布式节点，实现就近网络节点接入，结合智能选路、弱网加速、UDP多路传输、全球加速、拥塞调度等技术，确保服务超低延时和高可靠性
**智能调度**
融合风控、网络状态等多维度数据，智能分组调度、拥塞调度，取代DNS解析，无解析延迟，支持基于SDK的设备粒度调度，按需定制调度策略
典型客户
集结号游戏
上海互联网医院
• - **技术架构**
以全新算法、终端风险检测、大数据分析技术、海量分布式节点为基础，为游戏、金融、电商等行业APP应用推出的端安全解决方案。
**原生APP**
**IOS 安卓 Win**
**SDK**
**环境检查**
**数据加密**
**应用检查**
**数据混淆**
**业务安全**
**安全加固**
**链路加密**
**可信访问**
**1机1密**
**1链1密**
DDoS流量清洗
流量压制
黑洞牵引
……
**融合边缘平台**
**智能调度**
**节点资源池**
**加速节点池**
**高防节点池**
**业务系统**
**业务服务器**
**实时分析**
**云平台**
**配置管理**
**运营分析**
**智能分析**
**链路质量**
**实时监控**
**攻击定位**
**拆分调度**
**......**
• - **全链路纵深对抗防御思路**
**威胁攻击**
**服务端**
0DAY/NDAY
DDoS
CC
Bot
**链路**
劫持 伪造 重放
**业务风险**
**业务**
卡慢掉线 渠道刷量网络套利 仿冒钓鱼外挂辅助 恶意注册 暴力破解 撞库
接口被刷 灌水
恶意评论 刷票
**客户端**
调试/注入/Hook/DUMP
设备篡改
系统Root
网络环境异常 App篡改
模拟器/多开/群控
**数据**
数据泄露
伪造篡改
数据爬取 内容篡改
**全链路纵深对抗**
**接入架构**
**纵深对抗**
**业务收益**
**云**
AI安全大脑 安全运营中心
**边缘安全加速节点**
高防流量清洗
应用安全网关
全网加速 智能调度
**客户端**
专用安全客户端&SDK 客户端/浏览器
**云**
**替身+隐身**双路安全
离线挖掘 决策优化
专家研判 策略下发
**应用+网络**双栈防护
**终端+边缘**一体架构
**边缘防护**
**安全+业务**一站护航
实时决策 二次验证 应用身份
**链路防护**
链接加签加密
**端防护**
风险识别埋点 引流接入
• - **功能页面展示**
**资源列表**
**操作记录**
**套餐列表**
**统计报表**
CONTENT.
目录
*P01.*
产品背景
*P02.*
功能&架构
*P03.*
应用场景
*P04.*
产品优势
*P05.*
客户案例
• - **应用场景**
**DDoS防护**
智能识别终端设备信誉等级，自动分组调度，有效识别风险设备并隔离，实战成功抵御超大型DDoS攻击；
创新的端边云一体架构将传统单一的硬件+硬性资源对抗 转移到了 多维度软件+弹性资源对抗。
**隐藏攻击目标**
• - SDK内置默认代理IP，通过调度系统分配节点，同时隐藏节点和源站；
**智能风控调度**
• - 从分布式节点中就近调度，保证防护速度及链路质量最高，有效提升APP访问速度，提升访客体验
• - AI安全大脑实时分析设备信誉，链路质量，根据节点负载、可用性等进行攻击调度、拥塞调度，节点切换秒级生效；
• - 区别对待真正访客和黑客，将不同流量引至不同节点组或虚拟节点，设备指纹唯一，可实现攻击设备回溯，攻击溯源。
**高防资源兜底**
• - 硬性带宽资源储备，即使节点被攻击也可无限兜底对抗；
**IOS**
**Android**
**设备指纹、终端环境信息上报**
**边缘节点组**
**防护节点组1**
**防护节点组2**
**防护节点组3**
**Windows**
**...**
**实时分析**
调度隔离
**智能调度**
**AI安全大脑**
**设备信誉值**
**链路质量**
**节点健康值**
**攻击调度**
• - **应用场景**
**免疫CC攻击**
SDK与防护节点建立加密隧道，接管客户端与服务端的网络连接，使用自研加密算法对数据进行加密，对每一个 TCP 连接都会进行身份认证，丢弃未通过验证的非法连接，100%防御CC攻击。
**加密隧道**
SDK与防护节点建立加密隧道，一机一密、一链一密，先校验后连接，保证数据连接的合法性，杜绝非法流量，数据加密防止数据被监听、被嗅探。
**高精度防护**
黑客攻击一次，攻击IP将被精确识别，攻击设备和IP将不再可用，打破防护资源不对称问题，具备0漏防、0误伤的精准防护能力**。**
**APP**
**IOS Android Windows**
**加密隧道**
**SDK**
**边缘节点组**
**防护节点组1**
**防护节点组2**
**防护节点组3**
**...**
**校验通过**
**日志分析**
**配置管理**
**业务服务器**
• - **应用场景**
**全网安全加速**
**依托白山全球边缘云网络，实现就近网络节点接入，结合智能选路、UDP多路传输、拥塞调度、全球加速等技术，实现APP全球访问加速**
**数据安全**
数据加密传输，攻击者无法抓包获取业务相关数据，无法进行伪造和重放攻击请求。
**访问加速**
全球1000+多云BGP节点，就近调度；
**智能调度取代DNS解析，无解析延时。**
**APP**
**业务流量**
**IOS Andorid Windows**
**SDK**
**全球1000+多云BGP节点**
**UDP多路传输**
**弱网加速**
**智能选路**
**全球加速**
**拥塞调度**
**...**
**专线**
**业务服务器**
• - **应用场景**
**终端环境检测**
**多终端自动适应，深度优化多种协议，全面检测终端环境中的风险行为，自定义规则处理，实现精准访问控制**
**风险类型全面**
**精准识别调试/注入/Hook/DUMP、设备篡改、系统Root、网络环境、App篡改、模拟器运行、多开运行、群控运行等终端环境风险。**
**精准访问控制**
支持IP、访客区域、设备指纹、终端系统、终端风险类型、单设备请求频率、CPU架构、设备名、应用名称、应用签名、请求端口等进行精准访问控制，根据业务情况定制专有防护策略。
**多版本SDK**
**IOS、Andorid、Windows多终端适应。**
**终端设备**
**SDK**
**环境检测**
**业务流量**
**节点资源池**
**加速节点池**
**智能调度**
**高防节点池**
**正常流量**
**阻断**
**精准访问控制**
**业务服务器**
CONTENT.
目录
*P01.*
产品背景
*P02.*
功能&架构
*P03.*
应用场景
*P04.*
产品优势
*P05.*
客户案例
• - **产品优势**
**DDoS无限防**
**免疫CC攻击**
**延迟低**
**性价比高**
传统DDoS防御依赖带宽资源对抗，节点数量有限，容易被逐一打死，节点切换延迟，大流量攻击时业务易卡顿、掉线。
安全加速SDK隐藏节点资源、动态调度、隔离风险、高防资源兜底，理论上可无限防御DDoS攻击，保障海量攻击下业务的平稳流畅。
• - **风险隔离**
• - **灵活调度**
• - **高防兜底**
传统CC防护无法快速识别CC攻击，针对低频攻击防护不佳，依赖策略防御，存在大量漏杀和误拦。
依托SDK链路加密，动态校验用户请求，拒绝非法访问，快速识别，即可响应，100%防御针对APP业务的CC攻击。
• - 快速识别、即刻响应
• - 数据加密，隐藏攻击URL
• - 0漏防、0误伤
传统防护方案需要DNS解析，DNS缓存引起节点切换延迟，更有DNS劫持、DNS攻击的风险。
SDK基于全球分布式节点，结合智能选路、就近网络节点接入、UDP多路传输、全球加速等技术，取代DNS解析确保服务的低延迟和高可靠。
• - **取代DNS解析**
• - **1000+多云BGP节点**
• - **秒级生效**
传统防护方案基于攻击流量收费，DDoS攻击趋于大流量常态化，防护成本高昂。
安全加速SDK不基于流量收费，套餐内兜底防御，极具性价比，用户无差别对待，均享受全力防御保障。
• - **低防御成本**
• - **高防御能力**
CONTENT.
目录
*P01.*
产品背景
*P02.*
功能&架构
*P03.*
应用场景
*P04.*
产品优势
*P05.*
客户案例
• - **客户案例一**
## **西南某大型棋牌游戏**
西南某大型棋牌游戏，接入前超大DDoS攻击，使用传统高防，防御成本高昂，防御效果差，CC几乎无解。玩家大量流失，损失惨重。
端逆向破解
APP加固
接入安全加速SDK后，成功抵御黑客长达一个月的各种DDoS和CC攻击，峰值分别达1.8T和200万QPS以上，防御非常稳定。游戏接入至今完美防御各类攻击，稳定运营，当前日活稳定在2w左右。
• - **客户案例二**
## **深圳某区块链企业**
深圳某区块链企业，有多年区块链运营行业经验，数十款应用。接入前，经常有超大DDoS和CC攻击，使用多家传统高防IP，不仅防御成本高昂，防御效果差，用户大量流失。
接入安全加速SDK后，业务恢复正常，完全防御外部攻击。客户已经将旗下数十款应用已陆续接入安全加速SDK，接入后业务再未受到攻击影响，用户数量稳定回升，攻击运营恢复正常，日活稳定在6000左右。
• - **客户案例三**
## **某卫健委客户**
某卫健委客户，负责主管市内公共医疗卫生等监管工作，需要移动端APP的安全防护解决方案，保证移动端业务的安全稳定，构建卫健委整体网络安全防御体系。
基于安全加速SDK，构建可信安全网络，杜绝未经认证的一切流量，有效解决针对APP的各类安全威胁，阻断非法入侵；提供精准访问控制能力，日均命中规则6000+次，日均访问量500w+，安全数据可视化展示，助力精准运营。
• - **THANK YOU**
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
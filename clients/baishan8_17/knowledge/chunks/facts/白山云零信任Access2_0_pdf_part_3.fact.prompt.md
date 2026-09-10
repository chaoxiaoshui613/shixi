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

Document: 白山云零信任Access2.0.pdf [part 3]

Known glossary terms (reference these as subjects):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 技术支持 — [concept] 提供技术帮助的团队
  - 普通 — [concept] 漏洞攻击防护的等级之一，较为宽松，基本无误防。
  - 防DDoS — [concept] 防止分布式拒绝服务攻击的功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 链路加密 — [concept] 对通信链路进行加密的技术
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 全网加速 — [concept] 覆盖全球的网络加速服务
  - 设备指纹 — [concept] 用于识别设备的唯一标识信息。
  - 终端设备 — [concept] 用户使用的设备，如手机、电脑等。
  - 高防 — [jargon] 高防IP或高防服务
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 零信任产品 — [product] 基于零信任安全理念的产品
  - 风险评估 — [concept] 评估系统安全风险的过程，渗透测试是其重要环节
  - 网络设备 — [concept] 用于网络通信的硬件设备
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 零信任网络 — [concept] 基于零信任理念构建的网络
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - 策略引擎 — [concept] 根据用户、设备、应用及上下文构建访问控制策略的引擎
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 统一门户 — [concept] 作为访问入口的统一界面，集成身份认证
  - SIEM — [acronym] 安全信息和事件管理，用于日志分析和安全监控
  - 免客户端模式 — [concept] 无需安装客户端即可接入零信任网络的模式
  - 客户端模式 — [concept] 通过安装轻量级客户端接入零信任网络的模式
  - MFA — [acronym] 多因素认证，用于增强身份验证安全性
  - SSO — [acronym] 单点登录，允许用户一次认证访问多个应用
  - UEBA — [acronym] 用户和实体行为分析，用于检测异常行为
  - 隧道分离 — [concept] 按需将流量分流，仅将必要流量发送至企业网络
  - 连接器 — [concept] 零信任架构中用于建立安全连接的组件
  - 全球边缘网络 — [concept] 白山云在全球部署的边缘网络，提供高性能连接
  - 智能路由 — [concept] 根据网络状况自动选择最优路径的技术
  - 多协议层加速 — [concept] 在多个协议层进行加速的技术
  - 安全兜底 — [concept] 提供全网安全能力作为兜底保障
  - 高防DDoS — [concept] 针对分布式拒绝服务攻击的高防护能力
  - 连接器出向机制 — [concept] 连接器仅发起出向连接，关闭入向端口的安全机制
  - 安全基座 — [concept] 提供基础安全能力的平台或架构
  - 出向机制 — [concept] 仅允许出站连接，关闭入向端口的机制
  - 端口隐藏 — [concept] 隐藏网络端口以降低暴露风险的技术
  - 全隧道模式 — [concept] 所有流量都通过隧道传输的模式
  - 按需最小化授权 — [concept] 根据需求授予最小权限的授权模式
  - 动态授权 — [concept] 基于身份和上下文动态调整授权
  - 静态一次性授权 — [concept] 固定且一次性的授权方式
  - 免网络改造 — [concept] 无需修改现有网络架构即可部署
  - 秒级扩容 — [concept] 在秒级时间内完成资源扩容
  - 免浏览器设置 — [concept] 无需修改浏览器设置即可访问应用
  - 免证书或插件安装 — [concept] 无需安装证书或浏览器插件
  - 白山云零信任 — [product] 白山云提供的零信任安全产品/方案
  - 零信任网关 — [concept] 零信任架构中的网关组件
  - 零信任连接器 — [concept] 零信任架构中用于建立安全连接的组件
  - 云上云下协同办公 — [concept] 一种办公场景，涉及云上和云下资源的协同访问
  - IM工具远程访问 — [concept] 通过即时通讯工具远程访问企业内部应用
  - 内网服务代理 — [concept] 代理内网服务访问的组件
  - 最小授权 — [concept] 安全原则，只授予完成任务所需的最小权限
  - 统一用户管理 — [concept] 集中管理用户身份和权限的功能
  - 访问审计 — [concept] 记录和审查访问行为的功能
  - 访问加速 — [concept] 加速访问速度的功能
  - 域名管理 — [concept] 管理域名的功能
  - 原生模式 — [concept] 通过客户端访问应用的模式
  - 统一身份认证 — [concept] 统一管理用户身份认证的机制
  - 管理引擎 — [concept] 管理平台配置和运行的引擎
  - 链路加密传输 — [concept] 对传输链路进行加密的技术
  - 互联网业务统一访问入口管控 — [concept] 统一管理互联网业务访问入口的安全措施
  - 端到端物联网安全 — [concept] 针对物联网设备的端到端安全方案
  - 零信任SIM卡 — [product] 用于物联网设备安全接入的SIM卡
  - 持续风险评估引擎 — [concept] 持续评估安全风险的引擎
  - 资源访问加速 — [concept] 加速资源访问的功能
  - 访问安全保障 — [concept] 保障访问过程安全的能力
  - 访问服务审计 — [concept] 对访问行为进行审计记录
  - 暴露面收敛 — [concept] aliases=收敛暴露面 减少互联网和内网资产暴露面的安全措施
  - 互联网 — [concept] 全球性的计算机网络系统
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web模式 — [contact] 通过浏览器访问应用的模式
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 白山云零信任PK传统VPN
表格：对比项 细分项 VPN Access 安全 权限维度 网络维度，全部开放 应用维度，按需最小化授权 资源保护 需要暴露VPN资源 资源隐藏 授权模式 静态一次性授权 基于身份和上下文，动态授权（MFA、SSO、位置、时间、设备、上下文等） 可视化 简单可见性 用户、访问、退出等，结合SIEM、UEBA集成，更多维度可见 性能 多数据中心连接 绕路，云上不支持硬件部署 直连，不绕路 隧道分离 全隧道模式，访问互联网受限 按需进行隧道分拆，只有需要的流量才进入企业 访问方式 客户端和服务直连，由网络运营商路由，涉及跨网 边缘就近访问，更智能、更轻量化、访问加速 可靠性 负载受限，冗余性差 可用性高，性能更优，按需适配服务资源 部署维护 配置部署 架构层面需要一定修改，硬件部署，需要专业人员操作，一定上手成本 不改变原有基础架构，易配置、快速部署，纯软件，只需要部署连接器上手成本低 扩展性 变更工作量大，扩展不便。需采购硬件设备、配置、重新设定网络、更新客户端、负载均衡、冗余等。 快速扩展，增加连接器资源即可 管理 不同安全服务不同专用管理界面 不同安全服务，统一管理界面 安全维护 排错、监控漏洞、应用补丁、安装升级，上手成本高 内部应用漏洞免疫，按需更新服务，降低上手成本 用户体验 易用性 简单易用，但需要手动维护访问资源、客户端等 简单易用，免维护，内外网一致体验。客户端集成身份认证，认证后无缝访问应用，结合统一门户作为访问入口 延时 互联网接入，访问延时大访问互联网/多数据中心资源，绕路体验不佳 专网接入，低延时访问隧道分离，业务直连，访问体验好 成本 财务支出 硬件购买，提前购买 无前期成本，即买即用上手门槛低，节省配置维护时间，便于ROI回报 人员成本 专人管理维护，一定上手成本，涉及不同团队配合；需要投入配置和维护时间
表格：白山云零信任 其他常见零信任 网络能力 借助全球边缘网络，为任何位置员工和资源提供高性能的网络连接 通常无网络优化能力，难以保障偏远地区访问体验 • 1000+全球边缘节点 • 无边缘节点建设 智能路由和和多协议层加速 • 缺少网络层加速能力积累 免网络改造，免升级维护，分钟级开启零信任服务，秒级扩容 网关部署复杂，维护升级成本高，动辄数月 运维成本 • 提供白山云节点，免先期硬件投入和网关部署成本；同时支持客户提供 ·通常需要自行部署零信任节点，先期部署实施成本高； 节点，白山云统一部署代维； • 客户承担节点维护和升级成本 • 免节点维护和升级，白山云全网自动升级 • 扩容成本高，通常需要升级甚至替换节点网关设备 • 节点带宽秒级扩容 安全兜底 10年云防积累，日均阻断上亿次的Web漏洞威胁，全网安全能力兜底 安全积累不足，同时需要考虑零信任产品自身安全风险 • 连接器出向机制，可关闭所有入向端口，实现内网彻底隐身 • 各厂商端口隐藏机制实现水平不一，可能存在端口暴露风险 • 节点内置高防DDoS能力，按需开启WAF服务，强化零信任安全 •历史安全能力积累未与现有零信任体系融合，能力割裂独立 • 控制面和节点均架设在白山云安全基座，全网安全能力协同对抗，自动 • 需要考虑额外购置安全产品如防火墙设备，保障零信任网关和控制面的安全风 升级，无需担心零信任产品自身安全风险 险；同时产品漏洞风险需要运维手动升级修复 办公体验 免客户端和客户端模式按需组合 • 支持免客户端访问，免浏览器设置，免证书或插件安装，支持在所有能 大多仅支持客户端模式访问，免客户端模式需安装浏览器插件或证书 打开浏览器的终端中便捷访问内部Web应用 报价透明简单，按用户数+带宽收费，高性价比 报价复杂昂贵，硬件设备+多套系统授权 服务支持 7*24白山运营和研发团队技术支持，10年一线安服实战经验积累，全天 候业务护航 根据付费能力，提供相应等级服务，通常安全服务外包
表格1：
列包括：对比项、细分项、VPN、Access。
对比项为安全；细分项为权限维度；VPN为网络维度，全部开放；Access为应用维度，按需最小化授权。
对比项为资源保护；细分项为需要暴露VPN资源；VPN为资源隐藏。
对比项为授权模式；细分项为静态一次性授权；VPN为基于身份和上下文，动态授权（MFA、SSO、位置、时间、设备、上下文等）。
对比项为可视化；细分项为简单可见性；VPN为用户、访问、退出等，结合SIEM、UEBA集成，更多维度可见。
对比项为性能；细分项为多数据中心连接；VPN为绕路，云上不支持硬件部署；Access为直连，不绕路。
对比项为隧道分离；细分项为全隧道模式，访问互联网受限；VPN为按需进行隧道分拆，只有需要的流量才进入企业。
对比项为访问方式；细分项为客户端和服务直连，由网络运营商路由，涉及跨网；VPN为边缘就近访问，更智能、更轻量化、访问加速。
对比项为可靠性；细分项为负载受限，冗余性差；VPN为可用性高，性能更优，按需适配服务资源。
对比项为部署维护；细分项为配置部署；VPN为架构层面需要一定修改，硬件部署，需要专业人员操作，一定上手成本；Access为不改变原有基础架构，易配置、快速部署，纯软件，只需要部署连接器上手成本低。
对比项为扩展性；细分项为变更工作量大，扩展不便。需采购硬件设备、配置、重新设定网络、更新客户端、负载均衡、冗余等。；VPN为快速扩展，增加连接器资源即可。
对比项为管理；细分项为不同安全服务不同专用管理界面；VPN为不同安全服务，统一管理界面。
对比项为安全维护；细分项为排错、监控漏洞、应用补丁、安装升级，上手成本高；VPN为内部应用漏洞免疫，按需更新服务，降低上手成本。
对比项为用户体验；细分项为易用性；VPN为简单易用，但需要手动维护访问资源、客户端等；Access为简单易用，免维护，内外网一致体验。客户端集成身份认证，认证后无缝访问应用，结合统一门户作为访问入口。
对比项为延时；细分项为互联网接入，访问延时大访问互联网/多数据中心资源，绕路体验不佳；VPN为专网接入，低延时访问隧道分离，业务直连，访问体验好。
对比项为成本；细分项为财务支出；VPN为硬件购买，提前购买；Access为无前期成本，即买即用上手门槛低，节省配置维护时间，便于ROI回报。
对比项为人员成本；细分项为专人管理维护，一定上手成本，涉及不同团队配合；需要投入配置和维护时间。
表格2：
列包括：、白山云零信任、其他常见零信任。
第1列为网络能力；白山云零信任为借助全球边缘网络，为任何位置员工和资源提供高性能的网络连接；其他常见零信任为通常无网络优化能力，难以保障偏远地区访问体验。
第1列为• 1000+全球边缘节点；白山云零信任为• 无边缘节点建设。
第1列为智能路由和和多协议层加速；白山云零信任为• 缺少网络层加速能力积累。
第1列为免网络改造，免升级维护，分钟级开启零信任服务，秒级扩容；白山云零信任为网关部署复杂，维护升级成本高，动辄数月。
第1列为运维成本；白山云零信任为• 提供白山云节点，免先期硬件投入和网关部署成本；同时支持客户提供；其他常见零信任为·通常需要自行部署零信任节点，先期部署实施成本高；。
第1列为节点，白山云统一部署代维；；白山云零信任为• 客户承担节点维护和升级成本。
第1列为• 免节点维护和升级，白山云全网自动升级；白山云零信任为• 扩容成本高，通常需要升级甚至替换节点网关设备。
第1列为• 节点带宽秒级扩容。
第1列为安全兜底；白山云零信任为10年云防积累，日均阻断上亿次的Web漏洞威胁，全网安全能力兜底；其他常见零信任为安全积累不足，同时需要考虑零信任产品自身安全风险。
第1列为• 连接器出向机制，可关闭所有入向端口，实现内网彻底隐身；白山云零信任为• 各厂商端口隐藏机制实现水平不一，可能存在端口暴露风险。
第1列为• 节点内置高防DDoS能力，按需开启WAF服务，强化零信任安全；白山云零信任为•历史安全能力积累未与现有零信任体系融合，能力割裂独立。
第1列为• 控制面和节点均架设在白山云安全基座，全网安全能力协同对抗，自动；白山云零信任为• 需要考虑额外购置安全产品如防火墙设备，保障零信任网关和控制面的安全风。
第1列为升级，无需担心零信任产品自身安全风险；白山云零信任为险；同时产品漏洞风险需要运维手动升级修复。
第1列为办公体验；白山云零信任为免客户端和客户端模式按需组合 • 支持免客户端访问，免浏览器设置，免证书或插件安装，支持在所有能；其他常见零信任为大多仅支持客户端模式访问，免客户端模式需安装浏览器插件或证书。
第1列为打开浏览器的终端中便捷访问内部Web应用。
第1列为报价透明简单，按用户数+带宽收费，高性价比；白山云零信任为报价复杂昂贵，硬件设备+多套系统授权。
第1列为服务支持；白山云零信任为7*24白山运营和研发团队技术支持，10年一线安服实战经验积累，全天 候业务护航；其他常见零信任为根据付费能力，提供相应等级服务，通常安全服务外包。
## 白山云零信任优势
10年云防积累 
10年+安全攻防实战积累，无需担心零信任网关本身安全风险，同时增强安全兜底能力
彻底隐藏攻击面零信任连接器出向连接机制彻底隐藏内网端口，使得外界找不到攻击对象，收敛攻击面
## 分钟级交付
分钟级开启零信任之旅，免硬件部署、免网络改造、免复杂配置、免升级维护，即开即用，灵活扩容
## 全球边缘网络
基于1000+全球边缘节点，为全球任何位置的员工和资源提供可靠和高性能的网络连接
## 融合统一架构
每个边缘节点具备对称的网络和安全能力，一次接入即可开启多种网络、安全服务，统一配置和运营
## 免客户端访问
免客户端访问，无需进行任何浏览器设置，免安装任何证书或插件，支持在所有能打开浏览器的终端中便捷访问内部Web应用
## 03 应用场景及实践案例
适用场景
认证&案例
实施
## 场景1 云上云下协同办公
直连各个数据中心，无需绕行链路
## 场景2 IM工具远程访问企业内部应用
无缝集成第三方工作台，免改造，安全访问内网服务
## 工作台
• 流程
• 差旅
• 培训
• 招聘
• 绩效
• 知识库
## 白山Access
内网服务代理
• 最小授权
• 统一用户管理
• 访问审计
• 访问加速
链路加密
• 域名管理
## 内部服务
• OA
• 分贝通
• 绩效管理
• 招聘系统
• 培训系统
• 会议室管理
• Jira/confluence
## 支持Web模式和原生模式办公
普通员工
管理者
技术人员
外包服务人员
浏览器
客户端
流程申请
业务处理
资源协调
• 运营状况
报表浏览
审批服务
• 业务工单
远程连接
可见服务
不可见服务
## 白山Access
内网服务代理
资源访问加速
访问安全保障
访问服务审计
统一身份认证
策略引擎支撑
管理引擎支撑
链路加密传输
## 远程连接
V2
## 内部服务
• OA
• HR
• 财务
CRM
• 大屏
• 报表
• 知识库
• Demo环境
• BUG管理
• 流程管理
## 资源
网络设备
## 场景4 互联网业务统一访问入口管控 收敛暴露面，先认证，再连接，拒绝非法访问
• 资源收口，减少攻击面
• 资源隐藏，先认证再连接，对外不可见
• 身份认证，最小化授权，收放自如
• 精细化授权管控
• 资源访问审计，安全事件可追溯
## 场景5 端到端物联网安全
通过零信任SIM卡，全方位接管IOT设备流量，实现智能终端设备安全加速访问内部应用
白山云零信任网关
连接接收主机
IOT设备
设备授信
• 设备指纹
• 身份认证
终端检测
SIM卡
• 环境基线
• 安全分值
持续风险评估引擎
动态自适应风险评估
设备状态
应用系统
访问行为
设备身份
• 资产暴露面收敛，减少攻击面
• 物联网设备安全检测，防”毒终端”入网
H
连接器
服务器
• 物联网设备实名认证
• 精细化授权管控
• 全网加速能力
• 资源访问审计，安全事件可追溯
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
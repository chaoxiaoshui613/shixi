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

Document: Web安全加速解决方案.pdf [part 1]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - 定向威胁诱捕 — [concept] 针对定向威胁的诱捕技术
  - 网站快照 — [concept] 分区域、分时间对外提供快照访问控制的功能。
  - 内容防篡改 — [concept] 防止网站内容被篡改的安全功能
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - 威胁情报 — [concept] 用于识别和防护恶意软件、勒索病毒等威胁的情报信息
  - 漏洞攻击防护 — [concept] 基于大数据人工智能攻击识别引擎，防御SQL注入、XSS攻击等漏洞攻击的功能。
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - XSS攻击 — [concept] 跨站脚本攻击，一种常见的Web攻击类型。
  - 恶意扫描 — [concept] 一种漏洞攻击类型，通过扫描系统寻找漏洞。
  - CVE — [acronym] 公共漏洞和暴露的缩写，漏洞编号体系。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - Referer — [concept] HTTP请求头中的来源页面地址，用于访问控制
  - UA — [acronym] aliases=User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息
  - 封禁 — [concept] 禁止特定请求或IP访问的处置动作
  - 人机验证 — [concept] 验证请求来自人类而非机器的处置动作
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 三级 — [concept] 该资质认证的等级，表示三级
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - .a — [concept] iOS静态库文件格式
  - 语义分析引擎 — [concept] 用于语义分析的检测引擎，是三大核心检测引擎之一。
  - 0day漏洞 — [concept] aliases=零日漏洞 0Day漏洞，指尚未公开的软件漏洞。
  - 纵深防御 — [concept] 一种安全防护机制，在请求检测和响应检测阶段都有检测模块介入。
  - 云WAF — [product] 基于云的Web应用防火墙，用于检测和防御网络攻击
  - OWASP — [acronym] 开放Web应用安全项目的缩写，Web安全标准组织。
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - 网页快照 — [concept] 对网页内容进行快照保存的功能
  - 内容替换 — [concept] 一种安全功能，通过抓取源站内容进行敏感内容分析并修复，保证源站内容一致性。
  - 防盗链 — [concept] 一种安全功能，用于防止其他网站盗用资源。
  - 区域屏蔽 — [concept] 允许或禁止特定区域终端用户访问网站资源的功能
  - 源站保护 — [concept] 限制回源请求和隐藏源站地址以保护源站的功能。
  - 访客鉴权 — [concept] 支持时间戳防盗链和域名路径维度鉴权的功能。
  - Bot行为管理 — [concept] 使用ATD智能引擎及威胁情报库甄别分类友好及恶意机器人程序的功能
  - ADS — [acronym] 抗DDoS攻击系统，提供全链路流量防御
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - BGP — [acronym] 边界网关协议，用于路由通告
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - 缓存策略 — [concept] 配置缓存行为的策略，包括缓存类型和缓存时间等
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - SSL&TLS — [concept] aliases=SSL,TLS 用于加密HTTPS通信的协议
  - 大数据 — [concept] 用于安全分析的技术
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - IPv4 — [acronym] 互联网协议第四版
  - IPv6 — [acronym] 互联网协议第六版
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - COOKIE粘住 — [concept] COOKIE粘住，一种会话保持策略，基于Cookie将请求定向到同一服务器。
  - 回源健康检查 — [concept] 对多个源 IP 进行健康检查，失败次数超限时禁用该源 IP
  - 高级缓存 — [concept] 针对不同资源进行服务器缓存设置的配置项
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - Gzip — [concept] 一种网页资源压缩格式
  - SNI — [acronym] SNI，服务器名称指示，用于在TLS握手时指定主机名。
  - OCSP — [acronym] OCSP，在线证书状态协议，用于检查证书状态。
  - AI引擎 — [concept] 用于漏洞攻击防护的智能算法模型，深度检测网站后门。
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 混合模式 — [concept] aliases=温合模式 敏感词取YUNDUN默认词库与用户自定义敏感词并集的模式
  - 敏感词 — [concept] 需要被过滤和替换的敏感信息词汇
  - 白名单 — [concept] 允许访问的域名或地区列表
  - 回源请求 — [concept] 从CDN节点向源站发起的请求
  - 威胁情报库 — [concept] 用于甄别分类机器人程序的威胁情报数据库
  - 精准访问控制策略 — [concept] 针对七层提供的精准化访问控制策略
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 缓存 — [concept] 缓存数据
  - TLS — [acronym] aliases=TransportLayerSecurity 一种加密协议，用于在网络通信中提供安全性。
  - 可视化推演 — [concept] 实时展示WAF攻击数据的功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 边缘云服务提供商 — [concept] 提供边缘云服务的服务商类型。
  - 白山边缘云平台 — [product] 白山云构建的边缘云平台，整合网络、安全、算力。
  - 全球异构资源调度 — [concept] 白山边缘云平台的核心技术之一，指对全球异构资源的调度能力。
  - 全球高性能网络 — [concept] 白山边缘云平台的核心技术之一，指高性能的全球网络。
  - 边缘云原生技术 — [concept] 白山边缘云平台的核心技术之一，指边缘场景下的云原生技术。
  - 边缘安全技术 — [concept] 白山边缘云平台的核心技术之一，指边缘场景下的安全技术。
  - 云盾安全 — [product] 白山云全资收购的安全产品线名称。
  - 一体化智能云安全平台 — [product] 白山云发布的智能云安全平台名称。
  - 边缘云Serverless容器平台技术能力要求 — [concept] 信通院制定的边缘云Serverless容器平台技术标准名称。
  - 可信开源合规能力要求 — [concept] 信通院制定的可信开源合规能力要求标准名称。
  - 专有云综合能力技术要求 — [concept] 信通院制定的专有云综合能力技术要求标准名称。
  - SD-WAN2.0技术与产业发展 — [concept] 中国通信标准化协会制定的SD-WAN 2.0技术与产业发展报告名称。
  - 零信任系统技术规范 — [concept] 中国产业互联网发展联盟制定的零信任系统技术规范名称。
  - 零信任系统接口技术要求 — [concept] 中国产业互联网发展联盟制定的零信任系统接口技术要求名称。
  - 零信任系统服务接口规范用户认证接口 — [concept] 中国产业互联网发展联盟制定的零信任系统服务接口规范用户认证接口名称。
  - 国家信息安全等级保护三级认证 — [concept] 中国国家信息安全等级保护的三级认证。
  - CS2信息系统建设和服务能力评估体系 — [concept] 信息系统建设和服务能力评估体系中的CS2等级。
  - ISO27001 — [acronym] aliases=信息安全管理体系认证 信息安全管理体系国际标准。
  - ISO27017 — [acronym] aliases=云服务信息安全控制实施指引 云服务信息安全控制实施指引国际标准。
  - ISO27701 — [acronym] aliases=隐私信息管理体系认证 隐私信息管理体系国际标准。
  - ISO20000 — [acronym] aliases=IT服务管理体系认证 信息技术服务管理体系国际标准
  - ISO22301 — [acronym] aliases=业务连续性管理体系认证 业务连续性管理体系国际标准。
  - 漏洞入侵防护 — [concept] 检测和处置针对Web系统脆弱性入侵行为的功能。
  - CC攻击防护 — [concept] aliases=CC防护 针对CC攻击的防护功能，支持人机验证和防护力度级别。
  - DDoS攻击防护 — [concept] 基于自研ADS系统清洗DDoS攻击的功能。
  - 网页基础防护 — [concept] 基于多引擎驱动的网页安全防护场景。
  - 流量攻击治理 — [concept] 为Web、APP等业务提供DDoS攻击治理和爬虫管理的场景。
  - 网页内容安全 — [concept] 防止网页内容被篡改和过滤敏感信息的场景。
  - CNVD — [acronym] 国家信息安全漏洞共享平台的缩写。
  - 内容防盗链 — [concept] 保护网站资源不被盗用的功能。
  - IP行为分析 — [concept] 基于大数据机器学习分析用户行为的功能。
  - 内容缓存加速 — [concept] 通过边缘节点缓存静态文件以提高访问速度的功能。
  - IPv6授权体系 — [concept] IPv6授权体系，指支持IPv6地址授权管理的体系。
  - 多协议支持 — [concept] 多协议支持，指支持多种网络协议的能力。
  - HTSP — [acronym] HTSP，可能为HTTPS的某种扩展或变体，具体含义需上下文。
  - 非标端口 — [concept] 非标端口，指非默认的端口号。
  - 回源策略 — [concept] 回源策略，指决定如何从源站获取内容的策略。
  - 轮询 — [concept] 轮询，一种负载均衡策略，依次分配请求。
  - IP哈希 — [concept] IP哈希，一种负载均衡策略，根据IP地址哈希分配请求。
  - 回源长连接 — [concept] 回源长连接，指与源站保持长连接以减少连接开销。
  - Gzip压缩 — [concept] Gzip压缩，一种文件压缩技术，用于减少传输数据量。
  - 页面智能优化 — [concept] 页面智能优化，指对网页进行自动优化以提升性能。
  - 错误状态码优化 — [concept] 错误状态码优化，指对HTTP错误状态码进行优化处理。
  - 售后服务 — [concept] 售后服务，指产品售后的支持服务。
  - 产品托管 — [concept] 产品托管，指将产品托管给服务商管理。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 重保护航 — [concept] 重保护航，指重要活动期间的安全保障服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - 态势感知 — [product] 网络安全态势感知系统，用于监测和分析安全威胁。
  - 云原生 — [concept] 一种基于云计算架构的应用开发和部署理念。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - Bot管理 — [concept] 对自动化机器人流量进行识别和管理的安全功能。
  - 隐藏源站 — [concept] 隐藏源站IP以增强安全性的技术
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - ISO9001 — [concept] 质量管理体系国际标准
  - 高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 边缘安全 — [concept] 边缘计算环境下的安全防护概念
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 防护策略 — [concept] 用于配置防护行为的策略
  - 高防 — [jargon] 高防IP或高防服务
  - H5 — [acronym] HTML5的简称，指移动端网页应用
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 等保测评 — [concept] 等级保护测评的简称
  - 边缘云服务 — [product] 提供网络、安全、计算一体化服务的云服务模式
  - ISO27018 — [concept] 个人可识别信息安全管理体系认证标准
  - ISO37301 — [concept] 合规管理体系认证标准
  - 零信任产品 — [product] 基于零信任安全理念的产品
  - SD-WAN方案 — [product] 软件定义广域网解决方案
  - 可信云 — [concept] 信通院推出的云服务评估认证体系
  - SASE成熟度 — [concept] 安全访问服务边缘成熟度认证等级
  - 智能备源 — [concept] 智能备用源服务
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - ASP — [acronym] 微软公司开发的动态网页技术
  - Shell — [concept] 操作系统的命令行解释器
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 网络空间主权 — [concept] 国家在网络空间的主权概念
  - Gartner — [product] 全球知名的信息技术研究和咨询公司
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - 白山边缘云 — [product] 提供融合安全能力的边缘云平台
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 抗DDoS — [concept] 分布式拒绝服务攻击防护能力
  - SD-WAN — [concept] 软件定义广域网，用于优化分支网络连接
  - Serverless — [concept] 一种云计算执行模型，无需管理服务器。
  - 边缘云平台 — [concept] 基于边缘节点的云服务平台
  - ISO — [acronym] 国际标准化组织认证
  - 德勤 — [product] 全球知名的专业服务机构
  - 信通院 — [acronym] aliases=中国信息通信研究院 中国信息通信研究院的简称
  - 工信部 — [acronym] 中华人民共和国工业和信息化部的简称
  - 国家高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - websocket — [contact] WebSocket，一种全双工通信协议。
  - Web安全加速产品 — [contact] 上海云盾科技有限公司的产品名称，用于Web安全加速。
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - WebP自适应 — [contact] WebP自适应，指根据客户端支持情况自动提供WebP格式图片。
  - Web蜜网 — [contact] 针对高风险攻击者使用的工具及攻击手法的诱捕技术。
  - 白山云盾Web安全加速 — [contact] 白山云推出的Web安全加速产品名称。
  - WebShell检测 — [contact] 基于双向流量检测引擎识别WebShell的功能。
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 白山云盾Web安全加速
全球互联|迅捷响应|安全可靠|敏捷创新
2024年12月
目录 TENTS 
白山云概况 
Web安全加速产品篇 
Web安全加速实践篇 
Web安全加速案例篇
白山云概况
## 关于白山云
白山云成立于2015年，作为创新的独立边缘云服务提供商，员工人数500+，技术人员占比65.8%，全球提供14地办公：贵阳(总部)、北京、厦门、上海、深圳、广州、成都、香港、迪拜、西雅图、新加坡、洛杉矶、伦敦、吉隆坡。
白山边缘云平台依托全球异构资源调度、全球高性能网络、边缘云原生技术和边缘安全技术四大核心技术，构建全球网络、安全、算力三位一体的边缘云平台。为企业提供全球网络基础设施服务、边缘算网一体化服务、内容和应用分发服务、网络安全服务、数字化转型API治理与安全服务。
目前，我们已建立了遍布全球的边缘网络，超过1700个边缘节点，储备带宽80T+，海外防御能力4.5T+，遍布海内外城市300+，每日处理全球请求数6000亿+，已覆盖政府以及能源、交通、金融、制造、医疗、地产、互联网、电商、游戏等众多行业，为1000+家企业客户提供安全可靠的高性能服务。
## 全球布局的分支与员工
500+
复合型创新人才
65.8%
技术人员占比
## 14地办公
贵阳（总部）、北京、厦门、上海、淮南、深圳、广州、香港
迪拜、西雅图、新加坡、洛杉矶、伦敦、吉隆坡
## 白山云八年历程
2015-2018
初创期CDN切入构建基础网络资源
抓住移动互联网及短视频行业红利切入头部 KA客户
• 通过CDN形成云资源的全国性布局
• 持续技术创新领跑行业
年收入突破 10亿元
## 2019-2022
发力安全，布局IoT产品矩阵化布局
云资源全球化扩张，重点覆盖东南亚
全资收购云盾安全，形成完整安全产品线
国家能源等IoT领域落地，形成完善垂直行业解决方案
年收入突破 20亿元
## 2023-2026
边缘云安全战略全面升级
• 一体化智能云安全平台正式发布
云资源全球化布局，拓展南美、中东、非洲、俄罗斯形成完整的全球化覆盖
• 大型政企行业及战略行业客户销售规模化增长
• 深入行业，工业互联网等领域形成突破
• 年目标收入突破 40亿元
• 安全+算力 9亿元
800
450
800+
87
已提交专利申请
450+
已获得专利
计算机软件
著作权
• 2017年，被认定为国家高新技术企业
• 2023年，入选国家知识产权优势企业
• 2024年，入选“民营企业发明专利500家”名单
## 参与行业机构、协会工作
亚洲视频行业协会
公共大数据国家重点实验室
## 推动行业标准制定
• 信通院-《边缘云Serverless容器平台技术能力要求》 | 《边缘函数应用场景与业务需求》 |《可信开源合规能力要求》 | 《专有云综合能力技术要求 》
• 中国通信标准化协会 -《算网融合产业运营管理体系研究报告》｜《SD-WAN 2.0技术与产业发展》
信通院、中国通信标准化协会-《SASE技术与应用场景白皮书》
• 中国产业互联网发展联盟-《零信任实战白皮书》 | 《零信任系统接口应用白皮书》 | 《零信任系统技术规范》 | 《零信任系统接口技术要求》
《零信任系统服务接口规范用户认证接口》
## 合规资质
• 国家信息安全等级保护三级认证
• CS2 信息系统建设和服务能力评估体系
• ISO 27001 信息安全管理体系认证
• ISO 27017云服务信息安全控制实施指引
• ISO 27701 隐私信息管理体系认证
• ISO 20000 IT服务管理体系认证
• ISO 22301 业务连续性管理体系认证
• ISO 9001 质量管理体系认证
• ISO 27018个人可识别(PII)信息安全管理体系认证
• ISO 37301 合规管理体系认证
• ISO 14001 环境管理体系认证
• 华为、麒麟软件、南大通用数据库、人大金仓、达梦数据、openEuler等兼容性认证
## 屡获权威认证
• 2024年，再度上榜 “中国互联网综合实力前百家企业”
• 入选 Gartner 《2024边缘分发平台市场指南》
• IDC 《中国边缘云市场跟踪研究，2023H2》显示，白山云市场占有率位居中国边缘公有云市场独立边缘云服务商第2
• IDC 《中国安全访问服务边缘（SASE）技术评估，2024》显示，白山云SASE在所有维度均超行业平均水平，其中网络、场景化、服务支撑能力获满分
• 2023，第四届 贵州省省长质量奖 提名奖
• 零信任产品获评信通院“可信云2021-2022年度技术最佳实践”奖
SD-WAN方案入选信通院 “2021年度SD-WAN优秀评选”方案奖
• 2021年，荣获信通院可信云 SASE成熟度（首批）先进级 认证
• 2019年起，连续6年获得工信部可信云 CDN AAA级 最高级别认证
• 2018年起，连续4年进入 Gartner 全球CDN服务市场指南报告
• 2018年起，连续3年获评 德勤 “亚太高科技高成长500强”
Web安全加速产品篇
## Web安全加速整体介绍
产品介绍：专注保护网站/APP/API等Web业务免遭Web攻击、漏洞利用、系统入侵、篡改、后门和DDoS攻击等威胁的安全防护产品。通过将流量引至边缘节点进行威胁检测和处置以保障源站的安全性和可用性。
计费关键指标：域名数量、边缘节点带宽、非标需求
## 功能：
u 漏洞入侵防护：基于语义分析、规则和机器学习三大引擎，检测和处置针对Web系统脆弱性的入侵行为
Web蜜网：作为一种欺骗防御技术，诱捕攻击者攻击手段和新型攻击手法，获取入侵蜜网的攻击者的威胁特征，助力精准溯源及优化防御规则
u WebShell检测：基于双向流量检测引擎，精确识别WebShell
u CC攻击防护：基于CC智能引擎，配合基线学习和访客鉴权，提供灵活可配置的精准访问控制策略，有效缓解CC攻击；支持安全专家协作
u DDoS攻击防护：基于自研ADS系统，全力清洗DDoS攻击
u 内容安全：过滤和替换应用系统中的敏感信息，支持定制专属敏感词库，避免因敏感信息导致业务系统被关停的风险
## 场景：
u 网页基础防护：基于AI引擎+语义分析引擎+智能规则多引擎驱动，支持定向威胁诱捕，有效治理漏洞入侵、数据泄漏、CC攻击等安全风险（可结合CDN做安全加速）
u 流量攻击治理：为Web、APP等业务提供DDoS攻击等治理服务，爬虫流量管理，保障业务稳定可用（可结合态势感知做爬虫管理）
u 网页内容安全：避免重点时期因黑客入侵导致网页内容被恶意篡改的风险，过滤和替换网页敏感信息，全面提升内容安全性
## 价值：
u合规、一体化的安全建设：有效解决漏洞、攻击、泄漏等各类安全问题，满足等保测评等合规要求；
u全力防御，成本可控：DDoS攻击不计流量全力防护，成本可控；
及时、无感知漏洞响应：专业安全团队7\*24小时持续监测并响应，0day漏洞快速修复，用户无感知 白山云科技BAISHANCLOUD
漏洞攻击防护
Webshell
• 全面防护：SQL注入、XSS攻击、恶意扫描等各种攻击• 灵活处置：支持观察、拦截、封禁多种模式• 一键调整检测力度，应对不同业务场景• 涵盖CVE、OWASP、CNVD、0day等各种漏洞
• 智能算法模型• 私有Webshell特征库• 支持双向流量Webshell检测• 高风险攻击诱捕技术，防护未知威胁• 新型攻击分析和针对性防护• 多种部署模式支持
## 内容防盗链
• 保护网站资源不被盗用
• 支持IP、Referer、UA等多种黑白名单策略
## 区域屏蔽
• 根据特定业务需求，允许或禁止指定区域的用户访问
• 支持国家、国内各省市等维度
## 源站保护
• 限制回源请求数，降低源站压力
• 隐藏源站地址，防止绕过攻击
## CC防护
• 支持人机验证模式
• 支持不同防护力度级别，适配多种场景
## IP行为分析
• 大数据机器学习+千站千面
• 智能分析用户行为，针对性防护
## 访客鉴权
• 支持定制时间戳防盗链
• 支持域名路径维度的鉴权开关
## Bot行为管理
• 私有威胁情报库，区分正常Bot和恶意Bot流量
• 智能分析引擎，识别低频爬虫
## 网站快照
• 通过网站快照保障内容安全，实现内容防篡改和源站永久在线
• 支持分区域开启快照访问，区域细化到国家、省市粒度
• 支持分时间开启快照访问，适应不同时段实际需求
• 支持定时更新、全站5层内容抓取，保障快照可用性
## 内容替换
• 检测和替换敏感信息、反动言论和淫秽内容
• 支持定期专人维护更新的默认词库
• 支持定制专属词库及混合模式检测
01
防护能力
02
防护资源
03
防护类型
04
防护承诺
自研ADS清洗技术，联动运营商级防护策略，实现单节点抗DDoS能力不低于800G
高防清洗节点包含电信、联通、移动三大运营商以及BGP资源和海外资源，覆盖全球
支持四层、七层DDoS防护，可防护类型包括各类洪水攻击、反射类攻击、连接耗尽等
承诺提供全力不计量防护，不按攻击量级额外收费，客户不会产生额外升级成本
## 内容缓存加速
• 通过静态文件在边缘节点缓存以提高网站访问速度
• 支持文件预取、推送刷新等缓存管理功能
• 支持按文件类型缓存、共用缓存、去参数缓存等多种高级缓存策略配置
## IPv6升级
• 支持IPv4/IPv6双栈接入流量加速和防护，同时支持双栈回源
• 支持IPv6授权体系和IPv6天窗改造，实现全面IPv6升级
## 多协议支持
支持HTTP、HTTPS、WebSocket等多种协议，其中HTTPS支持HTSP、OCSP机制，支持TLS多版本兼容和SNI回源能力
## 非标端口支持
除了默认的80、443、8080、8443以及平台预留端口外，可以根据客户业务需求支持其它非标端口
## 回源优化
• 支持轮询、IP哈希、COOKIE粘住等多种回源策略
• 支持回源长连接，减轻高并发请求回源压力
• 支持回源健康检查，根据监控策略自动屏蔽异常源站
## 页面智能优化
• 支持Gzip压缩和页面智能优化，减少传输内容，提高网页访问速度
• 支持WebP自适应，缩小图片大小，提高图片渲染速度
• 支持错误状态码优化，响应定制友好页面，提升用户体验
汇聚白山顶尖安全专家，作为值守团队上升响应通道。为客户提供7\*24小时的售后服务、产品托管、渗透测试、应急响应、重保护航等专家级安全服务。拥有10年一线安服实战经验积累，服务千家政企客户，获得高度认可，包括：两会、国庆、HW、重大活动、安全运营等。
售后服务
产品托管
渗透测试
X重保护航
应急响应
责任共担、联合运营
Web安全加速实践篇
## 场景1：保护并加速网站/Web应用程序
表格：场景 在线电商 门户网站 小程序 H5
《国民经济和社会发展第十三个五年规划纲要》(2016-2020年)《推进互联网协议第六版(IPv6)规模部署行动计划》
表格1：
列包括：场景、在线电商、门户网站、小程序、H5。
## 场景2：顺应政策及市场趋势，零改动升级IPv6
• IPv4/IPv6双栈
实现同应用同时服务IPv4和IPv6用户，平稳过渡IPv4和IPv6共存的时期
• 落实政策指标
集安全、加速、高可用于一体，满足各项政策验证指标
• “天窗”深度改造 全面改造“天窗”问题，根据网页灵活定制改造方案，实现源站零改动
## “没有网络安全就没有国家安全”
由于日趋复杂的国家安全形势和网络空间主权斗争，各政府、企事业单位的网站及核心业务信息系统在一些重要活动期间往往面临更严峻的网络安全挑战。
解决方案：
## 纵深防御
DDoS不计量兜底防护
云WAF+0Day漏洞应急响应解决漏洞攻击
Bot管理、网页快照实现防爬防篡改
## 可用性监控
业务可用性监控+可视化推演大屏
## 立体灾备
全方位监控实现故障快速切换
智能回源策略保障源站可用性
智能备源功能实现源站永久在线
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
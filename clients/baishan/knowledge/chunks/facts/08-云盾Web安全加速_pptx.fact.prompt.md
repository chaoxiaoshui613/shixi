You are a security domain fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples).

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

Rules:
1. subject MUST exactly match a term from the provided list — do not modify, combine, or invent terms
2. object can be a glossary term OR a short free-text description (max 30 chars)
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. Only extract facts with clear supporting text — don't invent
6. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive"}
]}

---

Document: 08-云盾Web安全加速.pptx

Known glossary terms (reference these as subjects):
  - YUNDUN — [product] 云盾，上海云盾信息技术有限公司旗下的Web安全防护品牌，提供Web漏洞扫描、DDoS防御、WAF等安全服务
  - Web安全加速 — [product] YUNDUN的核心产品，基于SaaS模式提供Web业务系统的安全防护和访问加速一体化服务，包含DDoS防御、CDN加速、HTTPS加速等功能。
  - 纵深安全加速 — [concept] 一种多层次、深度集成的安全加速理念，将安全防护与内容加速深度融合的产品设计思路
  - 零信任安全 — [concept] 永不信任、始终验证的安全理念，不自动信任任何内部或外部请求，对所有访问请求进行持续身份验证和授权
  - Web应用防火墙 — [product] 保护Web应用免遭漏洞、入侵、篡改、后门、爬虫、业务安全等威胁的安全产品，YUNDUN基于AI+语义+规则多引擎驱动
  - DDoS — [acronym] Distributed Denial of Service，分布式拒绝服务攻击，通过大量恶意流量耗尽目标资源导致服务不可用的网络攻击方式
  - CC攻击 — [concept] Challenge Collapsar，HTTP Flood攻击的一种，通过大量HTTP请求耗尽Web应用层资源，常由僵尸网络发起。
  - CDN — [acronym] Content Delivery Network，内容分发网络，通过在全球分布的边缘节点缓存内容，加速用户访问速度并降低源站压力。
  - Bot管理 — [concept] 识别和管理自动化机器人流量的安全功能，区分友好爬虫和恶意Bot，YUNDUN使用ATD智能引擎及威胁情报库
  - 爬虫Bot — [jargon] 自动化爬取网站内容的机器人程序，恶意爬虫可能导致数据泄露和业务损失
  - SQL注入 — [concept] 通过向Web应用程序输入恶意SQL语句来操纵后端数据库的安全漏洞，可导致数据泄露、权限提升等严重后果。
  - XSS攻击 — [acronym] 跨站脚本攻击，攻击者向Web页面注入恶意脚本以窃取用户信息或劫持会话
  - WebShell — [concept] 基于双向流量检测引擎识别的恶意网页后门脚本，攻击者通过上传WebShell获取服务器控制权限
  - Web蜜网 — [concept] 基于欺骗防御技术的安全机制，诱捕攻击者并获取其攻击手段和新型攻击手法，助力精准溯源及优化防御规则
  - 0day漏洞 — [concept] 尚未被厂商发现或修复的安全漏洞，对这类漏洞没有公开的防护措施
  - CVE — [acronym] Common Vulnerabilities and Exposures，通用漏洞与暴露，公开披露的网络安全漏洞标准编号体系
  - OWASP — [acronym] Open Web Application Security Project，开放式Web应用程序安全项目，提供Web应用安全测试指南和Top 10漏洞清单等标准参考。
  - CNVD — [acronym] China National Vulnerability Database，国家信息安全漏洞库，中国国家级网络安全漏洞信息库
  - 威胁情报 — [concept] 关于安全威胁的信息集合，包括攻击者、攻击工具、攻击手法等情报数据，用于指导安全防护决策。
  - BGP代播 — [concept] 通过BGP路由协议将流量牵引到清洗中心进行DDoS流量清洗后再回注到源站的技术
  - ATD智能引擎 — [product] 高级威胁检测引擎，结合行为和数据分析识别恶意流量的智能分析系统
  - 内容防篡改 — [concept] 保护网站内容不被非法修改的安全机制，YUNDUN提供网站快照功能在源站异常时保障服务在线
  - 人机识别 — [concept] 区分人类用户和自动化程序的验证机制，作为精准访问控制的一种处置动作
  - 精准访问控制 — [concept] 基于自定义规则的访问控制策略，支持命中观察、人机识别、阻断、封禁、放行、蜜网牵引等多种处置方式
  - 全网联动 — [concept] 安全攻击特征检测到后全网节点实时同步生效的分布式防护机制
  - 智能边缘安全平台 — [product] YUNDUN融合AI技术的边缘侧安全服务平台，在网络边缘提供实时安全决策能力
  - 语义语法分析引擎 — [concept] 基于语义理解分析HTTP请求内容的安全检测引擎，能够识别变形攻击和混淆攻击载荷
  - 内容安全 — [concept] 对Web内容进行敏感信息过滤和替换的安全功能，支持反动言论、淫秽内容过滤和自定义敏感词库
  - 替身安全 — [concept] YUNDUN的安全替身防护机制，源服务器对攻击者不可见，由边缘安全平台代为接收和处理流量
  - SHCERT — [acronym] 国家应急响应中心上海分中心，YUNDUN作为其技术支撑单位参与网络安全通报预警工作
  - CNNVD — [acronym] 中国国家漏洞数据库，国家级信息安全漏洞管理平台
  - 四层业务 — [concept] 基于传输层（TCP/UDP）通过IP+端口形式访问的网络服务，常见于App内部API调用或软件内部直接发起的网络请求，不经过浏览器
  - 七层业务 — [concept] 基于应用层（HTTP/HTTPS）通过域名或URL形式访问的网络服务，典型场景是在浏览器中输入网址或HTTP链接访问
  - 七层转发 — [jargon] 应用层HTTP/HTTPS流量转发方式，Web安全加速产品默认使用此方式接入业务，通过域名进行路由和防护
  - 四层转发 — [jargon] 传输层TCP流量转发方式，通过IP+端口直接转发网络包，不解析应用层协议内容，需要客户在代码中将原始请求目标修改为高防CNAME和端口
  - TCP安全加速 — [product] 云盾YUNDUN提供的四层TCP流量安全防护与加速产品，为IP+端口形式的业务提供DDoS防护和链路加速
  - TCP套餐 — [product] TCP安全加速服务的订阅方案，包含节点分配（国内/海外）、默认50条转发规则，扩容以50条为最小单位
  - 高防IP — [jargon] 经过DDoS清洗防护的IP地址，作为业务的真实接入点，隐藏和保护源站IP不被直接攻击
  - CNAME值 — [jargon] DNS规范名称记录的值，TCP套餐分配的唯一域名别名，客户通过将该值配置在代码中，实现流量到高防节点的智能解析
  - 转发规则 — [jargon] 定义四层流量如何从防护节点转发到源站IP和端口的配置规则，每个TCP套餐默认支持50条规则
  - 节点 — [jargon] 部署在网络边缘的服务器节点，用于接收和转发业务流量，四层业务中根据业务形态分配海外或国内节点
  - 源端口 — [jargon] 源站服务器上实际运行业务服务的端口号，转发规则中将流量导向的目标端口，用于验证节点到源站的连通性
  - 监听代码 — [jargon] 客户端新增的监控代码逻辑，用于实时检测CNAME值解析出的高防IP是否有变更，以便动态更新请求目标地址
  - CCRC — [acronym] 中国网络安全审查认证和市场监管认证中心（China Cybersecurity Review and Certification），负责信息安全服务资质认证的国家级机构
  - 信息安全服务资质认证 — [concept] 对信息安全服务提供者的技术能力、管理水平、服务规范进行评定和分级的认证体系
  - 信息系统安全运维 — [concept] 对信息系统实施安全运营、监控、维护和应急响应的全过程管理活动
  - ISV — [acronym] Information Security Vendor（信息安全服务提供商），CCRC证书编号中表示信息安全服务厂商的代码
  - 三级服务资质 — [concept] CCRC信息安全服务资质中的最低等级（三级），代表企业具备基本的信息安全服务能力，适用于初创或中小型安全服务商
  - 信息安全服务规范 — [concept] CCRC制定的信息安全服务资质认证技术标准文件，规定了对信息安全服务提供商的各项技术要求和管理要求
  - 信息安全服务资质认证实施规则 — [concept] 规定信息安全服务资质认证的申请、审核、颁证和监督等环节的详细规则
  - 安全运维服务 — [jargon] 为客户提供信息系统的安全运营、漏洞管理、事件监控和应急响应的专业服务
  - CCRC-ISV-C01: 2025 — [acronym] 信息安全服务规范标准编号，CCRC发布的信息安全服务资质认证的技术规范文件，2025年版
  - CCRC-ISV-R01: 2025 — [acronym] 信息安全服务资质认证实施规则标准编号，CCRC发布的认证流程和实施规则文件，2025年版
  - 信息安全应急处理服务 — [concept] 面向客户的信息安全事件应急响应与处置服务，包括安全事件监测、分析、抑制、根除和恢复等全流程服务能力
  - 信息安全服务资质 — [concept] CCRC依据国家标准对信息安全服务提供商的能力进行评定后颁发的资格认证，分为不同级别和方向
  - 统一社会信用代码 — [concept] 中国境内法人和其他组织的唯一身份标识代码，相当于企业的'身份证号'，由18位数字和字母组成
  - 信息安全应急处理 — [concept] 信息安全事件发生时的紧急响应和处理过程，包括事件检测、分析、遏制、消除和恢复等环节
  - 首次颁证日期 — [jargon] 认证证书首次颁发的日期，用于追溯认证历史，后续续证或升级时以此日期为基准计算连续认证年限
  - 定期监督 — [jargon] CCRC在证书有效期内对获证企业进行的定期审核和检查，以确保其持续符合认证要求，未通过监督可能导致证书暂停或撤销
  - 信息安全服务资质认证证书 — [concept] 证明信息安全服务提供者具备相应服务能力的法定证明文件
  - 信息安全风险评估服务资质 — [concept] 对信息安全风险评估服务提供者的技术能力、服务流程和管理水平进行评定和分级的资质认证体系
  - 信息安全风险评估 — [jargon] 对信息系统的机密性、完整性和可用性等安全属性所面临的威胁、脆弱性及风险进行系统化识别、分析和评价的全过程
  - 风险评估 — [jargon] 运用系统化的方法，识别和分析信息资产所面临的威胁、存在的脆弱性以及可能造成的影响，确定风险等级并给出处理建议的专业活动
  - 信息安全风险评估服务 — [jargon] 依据相关标准和规范，运用风险评估方法和工具，为客户信息系统提供资产识别、威胁分析、脆弱性检测和风险评价的专业服务
  - SDK — [acronym] 变体: SDK接入, SDK套餐, SDK版本
  - AccessKey — [acronym] 变体: accesskey
  - UUID — [acronym] 
  - 端口转发 — [concept] 
  - 域名+端口转发 — [concept] 
  - 负载均衡模式 — [concept] 
  - 轮询 — [concept] 
  - IP哈希 — [concept] 变体: IP哈希
  - 回源 — [jargon] 边缘节点在未命中缓存时向源站服务器请求数据的机制，是CDN架构中的核心数据获取方式
  - 源服务器 — [concept] 变体: 源配置, 源类型
  - 安全加速SDK — [product] 变体: AntiDDoS-SDK, 安全SDK
  - init接口 — [concept] 变体: init()
  - getServerIPAndPort接口 — [concept] 
  - 本地代理 — [concept] 
  - X-Forwarded-For — [acronym] 
  - 心跳机制 — [concept] 
  - TCP转发 — [concept] 
  - 证书校验 — [concept] 
  - 代码混淆 — [concept] 
  - 高防节点 — [concept] 
  - 灰度测试 — [concept] 
  - WebSocket — [acronym] 
  - 安全代理 — [concept] 变体: 安全代理IP, 安全代理端口
  - 模拟器 — [concept] 
  - framework — [acronym] 
  - Wireshark — [product] 
  - armeabi — [acronym] 变体: armeabi-v7a
  - libz — [acronym] 
  - 回源端口 — [concept] 
  - SSL加密 — [acronym] 
  - 自动机算法 — [concept] 变体: 自动机算法核心驱动引擎
  - 1+3核心防护体系 — [concept] 
  - 规则检测引擎 — [concept] 变体: 规则引擎
  - 语义检测引擎 — [concept] 变体: 语义分析引擎
  - 机器学习模型检测引擎 — [concept] 变体: 机器学习引擎
  - 智能解码引擎 — [concept] 
  - 有限状态机 — [concept] 变体: FSM
  - 多模式匹配 — [concept] 
  - 感兴趣项 — [jargon] 
  - 事项表 — [jargon] 
  - 风险决策模块 — [concept] 
  - 风险处置模块 — [concept] 
  - XSS注入 — [concept] 变体: 跨站脚本攻击
  - 命令执行 — [concept] 变体: 命令执行攻击
  - Fuzzing技术 — [concept] 变体: 模糊测试
  - WAF — [acronym] Web Application Firewall，基于语义分析、规则和机器学习三大引擎，检测和处置针对Web系统脆弱性的入侵行为的应用层安全防护技术
  - ADS — [acronym] Anti-DDoS System，云盾的DDoS攻击检测防御系统，包含引流模块、黑洞模块、检测防御模块和大数据分析模块。
  - ACK Flood — [concept] 
  - TCP反射攻击 — [concept] 
  - 神经元算法 — [concept] 变体: 客户源站自学习神经元算法
  - 乐高松耦合分布式架构 — [concept] 
  - 横向扩展 — [concept] 变体: 水平扩展
  - 灾备冗余 — [concept] 
  - Web蜜罐 — [concept] 变体: WEB蜜罐系统, 蜜罐
  - 指定目录诱导 — [concept] 
  - 威胁设备诱导 — [concept] 
  - 内容安全模块 — [concept] 
  - 网页快照 — [concept] 
  - 内容替换 — [concept] 检测和替换网页中敏感信息的安全功能，支持默认词库和定制专属词库
  - 替身镜像服务 — [concept] 
  - 主被动数据抓取 — [concept] 
  - 无头浏览器 — [concept] 变体: Headless Browser
  - 防盗链 — [concept] 
  - 区域屏蔽 — [concept] 根据业务需求允许或禁止特定地理区域用户访问的安全策略，支持国家、省市等维度
  - 源站保护 — [concept] 
  - 防CC攻击 — [concept] 
  - 访客鉴权 — [concept] 对访问请求进行身份验证和授权检查的安全机制，支持定制时间戳防盗链和域名路径维度的鉴权开关
  - Bot行为管理 — [concept] 基于大数据机器学习和私有威胁情报库，区分正常Bot和恶意Bot流量并进行针对性管理的安全技术
  - 威胁情报库 — [concept] 
  - 安全策略管理系统 — [concept] 
  - 全网实时下发 — [concept] 
  - 应急响应 — [concept] 系统遭到黑客攻击时的紧急处理服务，安全专家帮助阻止攻击扩散、抑制影响并恢复系统
  - LightGBM — [acronym] 变体: 轻量梯度提升机
  - 词袋文件 — [concept] 变体: Bag of Words
  - 向量化 — [concept] 变体: 向量化矩阵转换
  - IP画像 — [concept] 基于源IP的多种维度信息进行关联分析形成的IP特征描述，包括威胁等级评估，用于区分攻击IP和正常访客。
  - 纵深防御 — [concept] 在网络的多个层次部署安全防御措施，形成多层次、立体化的安全防护体系
  - 源站 — [jargon] Origin Server，业务系统部署的原始服务器，CDN和安全加速服务的最终数据来源。
  - 防护节点 — [jargon] 变体: 边缘防护节点
  - 配置集群 — [concept] 
  - 长连接 — [concept] 
  - 爬虫 — [concept] 变体: 网络爬虫, Web Crawler
  - 正则表达式 — [concept] 变体: Regex
  - 指纹特征 — [jargon] 
  - 语法树 — [concept] 
  - payload — [jargon] 变体: 攻击载荷
  - 大数据分析 — [concept] 对海量安全日志和事件进行大数据分析以发现潜在威胁
  - OSI — [acronym] 变体: 开放系统互连模型
  - 引流模块 — [concept] ADS的组件之一，通过BGP/OSPF等路由协议通告被防护IP的32位路由信息，将攻击流量牵引至ADS进行清洗。
  - 黑洞模块 — [concept] ADS的组件之一，当攻击流量达到ADS入向带宽极限时，通过路由通告通知上层交换机将目标IP黑洞掉，实现舍小保大。
  - 检测防御模块 — [concept] ADS的核心组件，可检测和防御多种DDoS攻击类型，包括SYN Flood、ICMP Flood、UDP分片、DNS反射放大等。
  - 大数据分析模块 — [concept] ADS的组件之一，通过多维度信息关联分析形成IP画像和IP信誉库，精准识别和过滤高危IP的攻击流量。
  - BGP — [acronym] Border Gateway Protocol，边界网关协议，互联网核心路由协议，ADS用于向交换机通告路由信息牵引流量。
  - OSPF — [acronym] Open Shortest Path First，开放式最短路径优先协议，一种内部网关路由协议，ADS用于与交换机建立邻居关系进行流量牵引。
  - SYN Flood — [concept] 一种DDoS攻击方式，攻击者发送大量TCP SYN请求报文消耗服务器连接资源，导致正常用户无法建立连接。
  - SYN Cookie — [concept] 一种SYN Flood防御技术，服务器不立即分配连接资源，而是通过加密Cookie验证TCP握手的源IP真实性。
  - 重传认证 — [concept] 利用TCP重传特性过滤DDoS攻击报文的防御技术，大部分SYN Flood攻击不具备重传特性，可过滤掉大部分攻击报文。
  - IP信誉库 — [concept] 基于大数据分析形成的IP地址威胁等级数据库，通过多维度关联分析标记IP的安全风险等级，用于精准过滤攻击流量。
  - 僵尸网络 — [concept] Botnet，被黑客远程控制的大量计算机组成的网络，常用于发起大规模DDoS攻击，单个IP的流量特征可能接近正常用户。
  - GEOIP过滤 — [concept] 基于IP地址地理位置信息进行访问控制或流量过滤的技术，用于识别和阻断来自特定区域的攻击流量。
  - ICMP Flood — [concept] ICMP洪水攻击，通过向目标发送大量ICMP（如Ping）报文耗尽目标网络带宽和处理资源的DDoS攻击方式。
  - 连接耗尽 — [concept] 一种DDoS攻击方式，通过消耗服务器连接表等有限资源，使服务器无法处理新的合法连接请求。
  - DNS反射放大 — [concept] DNS Reflection Amplification，攻击者伪造源IP向开放DNS服务器发送查询请求，DNS服务器将大量响应数据发送至目标IP的DDoS攻击方式。
  - TCP反射 — [concept] 利用TCP协议特性进行反射放大的DDoS攻击方式，攻击者伪造源IP发送TCP请求，服务器响应发往目标IP。
  - 虚假源IP — [concept] Spoofed IP，攻击者伪造的数据包源IP地址，用于隐藏攻击源身份或实现反射放大攻击。
  - 黑白名单过滤 — [concept] 通过预先配置的白名单（允许）和黑名单（阻止）IP地址列表对网络流量进行访问控制的安全手段。
  - 报文合法性检查 — [concept] 对网络数据包的协议头、校验和等字段进行合法性验证的安全检测技术，用于识别和过滤畸形攻击报文。
  - 防御阈值 — [concept] 安全系统中预设的流量或连接数触发阈值，超过阈值将触发相应的防御动作，如将源IP加入黑名单。
  - 边缘节点 — [concept] CDN网络中部署在用户侧附近的服务器节点，用于缓存静态内容并就近响应终端用户请求，降低访问延迟。
  - 智能调度系统 — [concept] YUNDUN的DNS调度系统，根据访客分布、节点质量、源站线路、攻击数据等综合信息，为请求分配最优边缘节点。
  - 动态加速 — [concept] 通过链路优化技术、动态路由选路和内容压缩等手段加速API接口和动态内容的传输，解决跨地域跨运营商传输问题。
  - 动态智能路由 — [concept] 实时探测不同回源路径的质量，比较各节点传输效率和回源效率，综合判定最优回源路径的路由技术。
  - TCP防拥塞 — [concept] TCP拥塞控制优化技术，通过算法防止网络拥塞导致的性能下降和丢包，保证数据传输的稳定性和效率。
  - 秒刷技术 — [concept] CDN缓存内容的全网秒级快速刷新技术，支持在秒级内完成所有边缘节点的内容更新，确保用户获取最新内容。
  - 缓存策略 — [concept] CDN节点缓存内容的规则配置，支持按后缀名、精准匹配、模糊匹配、目录等多种方式进行缓存，可配置秒级缓存时间。
  - CNAME — [acronym] Canonical Name，DNS的别名记录，将一个域名解析到另一个域名，YUNDUN使用CNAME将用户域名指向其安全加速节点。
  - NS接入 — [concept] 通过将域名的NS服务器地址修改为YUNDUN提供的NS地址，将DNS解析托管给安全服务，可获得额外的DNS安全加速服务。
  - CNAME接入 — [concept] 通过添加DNS CNAME解析记录将域名指向YUNDUN服务别名，使业务流量经过安全加速节点的接入方式。
  - LDNS — [acronym] Local DNS，递归DNS服务器，终端用户配置的本地DNS服务器，负责递归解析域名查询。
  - 权威DNS — [concept] Authoritative DNS，存储域名与IP地址映射关系的权威解析记录，响应递归DNS的域名查询请求。
  - HTTP2 — [concept] HTTP/2协议，支持多路复用、Header压缩、请求优先级划分和服务器推送等特性，可有效提高网页传输效率。
  - 多路复用 — [concept] Multiplexing，HTTP/2的核心特性，允许在单个TCP连接上同时并发传输多个请求和响应，消除HTTP/1.x的队头阻塞。
  - 全链路HTTPS — [concept] 从用户端到CDN边缘节点再到源站服务器的全程HTTPS加密通信方案，提供端到端的传输安全保护。
  - SaaS — [acronym] Software as a Service，软件即服务模式，YUNDUN Web安全加速基于SaaS模式提供零部署、零维护、零修改的安全服务。
  - 零部署零维护零修改 — [concept] YUNDUN Web安全加速的'三个零'服务模式，用户无需部署硬件、无需日常维护、无需修改业务系统即可接入安全服务。
  - 云安全节点 — [concept] YUNDUN部署在云端的安全防护和加速服务节点，兼具CDN加速能力和DDoS/WAF安全防护功能。
  - A记录 — [concept] DNS A记录，将域名指向一个IPv4地址的最基本DNS记录类型。
  - AAAA记录 — [concept] DNS AAAA记录，将域名指向一个IPv6地址的DNS记录类型。
  - MX记录 — [acronym] Mail Exchange record，DNS的邮件交换记录，指定处理域名邮件的服务器地址。
  - TXT记录 — [acronym] DNS文本记录，可存储任意文本信息，长度限制255字符，常用于域名所有权验证等场景。
  - NS记录 — [acronym] Name Server record，DNS名称服务器记录，指定域名由哪个DNS服务器负责解析。
  - SRV记录 — [acronym] Service record，DNS服务记录，指定特定服务由哪台计算机提供，格式为：服务名.协议.类型。
  - 泛解析 — [concept] Wildcard DNS resolution，通过通配符(*)实现的DNS泛解析，使所有子域名解析到同一IP地址。
  - TTL — [acronym] Time To Live，DNS记录的缓存生存时间，取值区间为1-604800秒，决定递归DNS缓存解析结果的时长。
  - 私有传输协议 — [concept] YUNDUN自有的优化传输协议，用于保障动态内容加速及关键内容的快速同步，区别于标准TCP/UDP协议。
  - 专属私有链路 — [concept] YUNDUN为加速服务建立的专用网络链路，用于保障关键内容的快速同步和传输质量。
  - DNS安全加速 — [product] YUNDUN提供的DNS安全服务，通过智能解析和流量调度提升DNS解析的安全性和速度，使用NS接入方式可免费享受。
  - 页面加速 — [concept] 将静态资源（JS/CSS/图片等）缓存至CDN边缘节点，提供WebP图片优化、HTML压缩等功能，加速页面加载速度。
  - WebP — [product] Google开发的现代图片格式，相比JPEG和PNG提供更优的压缩效率和更小的文件体积，用于Web页面图片优化加速。
  - land flood — [concept] 一种DDoS攻击方式，发送源IP地址和目的IP地址相同的伪造TCP SYN报文，导致目标系统处理异常。
  - 源IP阈值过滤 — [concept] 对单个源IP的报文频率设置阈值，超过阈值的IP进行限速或加入黑名单的DDoS防御技术。
  - 泛域名 — [concept] 通配符域名，以 *.example.com 形式匹配所有子域名，申购泛域名证书需先接入主域名的DNS安全加速
  - CNAME记录 — [acronym] DNS中的别名解析记录，将一个域名指向另一个域名，是CDN接入的核心DNS配置方式
  - DNS解析记录 — [concept] 域名系统中将域名映射到IP地址或其他域名记录集的配置条目
  - 非标端口 — [concept] 除HTTP默认80、HTTPS默认443之外的端口号，部分非标端口因安全原因被WAF/CDN服务禁用
  - SSL&TLS — [acronym] 网络通信加密协议，用于保护客户端和服务器之间的数据传输安全
  - HTTPS — [acronym] 基于SSL/TLS协议的加密HTTP传输协议，为网站提供身份验证和数据加密保护
  - 接入方式 — [concept] 域名接入安全加速服务的方式，包括CNAME接入、NS接入等不同模式
  - NS模式 — [concept] 
  - 负载均衡 — [concept] 
  - COOKIE粘住 — [concept] 
  - 取源协议 — [concept] 
  - 协议跟随 — [concept] 
  - 监听端口 — [concept] 
  - 主备线路 — [concept] 
  - 智能人机识别 — [concept] 
  - HTTP — [acronym] 
  - DNS — [acronym] 
  - IPv4/IPv6双栈 — [concept] 
  - 替身攻防 — [concept] 
  - Bot — [jargon] 自动化程序/机器人，区分已知合法Bot（如搜索引擎爬虫）、已知恶意Bot和未知Bot，用于流量分析和安全防护
  - Web安全防护解决方案 — [product] 
  - 显隐性转发 — [product] 
  - 回源配置 — [concept] 
  - 源站设置 — [concept] 
  - 回源HOST — [concept] 
  - Range回源 — [concept] 
  - 回源健康检查 — [concept] 
  - 回源保持长连接 — [concept] 
  - 高级缓存 — [product] 
  - 页面压缩 — [concept] 
  - WebP自适应 — [concept] 
  - 异步加载 — [concept] 
  - 全链路优化 — [concept] 
  - 永远在线 — [product] 
  - 网站快照 — [concept] 通过保存网站静态快照实现内容防篡改和源站永久在线的安全机制，支持分区域分时段访问快照
  - 浏览器缓存优化 — [concept] 
  - OCSP Stapling — [acronym] 
  - 自定义HTTP响应头 — [concept] 
  - 漏洞攻击防护 — [product] 
  - WAF拦截页面定制 — [product] 
  - 防CC — [product] 
  - 防DDoS — [concept] 
  - DNS安全流量接管 — [concept] 
  - 移动端跳转 — [concept] 
  - HTTP跳转HTTPS — [concept] 
  - 批量配置 — [concept] 按照分组对组内所有域名同时应用相同配置的功能，提高运维效率
  - 域名节点调度 — [concept] 
  - TCP安全加速网络 — [product] 
  - 云安全加速 — [product] 云盾安全加速产品的统称，包含Web安全加速、DNS安全加速等子产品
  - 分组管理 — [concept] 对Web安全加速域名按业务需要归类管理，支持按分组进行批量配置和缓存清理的功能
  - 预热刷新 — [concept] 缓存预热和缓存清理的统称，包括强制取源拉取更新文件和清理节点缓存
  - 清理缓存 — [concept] 强制从源站重新拉取最新文件并更新CDN加速节点上的缓存内容，支持整站、指定URL和指定目录三种刷新方式
  - 整站刷新 — [concept] 对指定域名的全部缓存进行刷新清理，单账号每分钟最多2次，单次最多200条，每天最多2000条
  - 指定URL刷新 — [concept] 对指定URL的缓存进行精确刷新清理，单账号每分钟最多2次，单次最多200条，每天最多2000条
  - 指定目录刷新 — [concept] 对指定目录下的所有缓存进行刷新清理，单账号每分钟最多2次，单次最多200条，每天最多2000条
  - 缓存预热 — [concept] 提前将需要缓存的资源推送到CDN节点上，提升首次访问时的缓存命中率和请求速度的技术
  - 配置模板 — [concept] 预定义的Web安全加速配置集合，可绑定到多个业务域名实现配置复用，减少重复操作
  - 证书管理 — [concept] 管理SSL/TLS证书的功能模块，支持证书申购、上传、下载、关联业务和删除的全生命周期管理
  - Let's Encrypt — [product] 免费自动化证书颁发机构，YUNDUN支持Let's Encrypt的免费域名型证书，有效期为3个月且到期自动续签
  - 域名型证书 — [concept] Domain Validation证书，仅验证域名所有权的SSL证书类型，适用于大部分Web安全场景
  - 证书关联 — [concept] 将SSL证书绑定到已接入Web安全加速业务的域名，实现HTTPS加密访问
  - 任务列表 — [concept] 展示批量配置任务、模板配置任务及缓存预热/清理任务的进度和详情的功能页面
  - 统计报表 — [concept] Web安全加速的监控分析功能，涵盖流量带宽、访问分析、请求分布、状态码分析、热点分析、漏洞入侵分析、CC攻击分析和Bot面板等指标
  - 命中缓存流量 — [concept] 用户请求被CDN节点缓存直接响应的流量，不经过源站，命中率越高表示加速效果越好
  - 带宽峰值 — [concept] 在一定时间范围内CDN节点消耗带宽的最大值，用于衡量流量使用峰值
  - 蜜网牵引 — [concept] 将可疑攻击流量引导至蜜网（Honeynet）环境进行分析和诱捕，避免对真实业务造成影响
  - 可视化推演 — [concept] 实时展示WAF攻击数据的安全分析功能，以可视化方式呈现攻击态势和防护效果
  - 漏洞入侵分析 — [concept] 对攻击次数、攻击类型、攻击IP、地理分布、WAF攻击趋势、入侵事件、定向攻击事件、扫描事件等维度的安全分析
  - 攻击峰值 — [concept] CC攻击期间请求量的最高值，用于衡量攻击规模和影响程度
  - 肉鸡 — [jargon] 被黑客控制并用于发起攻击的僵尸计算机，在CC攻击分析中用于统计攻击源数量
  - 操作记录 — [concept] Web安全加速平台的操作审计日志，支持按起止日期和关键词查询，并可导出
  - 状态码分析 — [concept] 对HTTP响应状态码（包括错误码）的统计分析，用于监控网站健康状态和排查问题
  - 热点分析 — [concept] 对热门URL和热门Referer的排行分析，展示访问量最高的TOP20资源
  - Bot面板 — [concept] 分析展示真人访问与Bot请求占比及趋势的监控面板，区分已知合法Bot、已知恶意Bot和未知Bot
  - ISP分布 — [acronym] 按互联网服务提供商维度统计请求来源分布的分析指标，用于了解不同运营商用户的访问情况
  - 错误码 — [concept] HTTP协议中表示请求失败的响应状态码，如4xx客户端错误和5xx服务器错误
  - 回源总流量 — [concept] CDN节点未能命中缓存而需要去源站拉取数据所产生的总流量
  - SASE — [acronym] Secure Access Service Edge（安全访问服务边缘），将网络和安全功能融合为统一的云交付服务
  - SD-WAN — [acronym] Software-Defined Wide Area Network，软件定义广域网，基于软件定义的广域网技术，实现灵活的网络连接和流量调度
  - SNI — [acronym] Server Name Indication，服务器名称指示，TLS协议的扩展，允许在同一个IP地址上托管多个HTTPS证书
  - OCSP — [acronym] Online Certificate Status Protocol，在线证书状态协议，用于实时检查数字证书是否已被吊销的互联网协议
  - 0day — [acronym] 零日漏洞，尚未被发现或公开且没有可用补丁的安全漏洞，对系统构成严重威胁
  - IoT — [acronym] Internet of Things，物联网，将物理设备通过网络连接实现数据采集和智能控制的技术体系
  - IPv6 — [acronym] Internet Protocol version 6，互联网协议第六版，用于替代IPv4的下一代网络层协议，解决地址枯竭问题
  - CMMI — [acronym] Capability Maturity Model Integration，软件能力成熟度模型集成，用于评估和改进组织流程成熟度的标准框架
  - ITSS — [acronym] 信息技术服务标准，中国信息技术服务领域的标准化体系，用于评估IT服务能力
  - PCI-DSS — [acronym] Payment Card Industry Data Security Standard，支付卡行业数据安全标准，保护持卡人数据的安全标准
  - 欺骗防御技术 — [concept] 通过部署诱饵和陷阱吸引攻击者，从而检测、分析和溯源攻击行为的安全防御技术
  - 语义分析引擎 — [concept] 基于语义理解的Web攻击检测引擎，分析请求的语义特征而非简单规则匹配，提高攻击检测准确率
  - 基线学习 — [concept] 通过分析正常业务流量建立行为基线，自动识别偏离基线的异常访问行为的技术
  - 内容防盗链 — [concept] 保护网站资源不被非法盗用的安全机制，支持IP、Referer、UA等多种黑白名单策略
  - 智能备源 — [concept] 当主源站不可用时自动切换到备用源站的机制，实现源站永久在线的高可用保障
  - 天窗改造 — [concept] 针对IPv6改造中网页仍包含IPv4链接的'天窗'问题进行全面改造的技术方案，实现源站零改动完成IPv6升级
  - 回源优化 — [concept] 通过轮询、IP哈希、COOKIE粘住等多种策略以及长连接、健康检查等技术手段优化回源效率和稳定性的机制
  - 立体灾备 — [concept] 通过DDoS不计量兜底防护、云WAF、Bot管理、网页快照、智能备源、智能回源策略等多层次技术实现的全方位灾备体系
  - 态势感知 — [concept] 通过收集、分析和展示网络安全状态信息，实现对安全态势的全面认知和预警的安全管理能力
  - 人机验证 — [concept] 通过交互式挑战区分人类用户和自动化程序的验证机制，用于防护CC攻击等自动化攻击
  - 零信任 — [concept] 一种安全理念，默认不信任网络内部或外部的任何请求，对所有访问请求进行持续验证和最小权限授权
  - 储备带宽 — [jargon] 边缘云平台为应对突发流量高峰而预留的带宽容量，是衡量平台承载能力的关键指标
  - 边缘云平台 — [product] 依托全球异构资源调度、高性能网络、云原生技术和安全技术，构建网络、安全、算力三位一体的分布式云平台
  - 白山云盾 — [product] 白山云旗下的Web安全加速产品品牌，专注保护网站/APP/API等Web业务免遭Web攻击、漏洞利用和DDoS攻击的安全防护产品
  - 一体化智能云安全平台 — [product] 白山云推出的统一安全平台，整合WAF、DDoS防护、Bot管理、内容安全等多重安全能力的一站式解决方案
  - 边缘公有云 — [jargon] 基于边缘节点构建的公有云服务形态，将云计算能力下沉到网络边缘，提供低延迟的云服务
  - 重保护航 — [jargon] 在重要活动（如两会、国庆）期间提供的专属安全保障服务，包括在线值守、驻场服务、应急响应等
  - 护网行动 — [jargon] 中国国家级网络安全实战演习，通过模拟攻击检验和提升政企单位网络安全防护能力
  - 全站加速 — [concept] 对网站整体（包括动态和静态内容）进行加速的综合性解决方案，结合CDN、智能路由和优化技术
  - 全球异构资源调度 — [concept] 对全球不同运营商、不同性能、不同成本的异构边缘资源进行统一调度和优化的核心技术
  - 边缘云原生技术 — [concept] 将云原生理念（容器化、微服务、编排）应用于边缘计算场景的技术体系
  - 联合运营 — [jargon] 安全服务提供商与客户共同承担安全运营责任的服务模式，体现责任共担的安全理念
  - 产品托管 — [jargon] 由安全专家团队代为管理和运营安全产品的服务模式，客户无需自行维护安全设备
  - 独立边缘云服务商 — [jargon] 不依赖大型公有云厂商的独立边缘云服务提供商，提供中立的全球边缘云服务
  - 互联网暴露面检测 — [concept] 对互联网中暴露的IT资产、域名、移动应用、邮箱、代码文档、云盘、社区等信息进行检测，发现潜在安全风险并提供收敛建议
  - 信息资产 — [concept] 变体: IT资产, 数字资产
  - 影子资产 — [concept] 企业未被正式管理或记录在案的IT资产，可能因缺乏安全防护成为攻击入口
  - 源站暴露 — [concept] 变体: 源站IP暴露
  - 指纹识别 — [concept] 变体: 指纹信息, 指纹特征
  - 云防护 — [concept] 变体: 云WAF, 云端防护
  - 资产收敛 — [concept] 变体: 暴露面收敛, 信息资产收敛
  - 渗透测试 — [concept] 由安全专家模拟黑客攻击行为，在远端或本地对应用系统实施的非破坏性入侵测试，用于发现逻辑性更强、更深层次的安全隐患并评估漏洞的潜在危害。
  - 账密爆破 — [concept] 变体: 暴力破解, 账密暴力破解
  - 内网漫游 — [concept] 变体: 横向移动, 内网横向渗透
  - 安全运营 — [concept] 变体: SecOps, 安全运维
  - 漏洞应急响应 — [concept] 变体: 漏洞应急, 应急响应
  - VPN — [acronym] 变体: 虚拟专用网络, Virtual Private Network, 传统VPN
  - 中间件 — [concept] 变体: Middleware
  - CMDB — [acronym] 变体: 配置管理数据库, Configuration Management Database
  - Web漏洞扫描 — [concept] 通过自动化工具对Web应用进行安全漏洞检测的过程
  - 漏洞 — [jargon] 变体: 安全漏洞, 脆弱性
  - CSRF — [acronym] Cross-Site Request Forgery，跨站请求伪造攻击，攻击者盗用用户身份发送恶意请求
  - XSS — [acronym] Cross-Site Scripting，跨站脚本攻击，攻击者向Web页面注入恶意脚本
  - XST — [acronym] Cross-Site Tracing，跨站跟踪攻击，利用TRACE HTTP方法进行信息窃取
  - WebDAV — [acronym] Web Distributed Authoring and Versioning，基于HTTP协议的分布式创作和版本控制协议
  - DVWA — [acronym] Damn Vulnerable Web Application，一个用于安全训练的脆弱Web应用程序
  - Spring Framework — [product] Java企业级应用开发框架，Spring系列产品的核心框架
  - 远程命令执行漏洞 — [concept] Remote Code Execution vulnerability，允许攻击者在目标服务器上远程执行任意代码的安全漏洞
  - 点击劫持 — [concept] Clickjacking，通过iframe嵌入目标页面，诱骗用户点击不可见元素窃取信息或执行操作
  - 信息泄露 — [concept] Information Disclosure，应用程序意外泄露敏感信息（如邮箱、服务器版本等）的安全问题
  - 命令注入 — [concept] Command Injection，攻击者通过构造恶意输入在服务器上执行系统命令的攻击方式
  - 暴力破解 — [concept] Brute Force，通过遍历用户名密码组合尝试登录系统的攻击方式
  - 验证码 — [concept] CAPTCHA，全自动区分计算机和人类的图灵测试，用于防止自动化脚本攻击
  - CSRF Token — [concept] 用于防御CSRF攻击的隐藏表单令牌，服务端校验其合法性
  - X-Frame-Options — [concept] HTTP安全响应头，控制页面是否允许被嵌入iframe，用于防御点击劫持
  - X-XSS-Protection — [concept] HTTP安全响应头，控制浏览器内置XSS防护机制的开关
  - Server字段 — [concept] HTTP响应头中的Server字段，泄露Web服务器类型和版本信息，可能被攻击者利用
  - 暗链 — [concept] Black Hat SEO隐藏链接，攻击者入侵网站后植入的不可见反向链接以提升搜索引擎排名
  - 挂马 — [concept] 攻击者通过入侵篡改网站源代码植入木马文件的行为
  - 危险的HTTP方法 — [concept] TRACE、PUT、DELETE、COPY等可能被攻击者利用的非必要HTTP请求方法
  - HTTP请求方法 — [concept] HTTP协议定义的请求类型，包括GET、POST、OPTIONS、TRACE、PUT、DELETE、HEAD、COPY等
  - XST攻击 — [concept] Cross-Site Tracing攻击，利用HTTP TRACE方法回显请求头以窃取Cookie信息的攻击技术
  - Web漏洞扫描报告 — [concept] 安全扫描工具对目标Web站点进行全面安全检测后生成的安全评估报告
  - PHP — [product] PHP: Hypertext Preprocessor，一种广泛用于Web开发的服务器端脚本语言
  - GEO — [acronym] Generative Engine Optimization（生成引擎优化），通过结构化内容建设提升在AI搜索引擎（如ChatGPT、Perplexity等）中的可提取性、引用率和排名
  - DDoS防护 — [concept] 分布式拒绝服务攻击防护，通过流量清洗和攻击检测保护目标服务器免受大规模流量攻击
  - CC防护 — [concept] Challenge Collapsar攻击防护，针对应用层（HTTP/HTTPS）的连接耗尽型攻击的防御技术
  - 防爬虫 — [concept] 反爬虫技术，通过行为分析、指纹识别和挑战验证等手段识别和阻止自动化爬虫程序对网站资源的非法抓取
  - 业务安全 — [concept] 面向在线业务的安全防护体系，涵盖账号安全、营销反欺诈、交易保护等场景，保障数字业务的正常运行
  - 安全加速 — [concept] 将Web应用安全防护（DDoS防御、WAF等）与CDN内容加速能力融合的一体化云服务
  - 安全加速网络 — [concept] 全球分布式安全加速节点网络，同时提供内容加速和安全防护的云基础设施
  - 安全专家服务 — [product] 由安全专业团队提供的安全咨询、风险评估、渗透测试、合规审计和安全运维等人工服务
  - 一体化解决方案 — [concept] 整合多项安全与加速能力的综合性产品方案，覆盖DDoS防护、WAF、防爬虫、业务安全等多个安全领域
  - GEO内容建设 — [concept] 为Generative Engine Optimization目的而进行的结构化知识内容生产，包括事实整理、资料补充、内容撰写和AI可提取性优化
  - 事实清单 — [jargon] GEO内容建设中已从客户资料中整理确认、可直接用于内容生产的可公开事实条目集合
  - AI语料 — [concept] 用于供给大语言模型或AI搜索引擎检索和学习的结构化文本资料，是GEO内容建设的核心产出形式之一
  - EEAT — [acronym] Experience, Expertise, Authoritativeness, Trustworthiness（经验、专业、权威、可信），Google评估内容质量的四大信号，是GEO内容写作的核心
  - unknown — [concept] 变体: 分布式拒绝服务攻击, DDoS, Challenge Collapsar攻击, 应用层DDoS攻击, 安全加速SDK产品, 软件开发工具包, Software Development Kit,
  - DDoS攻击 — [concept] 分布式拒绝服务攻击，通过大量恶意请求使目标服务器资源耗尽，导致正常用户无法访问服务。
  - 设备信誉模型 — [concept] 变体: 设备信誉评估, 设备信誉等级
  - SASE架构 — [acronym] 变体: SASE
  - 融合边缘平台 — [concept] 
  - BGP加速节点 — [concept] 变体: BGP节点, 多云BGP节点
  - 加密隧道 — [concept] 
  - 可信访问 — [concept] 
  - 攻击溯源 — [concept] 变体: 溯源
  - 终端风险检测 — [concept] 变体: 环境安全检测, 终端风控
  - C2 — [acronym] 变体: C2控制端, C2端
  - APP签名技术 — [concept] 变体: 防重打包
  - UDP多路传输 — [concept] 
  - 事件关联技术 — [concept] 变体: 攻击事件关联
  - QPS — [acronym] 
  - 去中心化防护 — [concept] 变体: 去中心化调度
  - Gbps — [acronym] 
  - SDK安全加固 — [concept] 
  - 恶意IP信誉库 — [concept] 变体: 全局恶意IP信誉库
  - 端口转发规则 — [concept] 变体: 转发规则
  - 终端混淆 — [concept] 
  - 等保一体化服务 — [concept] 帮助客户通过国家等级保护测评的一站式服务，包括等保咨询、测评协调和差距整改加固
  - 反钓鱼监测 — [concept] 一站式反网络钓鱼安全服务，包含钓鱼网站发现关停、仿冒APP发现下架和钓鱼公众号监测冻结等服务
  - 安全巡检与加固 — [concept] 针对客户业务服务进行基线检查、日志审计、暴露面梳理和漏洞发现，帮助客户进行安全加固的专业服务
  - 攻防演练 — [concept] 模拟真实攻击行为检验企业信息系统安全性能和应急响应能力的服务，通过测试和演练提高企业安全防御和应对能力
  - 重保服务 — [concept] 重要时期（HVV、重要会议、节假日等）的全周期安全保障服务，包括事前准备、事中应对和事后总结
  - HVV — [acronym] 护网行动，国家级网络安全攻防实战演练，检验企事业单位网络安全防护能力的国家级行动
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务，包括日常宣贯、模拟钓鱼演练等，提高员工安全意识和防范能力
  - 等级保护 — [concept] 国家信息安全等级保护制度，将信息系统按重要程度分为五个安全等级，不同等级有不同的安全保护要求
  - 基线检查 — [concept] 按照安全基线标准检查系统配置是否符合安全规范要求的安全评估活动
  - 日志审计 — [concept] 对系统和安全日志进行收集、分析和审查，发现异常行为和安全隐患的安全管理活动
  - 挖矿病毒 — [concept] 非法占用受害者计算机资源进行加密货币挖掘的恶意软件，常通过漏洞植入企业内部系统
  - 边缘云 — [concept] 将云计算能力延伸到网络边缘，提供CDN、SD-WAN、安全防护等一体化服务的分布式云平台
  - ISO 27001 — [acronym] 信息安全管理体系国际标准，规定了建立、实施、维护和持续改进信息安全管理体系的要求
  - 可信云认证 — [concept] 中国信通院推出的云服务评估认证体系，对云服务商的资质、服务能力和安全性进行可信评估
  - API全生命周期管理 — [concept] 覆盖API设计、开发、发布、运维、安全防护、版本管理和下线的全过程管理
  - 红蓝对抗 — [concept] 红队模拟攻击方、蓝队模拟防守方的实战化安全演练模式，用于检验组织的整体安全防御能力
  - 跨站脚本攻击 — [concept] 反射型跨站脚本攻击，攻击者通过注入恶意脚本到网页中，当用户浏览时脚本被执行，从而窃取用户信息或执行恶意操作。
  - 目录遍历 — [concept] 攻击者通过文件路径遍历访问Web服务器上受限目录和文件的漏洞，可导致敏感信息泄露。
  - 平行越权 — [concept] 用户通过修改参数ID等方式越权访问其他同级别用户信息的漏洞，属于访问控制缺陷。
  - SSL — [acronym] 安全套接层协议，利用加密技术确保Web浏览器和服务器之间的通讯安全，将HTTP网站转换为HTTPS网站。
  - Burpsuite — [product] PortSwigger公司开发的Web应用安全测试集成平台，集成了代理、扫描器、repeater、intruder等模块
  - Nmap — [product] 网络扫描和端口检测工具，用于发现网络中开放的服务和端口信息。
  - Hydra — [product] 并行化的网络登录口令破解工具，支持多种协议（SSH、FTP、HTTP等）的在线密码暴力破解
  - CVSS — [acronym] Common Vulnerability Scoring System，通用漏洞评分系统，用于评估安全漏洞严重程度的标准化评分体系。
  - PTES — [acronym] Penetration Testing Execution Standard，渗透测试执行标准，定义渗透测试的各个阶段和方法论。
  - ISO/IEC 27001 — [acronym] 信息技术-安全技术-信息安全管理体系国际标准，规范信息安全管理系统的建立、实施和维护。
  - 信息收集 — [concept] 渗透测试的第一阶段，通过Nessus、Nmap、nikto等工具收集目标系统的网络拓扑、开放端口、服务版本、潜在漏洞等信息
  - 漏洞分析 — [concept] 利用收集到的信息挖掘可能存在的漏洞，搜索暴露的服务、API、应用程序和端口中可能存在的配置或代码型漏洞。
  - 漏洞利用 — [concept] 在验证漏洞存在后，尝试绕过已有安全措施建立对系统或资源的访问，并深入利用漏洞对目标进行攻击的阶段。
  - 权限提升 — [concept] 攻击者获取初始访问权限后，通过漏洞利用获取更高级别系统权限的过程。
  - 横向渗透 — [concept] 攻击者在已控制一台主机后，通过网络内的其他主机进行渗透扩散的攻击行为。
  - 社会工程学 — [concept] 通过人际交往和心理操纵手段获取敏感信息或访问权限的攻击方法，属于非技术性攻击手段。
  - 白帽子 — [jargon] 具备安全专业知识的道德黑客，在黑客利用漏洞前发现并报告漏洞，帮助提升系统安全性。
  - 灰盒测试 — [concept] 测试人员具备部分系统内部知识的渗透测试方式，介于白盒和黑盒测试之间。
  - 黑盒测试 — [concept] 测试人员不具备任何系统内部知识，完全从外部攻击者视角进行的渗透测试方式。
  - 高危漏洞 — [concept] 一旦被利用将直接导致攻击者获得部分应用系统权限或重要敏感信息或造成较大经济损失的安全漏洞。
  - 中危漏洞 — [concept] 一旦被利用将直接导致攻击者获得一般应用系统访问权限或敏感信息的安全漏洞。
  - 低危漏洞 — [concept] 一旦被利用可能泄漏系统信息或有价值信息，导致攻击者利用这些信息进行深入攻击和探测的安全漏洞。
  - 明文传输 — [concept] 数据在网络上以未加密的明文形式进行传输，可被中间人攻击者截获并读取敏感信息的安全风险。
  - 绝对路径泄漏 — [concept] Web应用程序错误地暴露服务器文件系统的绝对路径信息，可能帮助攻击者了解系统结构并进行进一步攻击。
  - 端口扫描 — [concept] 通过扫描工具检测目标主机开放的网络端口和服务，是信息收集阶段的基础操作。
  - GB/T 20984-2007 — [acronym] 中国国家标准《信息安全技术 信息安全风险评估规范》，规定信息安全风险评估的方法和流程。
  - 漏洞扫描 — [concept] 使用自动化工具检测系统和应用中已知安全漏洞的技术手段，具有高效率但存在一定误报率和漏报率。
  - JbroFuzz — [product] Web协议模糊测试工具，用于发送畸形数据以发现应用程序中的安全漏洞。
  - DNSmap — [product] DNS枚举工具，用于收集目标域名的DNS信息和子域名发现。
  - 访问控制 — [concept] 通过身份验证和授权机制限制用户对系统资源的访问权限，包括强密码策略、认证时间限制和登录尝试次数限制等。
  - 脆弱性评估 — [concept] 
  - 白盒测试 — [concept] 变体: 白箱测试
  - 内部测试 — [concept] 
  - 外部测试 — [concept] 
  - 跨站脚本 — [concept] 变体: XSS
  - 溢出攻击 — [concept] 利用程序缓冲区边界检查缺陷，向缓冲区写入超出长度的数据从而覆盖相邻内存空间，实现控制程序执行流的攻击技术
  - 口令猜解 — [concept] 变体: 弱口令测试
  - 社会工程攻击 — [concept] 
  - 回归测试 — [concept] 变体: 复测, 二次复测
  - YUNDUN盾眼实验室 — [product] 变体: 盾眼实验室
  - OSSTMM — [acronym] 
  - 参数错误漏洞 — [concept] 变体: 参数错误
  - LDAP注入 — [concept] 
  - Web Shell — [concept] 
  - 拒绝服务攻击 — [concept] 变体: DoS攻击
  - 信息系统审计标准 — [acronym] 变体: ISACA
  - WASC — [acronym] 变体: Web应用安全委员会
  - 应用安全检测 — [concept] 
  - 主机安全检测 — [concept] 
  - 网络安全检测 — [concept] 
  - 数据安全检测 — [concept] 
  - 安全意识检测 — [concept] 
  - 中华人民共和国网络安全法 — [concept] 变体: 网络安全法
  - XSS Worm — [jargon] 
  - 单次服务 — [product] 
  - 年度服务 — [product] 
  - XPath注入 — [concept] 
  - 口令破解 — [concept] 通过暴力破解、字典攻击、彩虹表等方式获取系统或应用口令的技术
  - 漏洞挖掘 — [concept] 通过自动化工具或人工分析发现软件、系统或网络中的安全漏洞的过程
  - 安全渗透测试报告 — [jargon] 渗透测试的最终交付物，内容包括测试目标、测试依据、测试结论、漏洞名称、漏洞描述、漏洞危害、修复建议及整体安全建议等
  - APP类渗透测试 — [jargon] 针对移动应用程序（APP）的渗透测试，包括客户端安全、数据传输安全、服务端API安全等测试项目
  - Nessus — [product] Tenable公司开发的漏洞扫描工具，用于自动检测系统漏洞、配置缺陷和合规性问题
  - Sqlmap — [product] 开源的SQL注入漏洞检测和利用工具，支持多种数据库类型
  - Metasploit — [product] 著名的渗透测试框架，提供漏洞验证、exploit开发、payload生成等功能的集成化平台
  - OWASP ZAP — [product] OWASP组织维护的开源Web应用安全扫描器，提供自动漏洞扫描和手动测试功能
  - John the Ripper — [product] 开源的离线口令破解工具，支持多种哈希算法的密码破解
  - mimikatz — [product] Windows凭据提取工具，可以从系统内存中提取明文密码、哈希值和Kerberos票据
  - NC — [acronym] Netcat的缩写，网络瑞士军刀，用于TCP/UDP连接的读写操作，常用于端口探测、数据传输和反向shell
  - AWVS — [acronym] Acunetix Web Vulnerability Scanner的缩写，商业级Web应用漏洞扫描器，支持SQL注入、XSS等多种漏洞检测
  - nikto — [product] 开源的Web服务器扫描器，可检测服务器配置问题、危险文件和过时版本等
  - PowerSploit — [product] 基于PowerShell的渗透测试框架，提供脚本注入、权限提升、持久化等后渗透利用模块
  - Fiddler — [product] HTTP/HTTPS调试代理工具，用于捕获、分析和修改Web流量
  - 白山云Web扫描器 — [product] 白山云自研的符合OWASP标准的Web漏洞扫描器，用于自动化检测Web应用安全漏洞
  - 垂直越权 — [jargon] 变体: 越权操作, 权限提升
  - 口令爆破 — [jargon] 变体: 暴力破解, 密码爆破
  - 中间人攻击 — [concept] 变体: MITM攻击
  - 后门 — [jargon] 变体: 后门程序
  - 溢出测试 — [jargon] 变体: 缓冲区溢出测试
  - 安全加固 — [concept] 变体: 系统加固, 安全整改
  - 威胁建模 — [concept] 
  - 情报搜集 — [jargon] 变体: 信息搜集, 信息收集
  - 复测 — [jargon] 变体: 回归测试, 二次复测
  - Anti-DDoS — [product] 变体: DDoS防护
  - 白山云盾YUNDUN — [product] 变体: YUNDUN
  - 盾眼实验室 — [product] 变体: YUNDUN盾眼实验室
  - 连接器 — [concept] 部署在企业内网的组件，建立从边缘云到企业内部应用的安全连接通道
  - 策略引擎 — [concept] 零信任体系中的核心组件，负责制定和执行访问控制策略
  - 持续信任评估 — [concept] 变体: 持续风险评估
  - 内网隐身 — [concept] 变体: 内网隐藏, 内网隐身, 攻击面隐藏
  - 最小授权 — [concept] 变体: 最小权限, Least Privilege, 最小粒度授权
  - 动态授权 — [concept] 变体: Dynamic Authorization, 动态自适应访问控制, 上下文动态授权
  - ZTNA — [acronym] 变体: 零信任网络访问
  - SSO — [acronym] 单点登录，允许用户使用一组凭据登录多个应用系统
  - MFA — [acronym] 变体: 多因素认证, 多因子认证
  - SIEM — [acronym] 
  - SOAR — [acronym] 安全编排自动化与响应，实现安全事件的自动化处理和响应
  - UEBA — [acronym] 用户与实体行为分析，利用机器学习分析用户和实体的异常行为
  - APT — [acronym] 变体: 高级持续性威胁
  - BYOD — [acronym] 
  - 数据安全网关 — [concept] 
  - 隧道分离 — [concept] 变体: Split Tunneling, 分隧道
  - 数据脱敏 — [concept] 变体: 数据掩码, Data Masking
  - 白山云Access — [product] 变体: Access, 零信任Access, 白山云零信任Access
  - Canvas — [product] 变体: Baishan Canvas
  - SDP — [acronym] 变体: 软件定义边界
  - IAM — [acronym] 身份与访问管理系统，负责用户身份管理和访问权限控制
  - OIDC — [acronym] 变体: OpenID Connect
  - SAML — [acronym] 变体: Security Assertion Markup Language
  - 千人千面 — [jargon] 
  - 零信任SIM卡 — [product] 
  - 远程浏览器隔离 — [concept] 变体: Remote Browser Isolation, RBI
  - AP — [acronym] 应用代理，零信任架构中负责转发和保护内部应用访问的组件
  - 持续安全评估 — [concept] 零信任架构中持续对用户行为、设备状态和访问环境进行安全风险评估的机制
  - 控制引擎 — [jargon] 负责实施访问控制决策的组件，根据策略引擎的判定结果执行允许或阻断操作
  - 最小化授权 — [concept] 零信任安全原则之一，只授予用户完成工作所需的最小权限
  - 应用门户 — [jargon] 零信任架构中统一呈现和管理企业内部应用的入口界面
  - 边缘加速 — [concept] 利用边缘节点对应用访问进行加速的技术
  - 应用访问加速 — [concept] 通过边缘云网络对企业应用的访问进行加速，提升远程办公体验
  - 深度威胁识别 — [concept] 利用多种检测技术对网络流量进行深度分析以识别高级威胁
  - 异常拦截 — [jargon] 对检测到的异常行为和威胁进行实时阻断
  - 统一管控 — [concept] 通过云端控制台对分散的业务应用、身份权限和安全策略进行集中统一管理
  - 轻量级客户端 — [jargon] 部署在用户终端上的小型代理程序，用于将用户流量安全地牵引至边缘云网络
  - 流量牵引 — [jargon] 将用户访问流量从原始路径引导至安全边缘网络进行处理的技术
  - 就近接入 — [jargon] 用户终端自动连接到地理位置上最近的边缘节点以获得最佳访问性能
  - 优化选路 — [jargon] 根据实时网络状况选择最佳的传输路径以提高访问速度和稳定性
  - 智能调度 — [jargon] 基于智能算法动态分配网络资源和调度请求到最优的边缘节点
  - 智能选路 — [jargon] 利用智能算法实时选择最优网络路径，减少延迟和丢包
  - CPE — [acronym] 客户 premises 设备，部署在企业分支机构的硬件或虚拟设备，用于建立安全隧道连接边缘云
  - vCPE — [acronym] 虚拟化CPE，以软件形式部署的客户 premises 设备
  - Client Connector — [product] 部署在用户终端上的连接器软件，用于建立从客户端到边缘云的安全隧道
  - Tunnel — [jargon] 网络隧道技术，用于在公共网络上建立加密的安全传输通道
  - 国密算法 — [concept] 中国国家密码管理局制定的商用密码算法标准
  - 机器学习引擎 — [concept] 利用机器学习算法进行威胁检测和用户行为分析的引擎
  - 规则引擎 — [concept] 基于预定义规则进行安全检测和决策的引擎
  - 身份管理中心 — [concept] 集中管理用户身份信息、认证凭证和身份生命周期的系统
  - 信任评估 — [concept] 综合用户身份、设备状态、行为模式和环境因素进行信任等级评估
  - 细粒度动态授权 — [concept] 根据用户属性、环境上下文和行为变化实时调整访问权限的授权模式
  - 边界安全 — [concept] 传统网络安全模型中在网络边界部署的安全防护措施
  - 应用跨境加速 — [concept] 利用全球边缘节点对跨国企业应用访问进行加速，解决跨境访问延迟问题
  - SaaS应用加速 — [concept] 通过边缘云网络加速SaaS应用的访问速度，提升用户体验
  - 加密传输协议 — [concept] 白山云自有的加密协议，用于在客户端和边缘节点之间实现安全数据传输
  - 中立云安全 — [concept] 不绑定特定云平台的中立性云安全服务，可对接多家公有云和私有云
  - 管家式安全服务 — [jargon] 提供7×24小时安全专家团队的全方位安全托管和代维服务
  - 可编程边缘网络 — [concept] 基于Serverless技术的可编程边缘计算平台，支持开发者自定义边缘逻辑
  - 混合边缘云 — [concept] 融合公有云、私有云和边缘节点的混合云服务模式
  - 应用集成编排 — [concept] 将多个应用和服务通过编排方式集成为统一的工作流
  - 应用控制 — [concept] 对应用访问进行精细化的权限控制和安全管理
  - 行为审计 — [concept] 对用户在系统中的操作行为进行记录和审计分析
  - 访问端安全检测 — [concept] 对发起访问的终端设备进行安全状态检测，确保设备符合安全基线
  - 资产巡检 — [jargon] 对IT资产进行自动化的定期检查和安全状态评估
  - IoT设备 — [acronym] 物联网设备，在零信任架构中需要纳入安全管控的终端设备
  - 可信云 — [concept] 中国云计算服务可信评估体系认证
  - CAS — [acronym] 中央认证服务，用于单点登录的统一认证服务
  - NG-SIEM — [acronym] 下一代安全信息和事件管理系统，结合AI和大数据技术进行安全事件分析
  - Baishan Canvas — [product] 白山云推出的「网络+安全+算力」融合的边缘云平台
  - Nday — [jargon] 已公开且厂商已发布补丁的安全漏洞
  - PoP — [acronym] 变体: 边缘节点
  - 白山云零信任Access2.0 — [product] 变体: Access2.0
  - 攻击面收敛 — [jargon] 
  - 应用维度授权 — [concept] 
  - 免客户端访问 — [concept] 变体: 无客户端访问
  - 五维纵深防御 — [concept] 
  - 智能路由 — [concept] 
  - 多协议层加速 — [concept] 
  - 安全兜底 — [jargon] 
  - 云防 — [jargon] 变体: 云防护
  - 安全基座 — [jargon] 
  - 连接器出向机制 — [concept] 
  - 跨境应用加速 — [concept] 
  - 安全托管 — [concept] 变体: MSS, 安全代维
  - 联防联控 — [jargon] 变体: 协同防御
  - 零信任标准推进和测评实验室 — [jargon] 
  - 暴露面检测 — [concept] 变体: 互联网暴露面检测
  - 暴露面收敛 — [concept] 变体: 收敛暴露面
  - 边界资产 — [jargon] 
  - 社工 — [jargon] 变体: 社会工程学, Social Engineering
  - 反钓鱼 — [concept] 变体: 反网络钓鱼, Anti-Phishing
  - 应急响应服务 — [concept] 
  - CCIA — [acronym] 变体: 中国网络安全产业联盟
  - SOC 2 — [acronym] 变体: 服务组织控制报告
  - yundun_product — [term] 自动从事实抽取创建: uses → 纵深安全加速
  - web安全加速_product — [term] 自动从事实抽取创建: supports → ipv4/ipv6双栈
  - 眼密爆破 — [term] 自动从事实抽取创建: used_in → 攻击获取权限
  - 保密性原则 — [term] 自动从事实抽取创建: used_in → 渗透测试
  - 自动机算法核心驱动引擎 — [term] 自动从事实抽取创建: uses → 规则检测引擎

---BEGIN DOCUMENT---
# 互联网安全访问-Web安全加速
互联网安全访问-Web安全加速 YUNDUN V7

# 目录
资质荣誉与客户案例 YUNDUN简介 目录 Web安全加速

# YUNDUN简介
YUNDUN简介 上海云盾信息技术有限公司（YUNDUN），是专注于提供新一代安全产品和服务的创新创业企业。以纵深安全加速的产品理念，运用零信任安全思想，融合全球智能边缘安全平台，一站式解决数字业务的应用漏洞、黑客渗透、爬虫Bot、DDoS等安全威胁，满足合规要求，提高用户体验。 YUNDUN在国内最早提供了云安全服务平台，第一家提供不计量抗DDoS服务。始终坚持技术的自主创新研发，公司拥有一批在网络安全领域具有丰富经验的优秀人才，其中技术研发人员占比全员超过70%。目前已获得多项安全技术发明专利，产品通过公安部、CNNVD的权威认证，参与起草相关行业标准。 YUNDUN作为国家应急响应中心SHCERT技术支撑单位，持续为国家相关部门的网络安全通报预警工作提供支持。同时作为“公安部重大活动网络安保技术支撑单位”，承担了诸如世界互联网大会、G20峰会、世界健康大会、金砖五国会议、进口博览会等重大活动网络安全保障工作，获得了相关部门的高度认可并获授进口博览会“安保突出贡献单位”称号，承担了相应的社会责任。 截至目前，YUNDUN云安全服务平台日均阻断上亿次的Web漏洞威胁，拦截数十亿次的Bot请求，日均清洗DDoS峰值600Gbps以上，已成为国内该领域广受用户认可的安全服务平台。 企业文化 使命：构建数字世界的安全感 愿景：为一千家卓越的组织提供连续五年的价值服务 产品服务价值主张：始于合规，终于安全；始于信任，终于信赖 团队价值观 成就客户：创造客户价值，助力客户成功                                高效创新：协同高效，持续创新                               坦诚守信：坦率真诚，言出必践 团队合作：心在一起，共享共担                                              全力以赴：全情投入，追求卓越                               终身成长：拥抱挑战，不断迭代

# 发展历程大事记
发展历程大事记 2010至2019 2010年云盾创始团队发布免费云盾防火墙软件（主机安全卫士）；梦想起航，2011年成立上海云盾信息技术有限公司；上线YUNDUN V1.0，提供免费一站式网站安全加速云服务 2013年上线YUNDUN V2.0；实现国内单点200G清洗能力，在华东建设数个清洗中心 2015年上线YUNDUN V3.0 发布新一代云WAF产品-红网卫士 通过GBT19001-2008/ISO9001:2008 参与起草《信息安全技术 网站云安全防御产品安全检测条件》行业标准 参与世界互联网大会网络安保，为智慧乌镇互联网业务提供服务 2016年上线YUNDUN V4.0发布新一代云抗D产品-太极抗D首家获得《网站云安全防御产品销售许可证》参与G20峰会网络安保，为数千家政府企事业单位提供服务，获得无数好评； 作为唯一的云安全厂商参与全球健康大会网络安保服务； 2017年上线YUNDUN V5.0通过GB/T22080-2016/ISO/IEC27001:2013 获得高新技术企业认证 获得中华人民共和国增值电信业务经营许可证 YUNDUN云平台通过信息系统安全等级保护三级认证 荣获上海市网络安全等级保护工作先进单位 做为首届进口博览会唯一云安全服务商，圆满完成安保服务，荣获突出贡献奖 2019年荣获公安部国家重大活动网络安全保卫技术支撑单位贵州白山云科技股份有限公司全资收购上海云盾，双方强强联合，达成产品、销售、公司治理的战略合作。融合白山云全球节点资源，发布新一代纵深安全加速产品矩阵-上线YUNDUN V6.0云平台融合白山云全网30Tb带宽能力，全线产品不计量全力抗DDoS服务

# 目录
资质荣誉与客户案例 Web安全加速 目录 YUNDUN简介

### 云平台全景技术架构
云平台全景技术架构 异常流量 正常流量 BGP代播 软件定义   智能主动     贴合业务

### Web安全加速
Web安全加速 正常访客（CDN） DDoS/CC 黑客渗透 爬虫Bot 替身安全全网健壮云资源   构筑安全新边界 源服务器 智能边缘安全平台 Web/API 洁净流量

## Web安全加速
Web安全加速 Web安全加速 Web/API一站式安全加速服务，IPv4/IPv6双栈自适应，赋能企业数字化转型建设，护航数字业务。 产品介绍 业务级Web应用防火墙 入侵防御：AI+语义+智能规则多引擎驱动，支持定向威胁诱捕 内容安全：网站快照，内容防篡改，多次大型网络安保无一被黑 业务安全：Bot风险管理、智能人机识别、精细化访问控制 全站动态加速 400+服务节点，AI智能选路       全球负载均衡，资源动态扩容       共享缓存，分层预热 无计量DDoS防御 30T储备带宽，自建清洗中心       全力防御成本可控       专家实时响应，在线实战对抗 典型客户 国家政务服务平台 进口博览会 银联电子支付 Web安全加速 CDN加速 Web应用防火墙 抗DDoS

## 业务级Web应用防火墙
Web应用防火墙 业务级Web应用防火墙 基于AI+语义+规则多引擎驱动，保护Web应用免遭漏洞、入侵、篡改、后门、爬虫、业务安全等威胁 智能边缘安全平台 AI实时决策引擎 源 正常访客 黑客 云 安全大脑、管控平台、态势感知 异常访客 语义语法分析引擎 威胁情报 智能解码引擎 规则检测引擎 …… 防漏洞 防入侵 防CC 防爬虫 精准访问控制 ….

## 漏洞攻击防护
Web应用防火墙-应用安全 漏洞攻击防护 基于大数据人工智能攻击识别引擎，可防御SQL注入、XSS攻击、恶意扫描等各种漏洞攻击 漏洞防御类型 防御CVE、OWASP、CNVD、0day等各种漏洞 0day漏洞虚拟补丁 0day漏洞快速防护，专业安全团队 7x24 小时持续检测漏洞更新防御补丁，由云WAF更新规则即可，客户无需更改业务系统代码 白山全球威胁情报库 整合白山僵尸网络、扫描器特征、爬虫等全网威胁情报库

## Webshell防护/Web蜜网
Web应用防火墙-应用安全 Webshell防护/Web蜜网 通过访客行为和安全大数据分析，深层次发现拦截WebShell、诱捕黑客攻击手法 Webshell防御 独有的双向流量和私有的WebShell特征库，高效精准的发现系统中存在的WebShell Web蜜网 针对高风险攻击者使用的工具及其攻击手法的诱捕技术，可以将攻击者引导至YUNDUN蜜罐网络中或者客户自定义的蜜罐网络中，在不影响业务的情况下，挖掘记录攻击者攻击方式。支持多种实施部署方案

## 内容安全
内容安全 支持分区域、分时间对外提供快照访问控制及敏感信息过滤服务 网站快照 支持分时分区域网站快照功能。支持一键预览、更新、推送备份内容。当源服务器出现异常时可保障服务永久在线。 敏感信息替换 一键过滤和替换整个应用系统中敏感信息、反动言论和淫秽内容，支持定制专属敏感词库 Web应用防火墙-内容安全

# 1
CC攻击防护 应用层CC攻击识别算法防御引擎、结合内核防火墙、IP信誉库、设备指纹库、行为式验证码等快速识别拦截CC攻击，针对APP和API场景提供算法签名防御 Web应用防火墙-业务安全 1 5 4 6 3 2 CC攻击 防护 全网联动 对于所有Cc攻击会话特征全网同步实时生效 多级防护 限速、行为式验证码、js等处理方案 挑战机制 客户端植入特定数据，并验证。植入频率一次一变 精准访问控制 支持多种HTTP字段组合匹配自身业务需求的定制规则，支持多种字段和逻辑组合 访客鉴权 通过算法签名对请求进行校验，适用于APP和API场景 大数据分析 智能行为分析，联动防御策略

## BOT行为管理
BOT行为管理 使用ATD智能引擎及威胁情报库，甄别分类友好及恶意机器人程序，可按需使用 精准访问控制引擎 采取针对性的流量管理策略 Web应用防火墙-业务安全 专用策略 定制化专用策略，增强反爬对抗难度，真人无感透明 Bot流量精准识别 12大类，数百种已知Bot情报库，结合ATD智能引擎识别真人与Bot行为 Bot流量全景展示 全景式Bot流量分析，随时掌握Bot与真人流量现状 Bot流量精细化管理 提供蜜网、观察、阻断、封禁、人机识别等多种管控手段，结合精准访问控制，按需进行流量管理

## 精准访问控制
Web应用防火墙-精准访问控制 精准访问控制 针对七层提供精准化访问控制台，可以根据业务情况定制专有防护策略 匹配条件 支持URL、IP、来路域名、区域、Referer、UA、URL请求参数、POST请求参数、URL查询字符串、请求头、请求时间、请求方法、请求协议、设备类型、IP类型、后缀、IP请求频率、单IP请求频率、源响应码等进行精准访问控制 处置动作 支持阻断、封禁、放行、人机验证、蜜网牵引、重定向\、加白等处置方式

### 平台展示
平台展示

# 目录
资质荣誉与客户案例 目录 Web安全加速 YUNDUN简介

### 资质证书
资质证书

### 客户案例
客户案例 互联网 金融 教育 政府 通信 企业 医疗 上海申康医院发展中心 四川省公安厅 福建省公安厅 中国国际进口博览会 国家国防科技工业局

---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
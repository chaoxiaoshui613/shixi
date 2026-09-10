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

Document: 白山云渗透测试服务技术白皮书.pdf [part 3]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - 0day漏洞 — [concept] aliases=零日漏洞 0Day漏洞，指尚未公开的软件漏洞。
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 普通 — [concept] 漏洞攻击防护的等级之一，较为宽松，基本无误防。
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 操作记录 — [concept] 查看和查询Web安全加速操作日志的功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 盾眼 — [product] 云盾推出的安全产品
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - 社会工程攻击 — [concept] aliases=社会工程学攻击,社工攻击 利用人的心理弱点进行探测、分析和欺骗的攻击方式
  - 漏洞挖掘 — [concept] 挖掘系统漏洞的工作
  - 安全建议 — [concept] 针对漏洞提出的安全改进建议章节
  - 内部测试 — [concept] 从内部网络进行的渗透测试
  - 外部测试 — [concept] 从外部网络进行的渗透测试
  - 测试方式 — [concept] 测试的具体方法或手段
  - 渗透测试模型 — [concept] 描述渗透测试从五个方面进行测试的框架
  - 信息收集技术 — [concept] 渗透测试中收集目标系统信息的技术手段
  - 站点信息收集 — [concept] 收集WEB服务信息、数据库信息和站点结构的过程
  - 端口扫描技术 — [concept] 通过扫描TCP/UDP端口确定开放服务数量和类型的技术
  - 溢出攻击技术 — [concept] 利用程序缓冲区溢出漏洞进行攻击的技术
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 注入漏洞 — [concept] 服务端未校验输入导致数据执行危险操作的漏洞类型
  - 参数错误 — [concept] 程序接收客户端参数时未过滤导致的漏洞类型
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 时间的控制 — [concept] 对服务时间进行管理控制
  - 目标对象的选择 — [concept] 选择测试目标对象的过程
  - 操作系统 — [concept] 管理计算机硬件与软件资源的系统软件
  - 网络设备 — [concept] 用于网络通信的硬件设备
  - Oracle — [product] 甲骨文公司开发的数据库管理系统
  - MySQL — [product] 一种开源的关系型数据库管理系统
  - MSSQL — [product] 微软的SQL Server数据库
  - FTP — [acronym] aliases=文件传输协议 文件传输协议
  - .NET — [product] 微软公司的软件开发框架
  - Shell — [concept] 操作系统的命令行解释器
  - 项目经理 — [concept] 负责管理渗透测试项目的人员角色
  - 渗透测试工程师 — [concept] 执行渗透测试的技术人员
  - 漏洞复核专家 — [concept] 负责评估渗透测试质量和漏洞修复情况的专业人员。
  - YUNDUN盾眼实验室 — [product] aliases=盾眼实验室 白山云的安全研究实验室，持续进行安全攻防研究。
  - 渗透测试用例 — [concept] 用于渗透测试的测试案例集合
  - 远程溢出攻击 — [concept] 通过网络远程利用缓冲区溢出漏洞的攻击方式
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - 主机安全检测 — [concept] 对主机设备进行安全漏洞检测的过程
  - 主机漏洞扫描 — [concept] 扫描主机设备以发现安全漏洞的技术
  - 远程缓冲区溢出 — [concept] 远程利用缓冲区溢出漏洞的攻击类型
  - 弱口令 — [concept] 强度较低、容易被猜测或破解的密码
  - 网络安全检测 — [concept] 对网络设备进行安全漏洞检测的过程
  - 网络设备漏洞扫描 — [concept] 扫描网络设备以发现安全漏洞的技术
  - 数据安全检测 — [concept] 对数据安全进行漏洞检测和分析的过程
  - 数据库漏洞扫描 — [concept] 扫描数据库以发现安全漏洞的技术
  - 敏感数据明文传输 — [concept] 未加密传输敏感数据的安全问题
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 安全意识检测 — [concept] 通过社会工程攻击方式检测信息系统管理者和用户安全意识薄弱环节的测试方法
  - 数据库信息 — [concept] 关于数据库的基本信息
  - 站点结构 — [concept] 网站页面的组织结构和链接关系
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 口令猜解技术 — [concept] 对用户口令进行猜测和破解的技术
  - SMB/CIFS — [concept] 用于文件共享的网络协议
  - TELNET — [concept] 远程登录协议
  - SSH — [acronym] 安全外壳协议，用于远程登录服务器
  - TerminalService — [concept] 远程桌面服务
  - HTTPForm — [concept] HTTP表单认证方式
  - XSSWorm — [concept] 利用跨站脚本传播的蠕虫
  - LDAP注入 — [concept] 针对LDAP查询的注入攻击
  - XPath注入 — [concept] 一种通过向XPath查询注入恶意代码以操纵XML数据的攻击方式
  - 系统命令注入 — [concept] 通过输入构造系统命令的注入攻击
  - 命令注入 — [concept] 一种通过向系统命令执行函数注入恶意命令的攻击方式
  - 项目管理 — [concept] 白山云为渗透测试服务提供的专业项目管理。
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 网络拓扑图 — [concept] 展示网络设备连接关系的图示
  - 互联网 — [concept] 全球性的计算机网络系统
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - WEB程序 — [contact] 通过Web浏览器访问的应用程序
  - WEB服务信息 — [contact] 关于WEB服务的基本信息，如版本等
  - WEB扫描器 — [contact] 具备爬虫功能等用于扫描WEB应用的工具
  - WEB漏洞技术 — [contact] 针对WEB应用漏洞的挖掘和利用技术
  - Web应用 — [contact] 通过浏览器访问的应用程序类型


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
##  项目化服务，全过程专业管理
白山云为渗透测试服务提供专业的项目管理，每个渗透测试服务配置项目经理、双组渗透测试工程师、漏洞复核专家。全过程按渗透测试流程服务流程标准化管理。
##  十年攻防研究，专业的渗透团队
白山云有着专业的安全研究团队，YUNDUN盾眼实验室持续十年进行安全攻防研究，通过
长期攻防对抗，积累了上万条渗透测试用例，及时掌握热门漏洞和0DAY漏洞，均有效运用在渗透测试服务中。
 针对业务定制服务，降本提效，安全有效
多样的服务模式，可针对业务定制渗透服务，包括测试方式、服务套餐、业务针对性测试等，可满足客户各类的渗透测试场景。
## 3.5 服务报告
在渗透测试实施工作完成后三个工作日内，渗透测试人员将出示一份渗透测试报告。根据测试结果，白山云测试人员将针对每种威胁进行详细描述，描述内容至少包括了测试范围、过程、使用的技术手段以及获得的成果。
除此之外，白山云测试人员还将结合测试目标的具体威胁内容编写解决方案和相关的安全建议，为管理员的维护和修补工作提供参考。输出如下报告：
 《XX 系统渗透测试报告》
 《XX 系统渗透测试复测报告》（按服务条款约定提供）
## 3.6 服务注意事项
为保障客户系统在渗透测试过程中稳定、安全的运转，我们将提供以下多种方式来进行风险规避。
## 3.6.1 时间的控制
从时间安排上，测试人员将将尽量避免在数据高峰时进行测试，以此来减小测试工作对被测试系统带来的压力。
另外，测试人员在每次测试前也将通过电话、邮件等方式告知相关人员，以防止测试过程中出现意外情况。
## 3.6.2 工具使用
在使用工具测试的过程中，测试人员会通过设置线程、插件数量等参数来减少其对系统的压力，同时还会去除任何可能对目标系统带来危害的插件，如：远程溢出攻击类插件、拒绝服务攻击类插件等等。
## 3.6.3 策略选择
为了防止渗透测试造成的网络和主机的业务中断，在渗透测试中不使用含有拒绝服务的测试策略。
## 3.6.4 技术手段
白山云的渗透测试人员都具有丰富的经验和技能，在每一步测试前都会预估可能带来的后果，对于可能对被测试系统产生影响的攻击方式（如：溢出攻击）将被记录并跳过， 并在随后与客户协商决定是否进行测试及测试方法。
## 3.6.5 监控措施
针对每一系统进行测试前，测试人员都会告知被测试系统管理员，并且在测试过程中会随时关注目标系统的负荷等信息，在渗透测试过程中如果出现被测试系统未响应的情况或其它异常，会立即停止测试工作并联系客户相关人员，在确定原因后并等待正常回复系统，采取必要的预防措施（如调整测试策略等），才可以继续进行。
## 3.6.6 目标对象的选择
为更大程度的避免风险的产生，渗透测试还经常选择对备份系统进行测试。因为备份系统与在线系统所安装的应用和承载的数据差异较小，而其稳定性要求又比在线系统低，因此， 选择对备份系统进行测试也是规避风险的一种常见方式。
## 3.6.7 操作记录
测试人员会在测试过程中形成操作记录文档，以便出现意外后进行追溯。
## 3.6.8 沟通
测试过程中，确定测试人员和客户方配合人员的联系方式，便于及时沟通并解决工程中的难点。
## 4.1 渗透测试模型
渗透测试从应用安全、主机安全、网络安全、 数据安全和安全意识五个方面对信息系统进行测试。 通过模拟黑客攻击，绕过现有的安全防护措施，利用发现的安全漏洞，渗透至信息系统中。下面从这五个方面来阐述渗透测试的过程中的测试内容。
##  应用安全检测
应用安全检测主要采用 Web 扫描等方式对信息系统的应用程序进行探测，发现 SQL 注入、跨站脚本等应用安全漏洞。通过利用这些漏洞，获取应用系统的普通用户、管理员账号口令等敏感信息。在获取一定权限之后，可以对信息系统造成一定的威胁，例如网页篡改、钓鱼、挂马等。
##  主机安全检测
主机安全检测主要采用主机漏洞扫描方式对信息系统的主机设备进行探测，发现远程缓冲区溢出、弱口令等漏洞。通过利用这些漏洞，获取主机的系统控制权限。在获取主机控制权限后，可能对信息系统造成极大威胁，甚至进一步影响到整个内部网络系统中的其他信息系统。
##  网络安全检测
网络安全检测主要采用网络设备漏洞扫描方式对信息系统的网络设备进行探测，发现拒绝服务、弱口令等漏洞。通过利用这些漏洞，可能造成网络拥塞并获取网络设备的控制权限， 甚至对信息系统所在的整个网络造成威胁，造成严重的影响。
##  数据安全检测
数据安全检测主要采用数据库漏洞扫描和人工分析相结合的方式对信息系统的数据安全进行探测和分析，发现数据库弱口令、敏感数据明文传输等漏洞。通过利用这些漏洞，可能获取数据库的控制权限和信息系统敏感数据，甚至对信息系统的核心数据造成破坏，造成极其严重的影响。
 安全意识检测
安全意识检测主要采用社会工程攻击的方式对信息系统的管理者和用户进行探测、分析和欺骗，发现管理制度问题和信息安全意识薄弱等漏洞。通过利用这些漏洞，可能轻易破解原本技术上相对安全的防护措施，甚至直接访问到信息系统的敏感数据。
## 4.2 信息收集技术
无论是恶意用户的攻击还是安全人员的渗透测试工作，信息采集都是非常必要的一步工作，信息收集是所有入侵攻击的前提，只有做到了“知己知彼”，才有可能针对被测试目标的弱点进行深度的挖掘和测试工作，提高入侵的成功率、减少暴露或被发现的概率。
## 4.2.1 系统和应用信息收集
如进行外部测试，测试人员会通过对远程服务的所启动的服务进行扫描和手工提交等工作，根据其返回信息可以获取远程系统及应用的版本号等信息，对于存在弱点的应用还可以进一步挖掘更多的系统信息，例如：SMB、SNMP 等。
如进行内部测试，测试人员会通过对内网主机所启动的服务和端口进行扫描和手动测试等工作，根据其返回的信息，可以获取内网主机的 IP 和端口及应用服务信息，绘制网络拓扑图，对于存在漏洞的主机或应用可以进一步挖掘更多的系统信息。
## 4.2.2 站点信息收集
站点信息主要包括三个部分：WEB 服务信息，数据库信息和站点结构。
通过上面所介绍的手段可获取WEB 和数据库信息。而若想进一步获取站点结构，需要使用爬虫程序。目前，一般 WEB 扫描器都具备比较强大的爬虫功能，通过爬虫程序可以快速的遍历出站点结构，这对于后期的漏洞挖掘是必不可少的基础信息。
## 4.3 端口扫描技术
通过对目标系统主机的TCP/UDP 端口扫描，确定其所开放的服务数量和类型。通过端口扫描可以基本确定一个系统的部分基本信息，结合测试人员的经验可以判断端口的价值和利用方式，以及可以被利用的安全缺陷，为深层次的渗透提供依据。
## 4.4 溢出攻击技术
溢出是比较传统却又很常见的一种漏洞。
溢出攻击的测试过程中，测试人员将根据收集的信息以确认应用或系统的版本，从而判断在当前应用或系统上是否存在已知溢出漏洞和可利用的攻击程序，同时，测试人员会在攻击程序对系统的稳定运行不产生影响的前提下使用攻击程序发起溢出攻击。
## 4.5 口令猜解技术
大部分常见的操作系统及应用均使用帐号/口令的认证方式，因此，在渗透测试过程中，对用户口令的猜解测试也是一个重要的工作环节，白山云在渗透测试过程中，根据系统的不同，至少可以进行以下服务或应用的口令测试：
 SMB/CIFS 
 TELNET 
 SSH 
 FTP 
 POP/SMTP/IMAP 
 Terminal Service 
 MySQL 
 MSSQL 
 Oracle 
 HTTP 
 HTTP Form
## 4.6 WEB 漏洞技术
WEB 应用与操作系统不同，WEB 应用可很容易的根据用户需求而进行编写，因此，大部分WEB 应用并不具备“通用的漏洞”。因此，这就决定了渗透测试人员需具备一定的 WEB 漏洞挖掘能力，这样才能保证在面对陌生系统时进行有针对性的测试工作。
## 4.6.1 跨站脚本
跨站脚本（XSS，Cross Site Script），指服务端程序在接收用户提交信息时没有对信息进行必要的检查或编码而导致页面包含了可能对客户端造成伤害的脚本。跨站脚本直接对客户端浏览器产生影响，如：窃取敏感信息、下载恶意程序、钓鱼等，而由于跨站而形成的 XSSWorm 可能造成更大的威胁。
测试人员根据经验，在可能出现程序交互的位置插入自己构造的测试脚本进行提交，观察返回结果并判断插入的测试脚本是否生效，如不生效则结合返回结果对测试脚本进行进一步的修正，如此反复最终形成可利用的攻击脚本。
## 4.6.2 注入漏洞
注入漏洞中常见的为 SQL 注入（SQL Injection），SQL注入是指当服务端接受客户端信息时，未对客户端信息进行任何校验就将其送入数据库中进行查询操作，而恶意用户只需对客户端提交信息进行一定的构造，就可以导致数据执行一些危险操作。
类似的，注入漏洞还存在其他方式，如：LDAP 注入、XPath 注入、系统命令注入等。
测试人员在测试注入漏洞前，会先根据收集到的一些信息判断远程目标系统类型、编写程序脚本所使用的语言以及后台数据库类型等信息，然后结合交互查询过程中产生的信息提交测试脚本，以确认系统是否存在注入漏洞。
## 4.6.3 参数错误
参数错误与注入漏洞相似，但一般参数错误漏洞是直接作用在 WEB 程序本身，而不像注入漏洞那样作用于后台支撑的应用。
参数错误主要是指在程序接收客户端参数时（一般为 GET 和 POST 两种参数），对客户端提交参数未做过滤，而同时 WEB 脚本之间又不具备严格的访问控制，进而导致通过错误的参数直接浏览、修改甚至获得WEB Shell。
对于错误参数的测试，测试人员需对网站的整体结构有一定的了解，通过测试人员对站点结构的精确掌握，构造错误的参数便可能造成恶意修改站点数据。
## 4.6.4 信息泄露
信息泄露往往来自多个层面，而其中由于服务配置错误引起的信息泄露最为常见。
测试人员在测试信息泄露时，需收集应用服务器的信息，结合该信息测试人员可确认该 应用上可能出现的错误配置，并通过各种手段针对每种可能的错误配置进行逐一排查。同时 测试人员可以结合互联网搜索引擎，搜索并发现目标系统使用人员可能泄露的相关配置信息。
除此之外，测试人员还会结合个人经验对站点的一些目录或文件进行猜解，例如：针对后台管理地址的猜解。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
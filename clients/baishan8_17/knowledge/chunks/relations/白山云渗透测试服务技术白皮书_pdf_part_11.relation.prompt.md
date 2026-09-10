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
6. A dated statement, timeline item, sequential log, or table row may mention multiple terms without asserting a relationship between them. Never infer depends_on, part_of, is_a, or any other relation from co-occurrence in such a record. Extract only when the same evidence explicitly states the relation.
7. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 白山云渗透测试服务技术白皮书.pdf [part 11]

Known glossary terms (extract relations ONLY between these):
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - Windows — [concept] 微软公司开发的操作系统
  - 服务范围 — [concept] 服务覆盖的边界和内容
  - 内部测试 — [concept] 从内部网络进行的渗透测试
  - 外部测试 — [concept] 从外部网络进行的渗透测试
  - 单次服务 — [concept] 一次性提供的服务
  - 年度服务 — [concept] 按年度提供的服务
  - 单次服务和年度服务 — [concept] 按服务周期划分的服务类型
  - 黑盒测试 — [concept] 一种渗透测试方法，测试人员对系统内部信息一无所知。
  - 灰盒测试 — [concept] 介于白盒测试与黑盒测试之间的一种渗透测试方法，测试人员仅知晓部分系统信息。
  - 操作系统 — [concept] 管理计算机硬件与软件资源的系统软件
  - 网络设备 — [concept] 用于网络通信的硬件设备
  - Linux — [product] 一种开源的操作系统内核及发行版
  - AIX — [product] IBM公司开发的Unix操作系统
  - Solaris — [product] Sun Microsystems开发的Unix操作系统
  - FreeBSD — [product] 一种类Unix的开源操作系统
  - Oracle — [product] 甲骨文公司开发的数据库管理系统
  - MySQL — [product] 一种开源的关系型数据库管理系统
  - MSSQL — [product] 微软的SQL Server数据库
  - Sybase — [product] 一种关系型数据库管理系统
  - DB2 — [product] IBM公司开发的关系型数据库管理系统
  - Informix — [product] IBM公司开发的关系型数据库管理系统
  - Apache — [product] 一种广泛使用的开源Web服务器软件
  - IIS — [product] 微软公司的Web服务器软件
  - Tomcat — [product] Apache软件基金会开发的Java Web服务器
  - FTP — [acronym] aliases=文件传输协议 文件传输协议
  - ASP — [acronym] 微软公司开发的动态网页技术
  - PHP — [acronym] 一种开源的服务器端脚本语言
  - JSP — [acronym] Java服务器页面技术
  - .NET — [product] 微软公司的软件开发框架
  - Perl — [product] 一种编程语言，常用于编写渗透测试脚本
  - Python — [product] 一种广泛使用的编程语言
  - Shell — [concept] 操作系统的命令行解释器
  - 白盒测试 — [concept] 一种渗透测试方法，测试人员拥有系统全部信息。
  - 互联网 — [concept] 全球性的计算机网络系统
  - WEB程序 — [contact] 通过Web浏览器访问的应用程序
  - Weblogic — [contact] Oracle公司的Java应用服务器

---BEGIN DOCUMENT---
## 3.1 服务范围
白山云渗透测试服务的范围主要包括了操作系统、应用系统、WEB 程序和网络设备。操作系统包括：
Windows、发行版 Linux、AIX、Solaris、FreeBSD 等主流系统。
应用系统包括：
Oracle、MySQL、MSSQL、Sybase、DB2、Informix 等主流数据库，Apache、IIS、Tomcat、Weblogic 等主流WEB 服务器，FTP、DNS 等主流应用服务器。
## WEB 程序包括：
ASP、PHP、JSP、.NET、Perl、Python、Shell 等语言编写的WEB 程序。
网络设备包括：
常见厂商的路由器、交换机等设备。
IoT 设备、工业控制系统设备、智能卡、门禁等设备
## 3.2 服务方式
目前，白山云的渗透测试服务根据测试的位置不同可以分为内部测试和外部测试； 根据测试的方法不同分为黑盒测试、白盒测试、灰盒测试三类；根据服务的周期不同分为单次服务和年度服务两种类型。
## 3.2.1 内部测试和外部测试
内部测试是指经过用户授权后，测试人员到达用户工作现场，根据用户期望测试的目标直接接入到用户的办公网络甚至业务网络中。这种测试的好处就在于免去了测试人员从外部绕过防火墙、入侵保护等安全设备的工作。一般用于检测内部威胁源和路径。
外部测试与内部测试相反，测试人员无需到达客户现场，直接从互联网访问用户的某个接入到互联网的系统并进行测试即可。这种测试往往是应用于那些关注门户站点的用户，主要用于检测外部威胁源和路径。
##  黑盒测试
黑盒测试又被称为所谓的“Zero-Knowledge Testing”，渗透者完全处于对系统一无所知的状态，通常这类型测试，最初的信息获取来自于 DNS、Web、Email 及各种公开对外的服务 。器。
##  白盒测试
白盒测试与黑箱测试恰恰相反，测试者可以通过正常渠道向被测单位取得各种资料，包括网络拓扑、员工资料甚至网站或其它程序的代码片断，也能够与单位的其它员工（销售、 程序员、管理者……）进行面对面的沟通。这类测试的目的是模拟企业内部雇员的越权操作。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
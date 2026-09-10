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

Document: 白山云渗透测试服务技术白皮书.pdf [part 15]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 社会工程攻击 — [concept] aliases=社会工程学攻击,社工攻击 利用人的心理弱点进行探测、分析和欺骗的攻击方式
  - 漏洞挖掘 — [concept] 挖掘系统漏洞的工作
  - 内部测试 — [concept] 从内部网络进行的渗透测试
  - 外部测试 — [concept] 从外部网络进行的渗透测试
  - 信息收集技术 — [concept] 渗透测试中收集目标系统信息的技术手段
  - 站点信息收集 — [concept] 收集WEB服务信息、数据库信息和站点结构的过程
  - 端口扫描技术 — [concept] 通过扫描TCP/UDP端口确定开放服务数量和类型的技术
  - 弱口令 — [concept] 强度较低、容易被猜测或破解的密码
  - 数据安全检测 — [concept] 对数据安全进行漏洞检测和分析的过程
  - 数据库漏洞扫描 — [concept] 扫描数据库以发现安全漏洞的技术
  - 敏感数据明文传输 — [concept] 未加密传输敏感数据的安全问题
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 安全意识检测 — [concept] 通过社会工程攻击方式检测信息系统管理者和用户安全意识薄弱环节的测试方法
  - 数据库信息 — [concept] 关于数据库的基本信息
  - 站点结构 — [concept] 网站页面的组织结构和链接关系
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 网络拓扑图 — [concept] 展示网络设备连接关系的图示
  - WEB服务信息 — [contact] 关于WEB服务的基本信息，如版本等
  - WEB扫描器 — [contact] 具备爬虫功能等用于扫描WEB应用的工具

---BEGIN DOCUMENT---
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
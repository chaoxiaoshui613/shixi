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

Document: 白山云渗透测试服务技术白皮书.pdf [part 16]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 漏洞挖掘 — [concept] 挖掘系统漏洞的工作
  - 溢出攻击技术 — [concept] 利用程序缓冲区溢出漏洞进行攻击的技术
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 操作系统 — [concept] 管理计算机硬件与软件资源的系统软件
  - Oracle — [product] 甲骨文公司开发的数据库管理系统
  - MySQL — [product] 一种开源的关系型数据库管理系统
  - MSSQL — [product] 微软的SQL Server数据库
  - FTP — [acronym] aliases=文件传输协议 文件传输协议
  - .NET — [product] 微软公司的软件开发框架
  - 口令猜解技术 — [concept] 对用户口令进行猜测和破解的技术
  - SMB/CIFS — [concept] 用于文件共享的网络协议
  - TELNET — [concept] 远程登录协议
  - SSH — [acronym] 安全外壳协议，用于远程登录服务器
  - TerminalService — [concept] 远程桌面服务
  - HTTPForm — [concept] HTTP表单认证方式
  - XSSWorm — [concept] 利用跨站脚本传播的蠕虫
  - WEB漏洞技术 — [contact] 针对WEB应用漏洞的挖掘和利用技术
  - Web应用 — [contact] 通过浏览器访问的应用程序类型

---BEGIN DOCUMENT---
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
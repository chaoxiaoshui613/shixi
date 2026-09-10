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

Document: 白山云渗透测试服务方案.pptx [part 17]

Known glossary terms (extract relations ONLY between these):
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 高危漏洞 — [concept] 风险等级高的漏洞
  - 中危漏洞 — [concept] 风险等级中等的漏洞
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - Apache — [product] 一种广泛使用的开源Web服务器软件
  - Shell — [concept] 操作系统的命令行解释器
  - 主机漏洞扫描 — [concept] 扫描主机设备以发现安全漏洞的技术
  - 逻辑权限 — [concept] 指因业务逻辑设计缺陷导致权限控制失效的漏洞类型
  - 敏感信息泄露 — [concept] 指系统或应用中敏感数据被未授权访问或暴露的安全漏洞类型
  - 任意文件上传 — [concept] 允许上传任意文件的安全漏洞
  - Apache反序列化 — [concept] 针对Apache组件反序列化漏洞的攻击类型
  - 垂直越权 — [concept] 指低权限用户能够访问或操作高权限功能的安全漏洞类型
  - 代码审计 — [concept] 对源代码进行安全审查以发现漏洞的过程
  - Getshell — [jargon] 获取系统命令行执行权限的攻击行为
  - 互联网 — [concept] 全球性的计算机网络系统
  - Web应用 — [contact] 通过浏览器访问的应用程序类型

---BEGIN DOCUMENT---
## **案例-某大型金融企业互联网-持续8周多种检测一同实施**
**服务内容**
• - 资产扫描排查
• - 主机漏洞扫描
• - WEB应用漏洞扫描
• - Web应用人工渗透测试
• - 报告编写
• - 复测
**项目周期：** 持续8周
**服务成果**
• - 发现漏洞**407**个，客户确认接收344个，其中高危漏洞190个，中危漏洞154个；
表格：漏洞类型 
发现漏洞数量 
其他说明 
SQL注入 
80 
测试过程中Get shell 系统5个，最高单系统漏洞产出67高7中（渗透+代码审计） 
敏感信息泄露 
35 
逻辑权限 
26 
Apache 反序列化 
6 
任意文件上传下载 
6 
…… 
……
表格1：
列包括：漏洞类型、发现漏洞数量、其他说明。
漏洞类型为SQL注入；发现漏洞数量为80；其他说明为测试过程中Get shell 系统5个，最高单系统漏洞产出67高7中（渗透+代码审计）。
漏洞类型为敏感信息泄露；发现漏洞数量为35。
漏洞类型为逻辑权限；发现漏洞数量为26。
漏洞类型为Apache 反序列化；发现漏洞数量为6。
漏洞类型为任意文件上传下载；发现漏洞数量为6。
漏洞类型为……；发现漏洞数量为……。
## **案例-某国有企业-每季度实施一次，周期性渗透**
**项目情况**
• - **测试频率：** 定期开展渗透，每季度执行一次，每次测试应用系统6-8个
• - **测试成果：** 3个季度渗透测试，共交付漏洞**89**个；单季度测试交付漏洞约**30**个；
**最近一次季度渗透交付成果展示**
• - 共发现28个漏洞
• - 其中XSS共14个、垂直越权共2个、SQL注入1个等
## **乘风破浪，安全起航**
成就不可预知的需求，防护不可预知的危险
白山云科技有限公司
Copyright © 2015-2022 Baishan. All rights reserved.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
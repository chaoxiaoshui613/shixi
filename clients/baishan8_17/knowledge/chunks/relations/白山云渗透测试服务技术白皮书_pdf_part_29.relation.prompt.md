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

Document: 白山云渗透测试服务技术白皮书.pdf [part 29]

Known glossary terms (extract relations ONLY between these):
  - .a — [concept] iOS静态库文件格式
  - OWASP — [acronym] 开放Web应用安全项目的缩写，Web安全标准组织。
  - ADS — [acronym] 抗DDoS攻击系统，提供全链路流量防御
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 漏洞挖掘 — [concept] 挖掘系统漏洞的工作
  - 安全建议 — [concept] 针对漏洞提出的安全改进建议章节
  - ASP — [acronym] 微软公司开发的动态网页技术
  - .NET — [product] 微软公司的软件开发框架
  - Perl — [product] 一种编程语言，常用于编写渗透测试脚本
  - BurpSuite — [product] 一款Web应用安全测试工具，用于拦截、扫描与测试
  - OWASPZAP — [product] 一款开源的Web应用安全扫描工具
  - Fiddler — [product] 一款HTTP调试代理工具，用于捕获与分析网络流量
  - WEB漏洞挖掘工具 — [contact] 用于发现Web应用安全漏洞的工具类别
  - WEB扫描器 — [contact] 具备爬虫功能等用于扫描WEB应用的工具
  - 白山云Web扫描器 — [contact] 白山云自研的符合OWASP标准的Web扫描工具

---BEGIN DOCUMENT---
## 5.3 WEB 漏洞挖掘工具
表格：工具名称 官方地址 BurpSuite http://portswigger.net/burp/ OWASP ZAP https://github.com/zaproxy/zaproxy/wiki/Downloads Fiddler http://www.fiddler2.com/fiddler2/ Perl http://www.perl.org/ 白山云 Web 扫描器 白山云自研OWASP 标准web 扫描器
表格1：
列包括：工具名称、官方地址。
工具名称为BurpSuite；官方地址为http://portswigger.net/burp/。
工具名称为OWASP ZAP；官方地址为https://github.com/zaproxy/zaproxy/wiki/Downloads。
工具名称为Fiddler；官方地址为http://www.fiddler2.com/fiddler2/。
工具名称为Perl；官方地址为http://www.perl.org/。
工具名称为白山云 Web 扫描器；官方地址为白山云自研OWASP 标准web 扫描器。
## 六.服务输出
通过对服务结果综合分析，统一输出《安全渗透测试报告》。内容包括安全渗透测试的测试目标、测试依据、测试结论、测试计划、漏洞名称、漏洞描述、漏洞危害、漏洞简述、测试过程、修复建议及整体安全建议等。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
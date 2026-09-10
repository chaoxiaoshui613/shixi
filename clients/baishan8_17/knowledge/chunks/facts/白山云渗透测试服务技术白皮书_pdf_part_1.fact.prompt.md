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

Document: 白山云渗透测试服务技术白皮书.pdf [part 1]

Known glossary terms (reference these as subjects):
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 操作记录 — [concept] 查看和查询Web安全加速操作日志的功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 漏洞挖掘 — [concept] 挖掘系统漏洞的工作
  - 概述 — [concept] 报告中对测试总体情况的概述章节
  - 脆弱性评估 — [concept] 评估系统脆弱性的过程，与渗透测试相区别
  - 基本概念 — [concept] 服务中涉及的基础定义和术语
  - 客户收益 — [concept] 客户从服务中获得的益处
  - 政策文件 — [concept] 与服务相关的政策文件
  - 服务范围 — [concept] 服务覆盖的边界和内容
  - 内部测试 — [concept] 从内部网络进行的渗透测试
  - 外部测试 — [concept] 从外部网络进行的渗透测试
  - 测试方式 — [concept] 测试的具体方法或手段
  - 单次服务 — [concept] 一次性提供的服务
  - 年度服务 — [concept] 按年度提供的服务
  - 渗透测试方法论 — [concept] 渗透测试的方法论体系
  - 渗透测试模型 — [concept] 描述渗透测试从五个方面进行测试的框架
  - 信息收集技术 — [concept] 渗透测试中收集目标系统信息的技术手段
  - 站点信息收集 — [concept] 收集WEB服务信息、数据库信息和站点结构的过程
  - 端口扫描技术 — [concept] 通过扫描TCP/UDP端口确定开放服务数量和类型的技术
  - 溢出攻击技术 — [concept] 利用程序缓冲区溢出漏洞进行攻击的技术
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 注入漏洞 — [concept] 服务端未校验输入导致数据执行危险操作的漏洞类型
  - 参数错误 — [concept] 程序接收客户端参数时未过滤导致的漏洞类型
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 信息收集工具 — [concept] 用于收集目标系统信息的工具类别
  - 溢出及口令破解工具 — [concept] 用于溢出攻击和口令破解的工具类别
  - 渗透测试的必要性 — [concept] 说明进行渗透测试的重要性和理由
  - 政策文件或标准 — [concept] 服务实施所依据的政策或标准
  - 单次服务和年度服务 — [concept] 按服务周期划分的服务类型
  - 时间的控制 — [concept] 对服务时间进行管理控制
  - 目标对象的选择 — [concept] 选择测试目标对象的过程
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - WEB漏洞挖掘工具 — [contact] 用于发现Web应用安全漏洞的工具类别
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
# 白山云渗透测试服务技术白皮书
A 自山ISHA技NC LOUDUD
贵州白山云科技股份有限公司
## 目录
一.服务概述 .......................................................................... 1
1.1 基本概念 ............ ...................................................... 1
1.2 渗透测试与脆弱性评估区别 ....................................................... 1
1.3 渗透测试的必要性 ............................................................... 1
1.4 客户收益 ....................................................................... 2
二.服务的实施标准或原则 .............................................................. 2
2.1 政策文件或标准 ................................................................. 2
2.2 服务原则 ....................................................................... 3
三.渗透测试服务内容 .................................................................. 5
3.1 服务范围 ............................................................... ...... 5
3.2 服务方式 .......... ................................................... 5
3.2.1 内部测试和外部测试 .........................................................
3.2.2 测试方式 ................................................................... 6
3.2.3 单次服务和年度服务 ......................................................... 6
3.3 服务流程 .............. ...................................................... 6
3.4 服务特点和优势 ........................................................
3.6 服务注意事项 .........................................................
3.6.1 时间的控制 ................................................................. 8
3.6.6 目标对象的选择 ............................................................. 9
3.6.7 操作记录 ................................................................... 9
四.渗透测试方法论 ................................................................... 10
4.1 渗透测试模型 .................................................................. 10
4.2 信息收集技术 ............
4.2.1 系统和应用信息收集 ........................................................ 11
4.2.2 站点信息收集 .............................................................. 11
4.3 端口扫描技术 .................................................................. 11
4.4 溢出攻击技术 .................................................................. 12
4.6.1 跨站脚本 .................................................................. 13
4.6.2 注入漏洞 ............................... ............. 13
4.6.3 参数错误 ...... . 13
4.6.4 信息泄露 ..... . 13
4.6.5 其他 ....... . 14
五.相关工具 .... .. 15
5.1 信息收集工具 .... .. 15
5.2 溢出及口令破解工具 .. .. 15
5.3 WEB 漏洞挖掘工具 .. .. 16
六.服务输出 ... . 16
## 目录
一.服务概述 .......................................................................... 1 
1.1 基本概念 ............ ...................................................... 1 
1.2 渗透测试与脆弱性评估区别 ....................................................... 1 
1.3 渗透测试的必要性 ............................................................... 1 
1.4 客户收益 ....................................................................... 2 
二.服务的实施标准或原则 .............................................................. 2 
2.1 政策文件或标准 ................................................................. 2 
2.2 服务原则 ....................................................................... 3 
三.渗透测试服务内容 .................................................................. 5 
3.1 服务范围 ............................................................... ...... 5 
3.2 服务方式 .......... ................................................... 5 
3.2.1 内部测试和外部测试 ......................................................... 
3.2.2 测试方式 ................................................................... 6 
3.2.3 单次服务和年度服务 ......................................................... 6 
3.3 服务流程 .............. ...................................................... 6 
3.4 服务特点和优势 ........................................................ 
3.6 服务注意事项 ......................................................... 
3.6.1 时间的控制 ................................................................. 8 
3.6.6 目标对象的选择 ............................................................. 9 
3.6.7 操作记录 ................................................................... 9 
四.渗透测试方法论 ................................................................... 10 
4.1 渗透测试模型 .................................................................. 10 
4.2 信息收集技术 ............ 
4.2.1 系统和应用信息收集 ........................................................ 11 
4.2.2 站点信息收集 .............................................................. 11 
4.3 端口扫描技术 .................................................................. 11 
4.4 溢出攻击技术 .................................................................. 12 
4.6.1 跨站脚本 .................................................................. 13 
4.6.2 注入漏洞 ............................... ............. 13 
4.6.3 参数错误 ...... . 13 
4.6.4 信息泄露 ..... . 13 
4.6.5 其他 ....... . 14 
五.相关工具 .... .. 15 
5.1 信息收集工具 .... .. 15 
5.2 溢出及口令破解工具 .. .. 15 
5.3 WEB 漏洞挖掘工具 .. .. 16 
六.服务输出 ... . 16
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
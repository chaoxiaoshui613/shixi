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

Document: 白山云渗透测试服务方案.pptx [part 6]

Known glossary terms (extract relations ONLY between these):
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 远程代码执行漏洞 — [concept] 允许攻击者在目标系统上执行任意代码的漏洞类型
  - Oracle — [product] 甲骨文公司开发的数据库管理系统
  - Apache — [product] 一种广泛使用的开源Web服务器软件
  - 弱口令 — [concept] 强度较低、容易被猜测或破解的密码
  - 不安全的配置 — [concept] 系统或应用的安全配置存在缺陷，可能被利用
  - 反序列化漏洞 — [concept] 程序在处理反序列化数据时存在的安全漏洞
  - 逻辑权限 — [concept] 指因业务逻辑设计缺陷导致权限控制失效的漏洞类型
  - CORS跨域共享设置不严 — [concept] 跨域资源共享配置过于宽松，可能导致恶意跨域请求
  - jQuery版本漏洞 — [concept] jQuery库的特定版本存在已知安全漏洞
  - Robots文件配置 — [concept] 网站robots.txt文件的配置，可能泄露敏感路径
  - 会话管理 — [concept] 对用户会话的创建、维护和销毁的管理机制
  - 会话标识未更新 — [concept] 登录后会话标识未重新生成，可能导致会话固定攻击
  - 登录信息直接写入cookie — [concept] 将登录凭证直接存储在cookie中，存在泄露风险
  - 账号可同时登陆 — [concept] 同一账号允许多个会话同时登录，可能增加安全风险
  - 未启用会话超时功能 — [concept] 系统未设置会话超时，导致会话长期有效的安全问题
  - Struts2S2-032任意代码执行 — [concept] aliases=S2-032 Struts2框架的S2-032漏洞，可导致任意代码执行
  - Struts2S2-019远程代码执行 — [concept] aliases=S2-019 Struts2框架的S2-019漏洞，可导致远程代码执行
  - 用户账户可重复 — [concept] 允许创建重复用户账户的安全问题
  - 不安全的错误提示 — [concept] 在登录等场景中单独提示账户或密码错误，泄露信息给攻击者
  - 远程代码执行 — [concept] 一种允许攻击者在目标系统上执行任意代码的攻击方式
  - 垂直越权访问 — [concept] 低权限用户访问高权限功能的安全漏洞
  - 会话固定 — [concept] 攻击者固定用户会话标识，诱使用户使用该标识登录的攻击方式
  - cookie属性安全 — [concept] cookie的安全属性（如HttpOnly、Secure）设置不当
  - 垂直越权 — [concept] 指低权限用户能够访问或操作高权限功能的安全漏洞类型
  - 互联网 — [concept] 全球性的计算机网络系统
  - Weblogic — [contact] Oracle公司的Java应用服务器
  - OracleWebLogicServer远程代码执行漏洞 — [contact] Oracle WebLogic Server存在的远程代码执行漏洞

---BEGIN DOCUMENT---
## **WEB类-渗透测试检查项**
上文：逻辑权限为用户账户可重复；垂直越权访问为中。
逻辑权限为弱口令；垂直越权访问为高。
逻辑权限为不安全的错误提示（单独提示账户、密码错误等）；垂直越权访问为中。
表格3：
列包括：不安全的配置、反序列化漏洞、中。
不安全的配置为CORS跨域共享设置不严；反序列化漏洞为中。
不安全的配置为应用程序未容错；反序列化漏洞为中。
不安全的配置为jQuery 版本漏洞；反序列化漏洞为中。
不安全的配置为Robots文件配置（互联网应用）；反序列化漏洞为中。
不安全的配置为会话管理；反序列化漏洞为会话标识未更新；中为中。
不安全的配置为登录信息直接写入cookie；反序列化漏洞为中。
不安全的配置为会话固定；反序列化漏洞为中。
不安全的配置为账号可同时登陆；反序列化漏洞为中。
不安全的配置为未启用会话超时功能；反序列化漏洞为中。
不安全的配置为cookie属性安全；反序列化漏洞为中。
不安全的配置为其他；反序列化漏洞为Apache Struts 2 S2-045远程代码执行漏洞；中为高。
不安全的配置为Struts2 S2-032任意代码执行；反序列化漏洞为高。
不安全的配置为Struts2 S2-019 远程代码执行；反序列化漏洞为高。
不安全的配置为Oracle WebLogic Server远程代码执行漏洞；反序列化漏洞为高。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
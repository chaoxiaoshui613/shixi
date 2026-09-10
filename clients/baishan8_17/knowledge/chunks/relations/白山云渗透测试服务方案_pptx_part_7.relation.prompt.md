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

Document: 白山云渗透测试服务方案.pptx [part 7]

Known glossary terms (extract relations ONLY between these):
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 证书校验 — [concept] 验证SSL证书有效性的过程
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 逆向分析 — [concept] 对程序进行反向工程分析以理解其逻辑
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - XPath注入 — [concept] 一种通过向XPath查询注入恶意代码以操纵XML数据的攻击方式
  - 注入类 — [concept] 注入攻击类漏洞的统称
  - 链接注入 — [concept] 一种通过向链接中注入恶意参数或代码的攻击方式
  - 存储型XSS — [concept] 一种将恶意脚本持久化存储在服务器端，当用户访问时执行的跨站脚本攻击
  - 反射型XSS — [concept] 一种将恶意脚本通过URL参数反射回用户浏览器的跨站脚本攻击
  - 跨站类 — [concept] 跨站脚本攻击类漏洞的统称
  - DOM型XSS — [concept] 一种通过修改页面DOM结构触发恶意脚本执行的跨站脚本攻击
  - SSRF服务器端请求伪造 — [concept] aliases=SSRF 一种利用服务器端发起恶意请求以访问内部资源的攻击方式
  - 安全通信测评 — [concept] 对通信过程安全性进行评估的测试类别
  - 不安全的HTTP协议 — [concept] 指使用未加密的HTTP协议进行通信，存在安全风险
  - 键盘键入安全性测评 — [concept] 对键盘输入过程安全性进行评估的测试类别
  - 软键盘安全 — [concept] 指软键盘输入的安全性
  - Activity组件本地拒绝服务 — [concept] 指Activity组件存在本地拒绝服务漏洞
  - Activity劫持 — [concept] 指Activity组件被恶意劫持的安全漏洞
  - Activity组件绕过 — [concept] 指Activity组件可被绕过的安全漏洞
  - 客户端运行时安全测评 — [concept] 对客户端运行时安全性进行评估的测试类别
  - ContentProvider组件本地拒绝服务 — [concept] 指Content Provider组件存在本地拒绝服务漏洞
  - Service组件本地拒绝服务 — [concept] 指Service组件存在本地拒绝服务漏洞
  - 第三方SDK安全性检测 — [concept] 对第三方SDK进行安全性检测
  - 手势密码安全 — [concept] 对手势密码的安全性评估
  - 留存的测试组件或信息 — [concept] 测试后遗留的组件或信息
  - 保留的内网地址信息 — [concept] 保留了内网地址信息
  - 手势密码复杂度 — [concept] 手势密码的复杂度要求
  - 手势密码本地信息保存 — [concept] 手势密码在本地保存的信息
  - xml注入 — [concept] 一种通过向XML解析器注入恶意内容以操纵XML文档的攻击方式
  - 命令注入 — [concept] 一种通过向系统命令执行函数注入恶意命令的攻击方式
  - 远程代码执行 — [concept] 一种允许攻击者在目标系统上执行任意代码的攻击方式
  - CSRF跨站 — [concept] aliases=CSRF,跨站请求伪造 一种诱导用户在已认证状态下执行非预期操作的攻击方式
  - APP类-渗透测试检查项 — [concept] 针对移动应用APP的渗透测试检查项目
  - CAS — [acronym] 中央认证服务，用于单点登录

---BEGIN DOCUMENT---
## **APP类-渗透测试检查项**
针对APP专属特性提供全方位渗透
表格：安全通信测评 
不安全的HTTP协议 
高 
服务端证书校验 
中 
键盘键入安全性测评 
软键盘安全 
中 
客户端运行时安全测评 
Activity组件本地拒绝服务 
中 
Activity劫持 
高 
Activity组件绕过 
中 
Broadcast Receiver组件本地拒绝服务 
中 
Content Provider组件本地拒绝服务 
中 
Service组件本地拒绝服务 
中 
本地数据文件存储安全 
高 
调试信息是否关闭 
中 
客户端安全防护测评 
应用完整性校验 
中 
逆向分析 
中 
二次打包 
中 
代码安全测评 
允许任意备份检测 
中 
硬编码的加密秘钥检测 
高 
第三方SDK安全性检测 
中 
留存的测试组件或信息 
中 
保留的内网地址信息 
中 
手势密码安全 
手势密码复杂度 
中 
手势密码修改和取消 
中 
手势密码本地信息保存 
高 
注入类 
SQL注入 
高 
xml注入 
高 
命令注入 
高 
Xpath注入 
高 
链接注入 
高 
远程代码执行 
高 
跨站类 
存储型XSS 
高 
反射型XSS 
中 
DOM型XSS 
中 
CSRF跨站 
中 
SSRF服务器端请求伪造 
中
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
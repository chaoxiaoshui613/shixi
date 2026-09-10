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

Document: 白山云渗透测试服务技术白皮书.pdf [part 19]

Known glossary terms (extract relations ONLY between these):
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 证书校验 — [concept] 验证SSL证书有效性的过程
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 远程代码执行漏洞 — [concept] 允许攻击者在目标系统上执行任意代码的漏洞类型
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - Oracle — [product] 甲骨文公司开发的数据库管理系统
  - 弱口令 — [concept] 强度较低、容易被猜测或破解的密码
  - 敏感信息未模糊化 — [concept] 指敏感信息在输出时未进行脱敏处理的安全问题
  - 后台管理界面外网暴露 — [concept] 后台管理界面可直接从外网访问，增加被攻击风险
  - js文件敏感信息泄露 — [concept] 指JavaScript文件中包含敏感信息的安全问题
  - 验证码返回到前端 — [concept] 指验证码值被返回到前端的安全问题
  - 安全通信测评 — [concept] 对通信过程安全性进行评估的测试类别
  - 不安全的HTTP协议 — [concept] 指使用未加密的HTTP协议进行通信，存在安全风险
  - 敏感信息泄露 — [concept] 指系统或应用中敏感数据被未授权访问或暴露的安全漏洞类型
  - 短信轰炸 — [concept] 利用短信接口漏洞向目标手机发送大量垃圾短信的攻击方式
  - 短信验证码重复利用 — [concept] 指同一短信验证码可被多次使用的安全漏洞
  - 键盘键入安全性测评 — [concept] 对键盘输入过程安全性进行评估的测试类别
  - 软键盘安全 — [concept] 指软键盘输入的安全性
  - 短信验证码未绑定 — [concept] 指短信验证码未与特定用户或会话绑定的安全漏洞
  - Activity组件本地拒绝服务 — [concept] 指Activity组件存在本地拒绝服务漏洞
  - Activity劫持 — [concept] 指Activity组件被恶意劫持的安全漏洞
  - 密码不应返回前端 — [concept] 密码等敏感数据不应返回给前端，否则存在泄露风险
  - 短信验证码可爆破 — [concept] 指短信验证码可被暴力破解的安全漏洞
  - Activity组件绕过 — [concept] 指Activity组件可被绕过的安全漏洞
  - 内部IP地址泄露 — [concept] 内部网络IP地址被泄露，可能暴露网络结构
  - 登录认证可被绕过 — [concept] 登录认证机制存在缺陷，可被攻击者绕过
  - 会话令牌不应写入URL — [concept] 会话令牌不应写入URL的漏洞
  - 不安全的错误提示 — [concept] 在登录等场景中单独提示账户或密码错误，泄露信息给攻击者
  - 远程代码执行 — [concept] 一种允许攻击者在目标系统上执行任意代码的攻击方式
  - CAS — [acronym] 中央认证服务，用于单点登录
  - 互联网协议地址 — [concept] aliases=IP地址 用于标识网络设备的地址
  - Weblogic — [contact] Oracle公司的Java应用服务器
  - OracleWebLogicServer远程代码执行漏洞 — [contact] Oracle WebLogic Server存在的远程代码执行漏洞

---BEGIN DOCUMENT---
## 4.6.5 其他
上文：中 Oracle WebLogic Server远程代码执行漏洞 高 输 会话令牌不应写入URL 中 弱口令 不安全的错误提示（单独提示账户、密码错误等） 中
表格：安全通信测评 不安全的HTTP协议 高中 敏感信息泄露 高 短信轰炸 高 服务端证书校验 敏感信息未模糊化 高 短信验证码重复利用 高 键盘键入安全性测评 软键盘安全 中 后台管理界面外网暴露 中 短信验证码未绑定 高 Activity组件本地拒绝服务 中 js文件敏感信息泄露 中 验证码返回到前端（短信、图形验证码值） 高 Activity劫持 高 密码不应返回前端 中 短信验证码可爆破 高 Activity组件绕过 中 内部IP地址泄露 中 登录认证可被绕过 高 Broadcast Receiver组件本地拒绝服务 中 WEB.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
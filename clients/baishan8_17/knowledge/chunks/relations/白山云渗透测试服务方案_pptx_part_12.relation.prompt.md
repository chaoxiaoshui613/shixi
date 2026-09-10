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

Document: 白山云渗透测试服务方案.pptx [part 12]

Known glossary terms (extract relations ONLY between these):
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 暴力破解 — [concept] 通过尝试大量口令组合来破解用户凭证的攻击方式
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 弱口令 — [concept] 强度较低、容易被猜测或破解的密码
  - 不安全的配置 — [concept] 系统或应用的安全配置存在缺陷，可能被利用
  - 反序列化漏洞 — [concept] 程序在处理反序列化数据时存在的安全漏洞
  - CORS跨域共享设置不严 — [concept] 跨域资源共享配置过于宽松，可能导致恶意跨域请求
  - jQuery版本漏洞 — [concept] jQuery库的特定版本存在已知安全漏洞
  - Robots文件配置 — [concept] 网站robots.txt文件的配置，可能泄露敏感路径
  - SSRF服务器端请求伪造 — [concept] aliases=SSRF 一种利用服务器端发起恶意请求以访问内部资源的攻击方式
  - 会话管理 — [concept] 对用户会话的创建、维护和销毁的管理机制
  - 会话标识未更新 — [concept] 登录后会话标识未重新生成，可能导致会话固定攻击
  - 登录信息直接写入cookie — [concept] 将登录凭证直接存储在cookie中，存在泄露风险
  - 验证码返回到前端 — [concept] 指验证码值被返回到前端的安全问题
  - 安全通信测评 — [concept] 对通信过程安全性进行评估的测试类别
  - 不安全的HTTP协议 — [concept] 指使用未加密的HTTP协议进行通信，存在安全风险
  - 短信轰炸 — [concept] 利用短信接口漏洞向目标手机发送大量垃圾短信的攻击方式
  - 短信验证码重复利用 — [concept] 指同一短信验证码可被多次使用的安全漏洞
  - 短信验证码未绑定 — [concept] 指短信验证码未与特定用户或会话绑定的安全漏洞
  - 短信验证码可爆破 — [concept] 指短信验证码可被暴力破解的安全漏洞
  - 登录认证可被绕过 — [concept] 登录认证机制存在缺陷，可被攻击者绕过
  - 短信内容可控 — [concept] 指短信内容可被攻击者控制的安全漏洞
  - 前端可读的验证码机制 — [concept] 验证码机制在前端可被读取，存在安全风险
  - 账号可同时登陆 — [concept] 同一账号允许多个会话同时登录，可能增加安全风险
  - 未启用会话超时功能 — [concept] 系统未设置会话超时，导致会话长期有效的安全问题
  - 验证码长度可控 — [concept] 验证码长度可被控制，降低安全性
  - 安全功能设计不健全 — [concept] 安全功能设计存在缺陷，不够完善
  - 无图形验证码功能 — [concept] 系统缺少图形验证码功能，存在安全风险
  - 验证码机制过于简单 — [concept] 验证码机制设计简单，容易被破解
  - 前端可控的验证码生成机制 — [concept] 验证码生成机制在前端可控，存在安全风险
  - 验证码机制可以被绕过 — [concept] 验证码机制存在缺陷，可被攻击者绕过
  - 验证码可重复利用 — [concept] 验证码可被重复使用，降低安全性
  - 更改密码时不需要输入原密码 — [concept] 修改密码时无需验证原密码的安全问题
  - 用户凭证暴力破解 — [concept] 通过暴力尝试破解用户凭证的攻击方式
  - 单因素认证 — [concept] 仅依赖一种认证因素（如密码）的身份验证方式
  - 用户账户可重复 — [concept] 允许创建重复用户账户的安全问题
  - 不安全的错误提示 — [concept] 在登录等场景中单独提示账户或密码错误，泄露信息给攻击者
  - CSRF跨站 — [concept] aliases=CSRF,跨站请求伪造 一种诱导用户在已认证状态下执行非预期操作的攻击方式
  - 会话固定 — [concept] 攻击者固定用户会话标识，诱使用户使用该标识登录的攻击方式
  - cookie属性安全 — [concept] cookie的安全属性（如HttpOnly、Secure）设置不当
  - APP类-渗透测试检查项 — [concept] 针对移动应用APP的渗透测试检查项目
  - 互联网 — [concept] 全球性的计算机网络系统
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - 邮件验证码安全 — [contact] 指邮件验证码的安全性

---BEGIN DOCUMENT---
## **APP类-渗透测试检查项**
上文：型XSS；不安全的HTTP协议为中。
安全通信测评为CSRF跨站；不安全的HTTP协议为中。
安全通信测评为SSRF服务器端请求伪造；不安全的HTTP协议为中。
表格2：
列包括：安全功能设计不健全、短信轰炸、高。
安全功能设计不健全为短信验证码重复利用；短信轰炸为高。
安全功能设计不健全为短信验证码未绑定；短信轰炸为高。
安全功能设计不健全为验证码返回到前端（短信、图形验证码值）；短信轰炸为高。
安全功能设计不健全为短信验证码可爆破；短信轰炸为高。
安全功能设计不健全为登录认证可被绕过；短信轰炸为高。
安全功能设计不健全为短信内容可控；短信轰炸为中。
安全功能设计不健全为邮件验证码安全；短信轰炸为中。
安全功能设计不健全为前端可读的验证码机制；短信轰炸为中。
安全功能设计不健全为验证码可识别；短信轰炸为中。
安全功能设计不健全为验证码长度可控；短信轰炸为中。
安全功能设计不健全为无图形验证码功能（登录注册页面、短信及邮箱认证页面、限时抢购类等）；短信轰炸为中。
安全功能设计不健全为验证码机制过于简单；短信轰炸为中。
安全功能设计不健全为前端可控的验证码生成机制；短信轰炸为中。
安全功能设计不健全为验证码机制可以被绕过；短信轰炸为中。
安全功能设计不健全为验证码可重复利用；短信轰炸为中。
安全功能设计不健全为更改密码时不需要输入原密码；短信轰炸为中。
安全功能设计不健全为用户凭证暴力破解；短信轰炸为中。
安全功能设计不健全为单因素认证；短信轰炸为中。
安全功能设计不健全为用户账户可重复；短信轰炸为中。
安全功能设计不健全为弱口令；短信轰炸为高。
安全功能设计不健全为不安全的错误提示（单独提示账户、密码错误等）；短信轰炸为中。
安全功能设计不健全为不安全的配置；短信轰炸为反序列化漏洞；高为中。
安全功能设计不健全为CORS跨域共享设置不严；短信轰炸为中。
安全功能设计不健全为应用程序未容错；短信轰炸为中。
安全功能设计不健全为jQuery 版本漏洞；短信轰炸为中。
安全功能设计不健全为Robots文件配置（互联网应用）；短信轰炸为中。
安全功能设计不健全为会话管理；短信轰炸为会话标识未更新；高为中。
安全功能设计不健全为登录信息直接写入cookie；短信轰炸为中。
安全功能设计不健全为会话固定；短信轰炸为中。
安全功能设计不健全为账号可同时登陆；短信轰炸为中。
安全功能设计不健全为未启用会话超时功能；短信轰炸为中。
安全功能设计不健全为cookie属性安全；短信轰炸为中。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
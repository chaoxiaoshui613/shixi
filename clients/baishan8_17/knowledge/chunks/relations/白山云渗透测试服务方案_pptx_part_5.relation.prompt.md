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

Document: 白山云渗透测试服务方案.pptx [part 5]

Known glossary terms (extract relations ONLY between these):
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 暴力破解 — [concept] 通过尝试大量口令组合来破解用户凭证的攻击方式
  - 弱口令 — [concept] 强度较低、容易被猜测或破解的密码
  - 注入类 — [concept] 注入攻击类漏洞的统称
  - 逻辑权限 — [concept] 指因业务逻辑设计缺陷导致权限控制失效的漏洞类型
  - 用户密码重置漏洞 — [concept] 用户密码重置流程中的安全漏洞
  - 重放漏洞 — [concept] 认证或交易数据被重放攻击的漏洞
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - 互联网接口无校验访问 — [concept] 互联网接口缺乏访问校验的漏洞
  - 未验证的URL跳转 — [concept] 未经验证的URL重定向漏洞
  - 验证码返回到前端 — [concept] 指验证码值被返回到前端的安全问题
  - 短信轰炸 — [concept] 利用短信接口漏洞向目标手机发送大量垃圾短信的攻击方式
  - 短信验证码重复利用 — [concept] 指同一短信验证码可被多次使用的安全漏洞
  - 短信验证码未绑定 — [concept] 指短信验证码未与特定用户或会话绑定的安全漏洞
  - 短信验证码可爆破 — [concept] 指短信验证码可被暴力破解的安全漏洞
  - 登录认证可被绕过 — [concept] 登录认证机制存在缺陷，可被攻击者绕过
  - 短信内容可控 — [concept] 指短信内容可被攻击者控制的安全漏洞
  - 前端可读的验证码机制 — [concept] 验证码机制在前端可被读取，存在安全风险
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
  - 会话令牌不应写入URL — [concept] 会话令牌不应写入URL的漏洞
  - 登录信息不应写入URL — [concept] 登录信息不应写入URL的漏洞
  - 不安全的错误提示 — [concept] 在登录等场景中单独提示账户或密码错误，泄露信息给攻击者
  - 脆弱的加密方式 — [concept] 脆弱的加密方式漏洞
  - 垂直越权访问 — [concept] 低权限用户访问高权限功能的安全漏洞
  - 水平越权访问 — [concept] 同级别用户访问其他用户资源的漏洞
  - 未授权访问 — [concept] 未经认证即可访问受保护资源的漏洞
  - 支付漏洞 — [concept] 支付流程中的安全漏洞
  - 内网接口无校验访问 — [concept] 内网接口无校验访问漏洞
  - 垂直越权 — [concept] 指低权限用户能够访问或操作高权限功能的安全漏洞类型
  - 互联网 — [concept] 全球性的计算机网络系统
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - 邮件验证码安全 — [contact] 指邮件验证码的安全性

---BEGIN DOCUMENT---
## **WEB类-渗透测试检查项**
上文：；SQL注入为中。
注入类为会话令牌不应写入URL；SQL注入为中。
注入类为登录信息不应写入URL；SQL注入为中。
注入类为脆弱的加密方式；SQL注入为中。
表格2：
列包括：逻辑权限、垂直越权访问、高。
逻辑权限为水平越权访问；垂直越权访问为高。
逻辑权限为未授权访问；垂直越权访问为高。
逻辑权限为用户密码重置漏洞；垂直越权访问为高。
逻辑权限为支付漏洞；垂直越权访问为高。
逻辑权限为重放漏洞（认证、交易数据）；垂直越权访问为高。
逻辑权限为防篡改（对影响价格、会员积分等交易场景的数字参数信息进行效验，保证传输过程不被篡改）；垂直越权访问为高。
逻辑权限为内网接口无校验访问；垂直越权访问为中。
逻辑权限为互联网接口无校验访问；垂直越权访问为中。
逻辑权限为未验证的URL跳转；垂直越权访问为中。
逻辑权限为安全功能设计不健全；垂直越权访问为短信轰炸；高为高。
逻辑权限为短信验证码重复利用；垂直越权访问为高。
逻辑权限为短信验证码未绑定；垂直越权访问为高。
逻辑权限为验证码返回到前端（短信、图形验证码值）；垂直越权访问为高。
逻辑权限为短信验证码可爆破；垂直越权访问为高。
逻辑权限为登录认证可被绕过；垂直越权访问为高。
逻辑权限为短信内容可控；垂直越权访问为中。
逻辑权限为邮件验证码安全；垂直越权访问为中。
逻辑权限为前端可读的验证码机制；垂直越权访问为中。
逻辑权限为验证码可识别；垂直越权访问为中。
逻辑权限为验证码长度可控；垂直越权访问为中。
逻辑权限为无图形验证码功能（登录注册页面、短信及邮箱认证页面、限时抢购类等）；垂直越权访问为中。
逻辑权限为验证码机制过于简单；垂直越权访问为中。
逻辑权限为前端可控的验证码生成机制；垂直越权访问为中。
逻辑权限为验证码机制可以被绕过；垂直越权访问为中。
逻辑权限为验证码可重复利用；垂直越权访问为中。
逻辑权限为更改密码时不需要输入原密码；垂直越权访问为中。
逻辑权限为用户凭证暴力破解；垂直越权访问为中。
逻辑权限为单因素认证；垂直越权访问为中。
逻辑权限为用户账户可重复；垂直越权访问为中。
逻辑权限为弱口令；垂直越权访问为高。
逻辑权限为不安全的错误提示（单独提示账户、密码错误等）；垂直越权访问为中。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
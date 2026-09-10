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

Document: 白山云渗透测试服务方案.pptx [part 3]

Known glossary terms (extract relations ONLY between these):
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 暴力破解 — [concept] 通过尝试大量口令组合来破解用户凭证的攻击方式
  - 高防 — [jargon] 高防IP或高防服务
  - 远程代码执行漏洞 — [concept] 允许攻击者在目标系统上执行任意代码的漏洞类型
  - Oracle — [product] 甲骨文公司开发的数据库管理系统
  - Apache — [product] 一种广泛使用的开源Web服务器软件
  - 弱口令 — [concept] 强度较低、容易被猜测或破解的密码
  - 不安全的配置 — [concept] 系统或应用的安全配置存在缺陷，可能被利用
  - 反序列化漏洞 — [concept] 程序在处理反序列化数据时存在的安全漏洞
  - 逻辑权限 — [concept] 指因业务逻辑设计缺陷导致权限控制失效的漏洞类型
  - 用户密码重置漏洞 — [concept] 用户密码重置流程中的安全漏洞
  - CORS跨域共享设置不严 — [concept] 跨域资源共享配置过于宽松，可能导致恶意跨域请求
  - 重放漏洞 — [concept] 认证或交易数据被重放攻击的漏洞
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - jQuery版本漏洞 — [concept] jQuery库的特定版本存在已知安全漏洞
  - Robots文件配置 — [concept] 网站robots.txt文件的配置，可能泄露敏感路径
  - 互联网接口无校验访问 — [concept] 互联网接口缺乏访问校验的漏洞
  - 未验证的URL跳转 — [concept] 未经验证的URL重定向漏洞
  - 会话管理 — [concept] 对用户会话的创建、维护和销毁的管理机制
  - 会话标识未更新 — [concept] 登录后会话标识未重新生成，可能导致会话固定攻击
  - 登录信息直接写入cookie — [concept] 将登录凭证直接存储在cookie中，存在泄露风险
  - 验证码返回到前端 — [concept] 指验证码值被返回到前端的安全问题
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
  - Struts2S2-032任意代码执行 — [concept] aliases=S2-032 Struts2框架的S2-032漏洞，可导致任意代码执行
  - 验证码机制可以被绕过 — [concept] 验证码机制存在缺陷，可被攻击者绕过
  - 验证码可重复利用 — [concept] 验证码可被重复使用，降低安全性
  - Struts2S2-019远程代码执行 — [concept] aliases=S2-019 Struts2框架的S2-019漏洞，可导致远程代码执行
  - 更改密码时不需要输入原密码 — [concept] 修改密码时无需验证原密码的安全问题
  - 用户凭证暴力破解 — [concept] 通过暴力尝试破解用户凭证的攻击方式
  - 敏感信息明文传输 — [concept] 敏感信息以明文形式传输
  - 单因素认证 — [concept] 仅依赖一种认证因素（如密码）的身份验证方式
  - 敏感数据GET传输 — [concept] 敏感数据通过GET方法传输
  - 用户账户可重复 — [concept] 允许创建重复用户账户的安全问题
  - 会话令牌不应写入URL — [concept] 会话令牌不应写入URL的漏洞
  - 登录信息不应写入URL — [concept] 登录信息不应写入URL的漏洞
  - 不安全的错误提示 — [concept] 在登录等场景中单独提示账户或密码错误，泄露信息给攻击者
  - 脆弱的加密方式 — [concept] 脆弱的加密方式漏洞
  - 远程代码执行 — [concept] 一种允许攻击者在目标系统上执行任意代码的攻击方式
  - 垂直越权访问 — [concept] 低权限用户访问高权限功能的安全漏洞
  - 水平越权访问 — [concept] 同级别用户访问其他用户资源的漏洞
  - 未授权访问 — [concept] 未经认证即可访问受保护资源的漏洞
  - 支付漏洞 — [concept] 支付流程中的安全漏洞
  - 会话固定 — [concept] 攻击者固定用户会话标识，诱使用户使用该标识登录的攻击方式
  - cookie属性安全 — [concept] cookie的安全属性（如HttpOnly、Secure）设置不当
  - 内网接口无校验访问 — [concept] 内网接口无校验访问漏洞
  - 垂直越权 — [concept] 指低权限用户能够访问或操作高权限功能的安全漏洞类型
  - 互联网 — [concept] 全球性的计算机网络系统
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - Weblogic — [contact] Oracle公司的Java应用服务器
  - 邮件验证码安全 — [contact] 指邮件验证码的安全性
  - OracleWebLogicServer远程代码执行漏洞 — [contact] Oracle WebLogic Server存在的远程代码执行漏洞

---BEGIN DOCUMENT---
## **WEB类-渗透测试检查项**
上文：HTTP方法 
中 
敏感信息明文传输 
高 
敏感数据GET传输 
中 
会话令牌不应写入URL 
中 
登录信息不应写入URL 
中 
脆弱的加密方式 
中
表格：逻辑权限 
垂直越权访问 
高 
水平越权访问 
高 
未授权访问 
高 
用户密码重置漏洞 
高 
支付漏洞 
高 
重放漏洞（认证、交易数据） 
高 
防篡改（对影响价格、会员积分等交易场景的数字参数信息进行效验，保证传输过程不被篡改） 
高 
内网接口无校验访问 
中 
互联网接口无校验访问 
中 
未验证的URL跳转 
中 
安全功能设计不健全 
短信轰炸 
高 
短信验证码重复利用 
高 
短信验证码未绑定 
高 
验证码返回到前端（短信、图形验证码值） 
高 
短信验证码可爆破 
高 
登录认证可被绕过 
高 
短信内容可控 
中 
邮件验证码安全 
中 
前端可读的验证码机制 
中 
验证码可识别 
中 
验证码长度可控 
中 
无图形验证码功能（登录注册页面、短信及邮箱认证页面、限时抢购类等） 
中 
验证码机制过于简单 
中 
前端可控的验证码生成机制 
中 
验证码机制可以被绕过 
中 
验证码可重复利用 
中 
更改密码时不需要输入原密码 
中 
用户凭证暴力破解 
中 
单因素认证 
中 
用户账户可重复 
中 
弱口令 
高 
不安全的错误提示（单独提示账户、密码错误等） 
中
表格：不安全的配置 
反序列化漏洞 
中 
CORS跨域共享设置不严 
中 
应用程序未容错 
中 
jQuery 版本漏洞 
中 
Robots文件配置（互联网应用） 
中 
会话管理 
会话标识未更新 
中 
登录信息直接写入cookie 
中 
会话固定 
中 
账号可同时登陆 
中 
未启用会话超时功能 
中 
cookie属性安全 
中 
其他 
Apache Struts 2 S2-045远程代码执行漏洞 
高 
Struts2 S2-032任意代码执行 
高 
Struts2 S2-019 远程代码执行 
高 
Oracle WebLogic Server远程代码执行漏洞 
高
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
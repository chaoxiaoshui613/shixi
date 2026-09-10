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

Document: 白山云渗透测试服务技术白皮书.pdf [part 25]

Known glossary terms (extract relations ONLY between these):
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 暴力破解 — [concept] 通过尝试大量口令组合来破解用户凭证的攻击方式
  - 逆向分析 — [concept] 对程序进行反向工程分析以理解其逻辑
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 弱口令 — [concept] 强度较低、容易被猜测或破解的密码
  - XPath注入 — [concept] 一种通过向XPath查询注入恶意代码以操纵XML数据的攻击方式
  - 不安全的配置 — [concept] 系统或应用的安全配置存在缺陷，可能被利用
  - 反序列化漏洞 — [concept] 程序在处理反序列化数据时存在的安全漏洞
  - 注入类 — [concept] 注入攻击类漏洞的统称
  - CORS跨域共享设置不严 — [concept] 跨域资源共享配置过于宽松，可能导致恶意跨域请求
  - 安全通信测评 — [concept] 对通信过程安全性进行评估的测试类别
  - 不安全的HTTP协议 — [concept] 指使用未加密的HTTP协议进行通信，存在安全风险
  - 敏感信息泄露 — [concept] 指系统或应用中敏感数据被未授权访问或暴露的安全漏洞类型
  - 短信轰炸 — [concept] 利用短信接口漏洞向目标手机发送大量垃圾短信的攻击方式
  - 目录遍历 — [concept] 一种通过遍历目录路径访问未授权目录的攻击方式
  - 验证码机制过于简单 — [concept] 验证码机制设计简单，容易被破解
  - 前端可控的验证码生成机制 — [concept] 验证码生成机制在前端可控，存在安全风险
  - 任意文件上传 — [concept] 允许上传任意文件的安全漏洞
  - 验证码机制可以被绕过 — [concept] 验证码机制存在缺陷，可被攻击者绕过
  - 验证码可重复利用 — [concept] 验证码可被重复使用，降低安全性
  - 第三方SDK安全性检测 — [concept] 对第三方SDK进行安全性检测
  - 任意文件删除 — [concept] 指允许攻击者删除任意文件的安全漏洞
  - 手势密码安全 — [concept] 对手势密码的安全性评估
  - 留存的测试组件或信息 — [concept] 测试后遗留的组件或信息
  - 启用不安全的HTTP方法 — [concept] 启用不安全的HTTP方法漏洞
  - 更改密码时不需要输入原密码 — [concept] 修改密码时无需验证原密码的安全问题
  - 保留的内网地址信息 — [concept] 保留了内网地址信息
  - 用户凭证暴力破解 — [concept] 通过暴力尝试破解用户凭证的攻击方式
  - 手势密码复杂度 — [concept] 手势密码的复杂度要求
  - 敏感信息明文传输 — [concept] 敏感信息以明文形式传输
  - 单因素认证 — [concept] 仅依赖一种认证因素（如密码）的身份验证方式
  - 敏感数据GET传输 — [concept] 敏感数据通过GET方法传输
  - 不安全的数据传输 — [concept] 指数据传输过程中未采取安全措施的安全问题
  - 用户账户可重复 — [concept] 允许创建重复用户账户的安全问题
  - 手势密码本地信息保存 — [concept] 手势密码在本地保存的信息
  - 会话令牌不应写入URL — [concept] 会话令牌不应写入URL的漏洞
  - 登录信息不应写入URL — [concept] 登录信息不应写入URL的漏洞
  - 不安全的错误提示 — [concept] 在登录等场景中单独提示账户或密码错误，泄露信息给攻击者
  - xml注入 — [concept] 一种通过向XML解析器注入恶意内容以操纵XML文档的攻击方式
  - 脆弱的加密方式 — [concept] 脆弱的加密方式漏洞
  - 命令注入 — [concept] 一种通过向系统命令执行函数注入恶意命令的攻击方式
  - 垂直越权访问 — [concept] 低权限用户访问高权限功能的安全漏洞
  - 水平越权访问 — [concept] 同级别用户访问其他用户资源的漏洞
  - 未授权访问 — [concept] 未经认证即可访问受保护资源的漏洞
  - 垂直越权 — [concept] 指低权限用户能够访问或操作高权限功能的安全漏洞类型
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com

---BEGIN DOCUMENT---
## 4.6.5 其他
上文：（登录注册页面、短信及。
安全通信测评为逆向分析；不安全的HTTP协议为中；高中为目录遍历；第4列为中 中；敏感信息泄露为邮箱认证页面、限时抢购类等）；高为中。
安全通信测评为客户端安全防护测评 代码安全测评；不安全的HTTP协议为二次打包；高中为中；第4列为服务器路径泄露；高为验证码机制过于简单；高为中。
安全通信测评为允许任意备份检测；不安全的HTTP协议为中；高中为任意文件上传；敏感信息泄露为前端可控的验证码生成机制；短信轰炸为中。
安全通信测评为硬编码的加密秘钥检测；不安全的HTTP协议为高；高中为任意文件上传/下载 任意文件下载/读取；敏感信息泄露为验证码机制可以被绕过；短信轰炸为中。
安全通信测评为第三方SDK安全性检测；不安全的HTTP协议为中；高中为漏洞 任意文件删除；高为验证码可重复利用；短信轰炸为中。
安全通信测评为手势密码安全；不安全的HTTP协议为留存的测试组件或信息；高中为中；第4列为启用不安全的HTTP方法；敏感信息泄露为高高高 中；高为更改密码时不需要输入原密码；高为中。
安全通信测评为保留的内网地址信息；不安全的HTTP协议为中；敏感信息泄露为用户凭证暴力破解；短信轰炸为中。
安全通信测评为手势密码复杂度；不安全的HTTP协议为中；高中为敏感信息明文传输；第4列为高 中；敏感信息泄露为单因素认证；短信轰炸为中。
安全通信测评为手势密码修改和取消；不安全的HTTP协议为中；高中为敏感数据GET传输 不安全的数据传输；高为用户账户可重复；短信轰炸为中。
安全通信测评为注入类；不安全的HTTP协议为手势密码本地信息保存；高中为高；第4列为会话令牌不应写入URL；敏感信息泄露为中 中；高为弱口令；高为高。
安全通信测评为SQL注入；不安全的HTTP协议为高；高中为登录信息不应写入URL；第4列为中；高为不安全的错误提示（单独提示账户、密码错。
安全通信测评为xml注入；高中为脆弱的加密方式；第4列为高；敏感信息泄露为误等）；短信轰炸为中。
安全通信测评为命令注入；不安全的HTTP协议为高；高中为垂直越权访问 水平越权访问；高为反序列化漏洞；短信轰炸为中。
不安全的HTTP协议为Xpath注入；高中为高；第4列为未授权访问；敏感信息泄露为高高高高高；高为CORS跨域共享设置不严 应用程序未容错；高为中。
不安全的HTTP协议为高；敏感信息泄露为不安全的配置；短信轰炸为中。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
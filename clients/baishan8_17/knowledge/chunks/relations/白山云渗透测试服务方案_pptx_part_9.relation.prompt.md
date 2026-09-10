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

Document: 白山云渗透测试服务方案.pptx [part 9]

Known glossary terms (extract relations ONLY between these):
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 高防 — [jargon] 高防IP或高防服务
  - 远程代码执行漏洞 — [concept] 允许攻击者在目标系统上执行任意代码的漏洞类型
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - Oracle — [product] 甲骨文公司开发的数据库管理系统
  - Tomcat — [product] Apache软件基金会开发的Java Web服务器
  - 逻辑权限 — [concept] 指因业务逻辑设计缺陷导致权限控制失效的漏洞类型
  - 用户密码重置漏洞 — [concept] 用户密码重置流程中的安全漏洞
  - 重放漏洞 — [concept] 认证或交易数据被重放攻击的漏洞
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - 互联网接口无校验访问 — [concept] 互联网接口缺乏访问校验的漏洞
  - 未验证的URL跳转 — [concept] 未经验证的URL重定向漏洞
  - 敏感信息未模糊化 — [concept] 指敏感信息在输出时未进行脱敏处理的安全问题
  - 后台管理界面外网暴露 — [concept] 后台管理界面可直接从外网访问，增加被攻击风险
  - js文件敏感信息泄露 — [concept] 指JavaScript文件中包含敏感信息的安全问题
  - 敏感信息泄露 — [concept] 指系统或应用中敏感数据被未授权访问或暴露的安全漏洞类型
  - 密码不应返回前端 — [concept] 密码等敏感数据不应返回给前端，否则存在泄露风险
  - 内部IP地址泄露 — [concept] 内部网络IP地址被泄露，可能暴露网络结构
  - 中间件信息泄露 — [concept] 指中间件版本等敏感信息被暴露的安全问题
  - TOMCAT示例文件未删除 — [concept] Tomcat服务器自带的示例文件未删除，可能泄露信息
  - 备份文件泄露 — [concept] 指备份文件被未授权访问的安全问题
  - 目录遍历 — [concept] 一种通过遍历目录路径访问未授权目录的攻击方式
  - Struts2S2-032任意代码执行 — [concept] aliases=S2-032 Struts2框架的S2-032漏洞，可导致任意代码执行
  - 任意文件上传 — [concept] 允许上传任意文件的安全漏洞
  - Struts2S2-019远程代码执行 — [concept] aliases=S2-019 Struts2框架的S2-019漏洞，可导致远程代码执行
  - 任意文件删除 — [concept] 指允许攻击者删除任意文件的安全漏洞
  - 启用不安全的HTTP方法 — [concept] 启用不安全的HTTP方法漏洞
  - 敏感信息明文传输 — [concept] 敏感信息以明文形式传输
  - 敏感数据GET传输 — [concept] 敏感数据通过GET方法传输
  - 不安全的数据传输 — [concept] 指数据传输过程中未采取安全措施的安全问题
  - 会话令牌不应写入URL — [concept] 会话令牌不应写入URL的漏洞
  - 登录信息不应写入URL — [concept] 登录信息不应写入URL的漏洞
  - 脆弱的加密方式 — [concept] 脆弱的加密方式漏洞
  - 远程代码执行 — [concept] 一种允许攻击者在目标系统上执行任意代码的攻击方式
  - 垂直越权访问 — [concept] 低权限用户访问高权限功能的安全漏洞
  - 水平越权访问 — [concept] 同级别用户访问其他用户资源的漏洞
  - 未授权访问 — [concept] 未经认证即可访问受保护资源的漏洞
  - 支付漏洞 — [concept] 支付流程中的安全漏洞
  - 安装文件未删除 — [concept] 指安装文件未删除的安全问题
  - 文件遍历 — [concept] 一种通过遍历文件系统路径访问未授权文件的攻击方式
  - APP类-渗透测试检查项 — [concept] 针对移动应用APP的渗透测试检查项目
  - 内网接口无校验访问 — [concept] 内网接口无校验访问漏洞
  - 垂直越权 — [concept] 指低权限用户能够访问或操作高权限功能的安全漏洞类型
  - 互联网协议地址 — [concept] aliases=IP地址 用于标识网络设备的地址
  - 互联网 — [concept] 全球性的计算机网络系统
  - Weblogic — [contact] Oracle公司的Java应用服务器
  - WEB.XML配置文件泄露 — [contact] 指Web应用的WEB.XML配置文件被未授权访问的安全问题
  - OracleWebLogicServer远程代码执行漏洞 — [contact] Oracle WebLogic Server存在的远程代码执行漏洞

---BEGIN DOCUMENT---
## **APP类-渗透测试检查项**
上文：ts2 S2-032任意代码执行 
高 
Struts2 S2-019 远程代码执行 
高 
Oracle WebLogic Server远程代码执行漏洞 
高
表格：敏感信息泄露 
敏感信息泄露 
高 
敏感信息未模糊化 
高 
后台管理界面外网暴露 
中 
js文件敏感信息泄露 
中 
密码不应返回前端 
中 
内部IP地址泄露 
中 
WEB.XML配置文件泄露 
高 
中间件信息泄露 
中 
TOMCAT示例文件未删除 
中 
安装文件未删除 
高 
备份文件泄露 
高 
文件遍历 
中 
目录遍历 
中 
服务器路径泄露 
中 
任意文件上传/下载漏洞 
任意文件上传 
高 
任意文件下载/读取 
高 
任意文件删除 
高 
不安全的数据传输 
启用不安全的HTTP方法 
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
逻辑权限 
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
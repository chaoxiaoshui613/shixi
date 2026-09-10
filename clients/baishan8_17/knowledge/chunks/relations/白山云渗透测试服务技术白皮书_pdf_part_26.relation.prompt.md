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

Document: 白山云渗透测试服务技术白皮书.pdf [part 26]

Known glossary terms (extract relations ONLY between these):
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 远程代码执行漏洞 — [concept] 允许攻击者在目标系统上执行任意代码的漏洞类型
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - Apache — [product] 一种广泛使用的开源Web服务器软件
  - 不安全的配置 — [concept] 系统或应用的安全配置存在缺陷，可能被利用
  - 逻辑权限 — [concept] 指因业务逻辑设计缺陷导致权限控制失效的漏洞类型
  - 用户密码重置漏洞 — [concept] 用户密码重置流程中的安全漏洞
  - CORS跨域共享设置不严 — [concept] 跨域资源共享配置过于宽松，可能导致恶意跨域请求
  - 链接注入 — [concept] 一种通过向链接中注入恶意参数或代码的攻击方式
  - 重放漏洞 — [concept] 认证或交易数据被重放攻击的漏洞
  - 存储型XSS — [concept] 一种将恶意脚本持久化存储在服务器端，当用户访问时执行的跨站脚本攻击
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - jQuery版本漏洞 — [concept] jQuery库的特定版本存在已知安全漏洞
  - 反射型XSS — [concept] 一种将恶意脚本通过URL参数反射回用户浏览器的跨站脚本攻击
  - 跨站类 — [concept] 跨站脚本攻击类漏洞的统称
  - DOM型XSS — [concept] 一种通过修改页面DOM结构触发恶意脚本执行的跨站脚本攻击
  - Robots文件配置 — [concept] 网站robots.txt文件的配置，可能泄露敏感路径
  - 互联网接口无校验访问 — [concept] 互联网接口缺乏访问校验的漏洞
  - SSRF服务器端请求伪造 — [concept] aliases=SSRF 一种利用服务器端发起恶意请求以访问内部资源的攻击方式
  - 未验证的URL跳转 — [concept] 未经验证的URL重定向漏洞
  - 会话管理 — [concept] 对用户会话的创建、维护和销毁的管理机制
  - 会话标识未更新 — [concept] 登录后会话标识未重新生成，可能导致会话固定攻击
  - 登录信息直接写入cookie — [concept] 将登录凭证直接存储在cookie中，存在泄露风险
  - 安全通信测评 — [concept] 对通信过程安全性进行评估的测试类别
  - 不安全的HTTP协议 — [concept] 指使用未加密的HTTP协议进行通信，存在安全风险
  - 敏感信息泄露 — [concept] 指系统或应用中敏感数据被未授权访问或暴露的安全漏洞类型
  - 短信轰炸 — [concept] 利用短信接口漏洞向目标手机发送大量垃圾短信的攻击方式
  - 账号可同时登陆 — [concept] 同一账号允许多个会话同时登录，可能增加安全风险
  - 未启用会话超时功能 — [concept] 系统未设置会话超时，导致会话长期有效的安全问题
  - Struts2S2-032任意代码执行 — [concept] aliases=S2-032 Struts2框架的S2-032漏洞，可导致任意代码执行
  - Struts2S2-019远程代码执行 — [concept] aliases=S2-019 Struts2框架的S2-019漏洞，可导致远程代码执行
  - 远程代码执行 — [concept] 一种允许攻击者在目标系统上执行任意代码的攻击方式
  - CSRF跨站 — [concept] aliases=CSRF,跨站请求伪造 一种诱导用户在已认证状态下执行非预期操作的攻击方式
  - 支付漏洞 — [concept] 支付流程中的安全漏洞
  - 会话固定 — [concept] 攻击者固定用户会话标识，诱使用户使用该标识登录的攻击方式
  - cookie属性安全 — [concept] cookie的安全属性（如HttpOnly、Secure）设置不当
  - 内网接口无校验访问 — [concept] 内网接口无校验访问漏洞
  - 互联网 — [concept] 全球性的计算机网络系统

---BEGIN DOCUMENT---
## 4.6.5 其他
上文：授权访问；敏感信息泄露为高高高高高；高为CORS跨域共享设置不严 应用程序未容错；高为中。
不安全的HTTP协议为高；敏感信息泄露为不安全的配置；短信轰炸为中。
安全通信测评为链接注入 远程代码执行；不安全的HTTP协议为高；高中为用户密码重置漏洞；敏感信息泄露为jQuery 版本漏洞；短信轰炸为中。
安全通信测评为存储型XSS；不安全的HTTP协议为高；高中为支付漏洞；敏感信息泄露为Robots文件配置（互联网应用）；短信轰炸为中。
安全通信测评为反射型XSS；不安全的HTTP协议为中；高中为重放漏洞（认证、交易数据）；敏感信息泄露为会话标识未更新；短信轰炸为中。
安全通信测评为跨站类 CSRF跨站；不安全的HTTP协议为DOM型XSS；高中为中；第4列为逻辑权限 防篡改（对影响价格、会员积分 等交易场景的数字参数信息进行；敏感信息泄露为高；高为登录信息直接写入cookie 会话固定；高为中 中。
不安全的HTTP协议为中；高中为效验，保证传输过程不被篡改）；敏感信息泄露为会话管理；高为账号可同时登陆；短信轰炸为中。
安全通信测评为SSRF服务器端请求伪造；不安全的HTTP协议为中；高中为内网接口无校验访问；第4列为中；敏感信息泄露为未启用会话超时功能；短信轰炸为中。
高中为互联网接口无校验访问；第4列为中；敏感信息泄露为cookie属性安全；短信轰炸为中。
高中为未验证的URL跳转；第4列为中；短信轰炸为高。
不安全的HTTP协议为其他；高中为Apache Struts 2 S2-045远程代码执行漏洞 Struts2 S2-032任意代码执行 Struts2 S2-019 远程代码执行；第4列为高；敏感信息泄露为高。
## 五.相关工具
本章节列出部分常见的渗透测试工具，但并不能完整包括真实环境下全部渗透测试工具。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
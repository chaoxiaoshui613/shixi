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

Document: 白山云渗透测试服务技术白皮书.pdf [part 24]

Known glossary terms (extract relations ONLY between these):
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 证书校验 — [concept] 验证SSL证书有效性的过程
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 逆向分析 — [concept] 对程序进行反向工程分析以理解其逻辑
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - Tomcat — [product] Apache软件基金会开发的Java Web服务器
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
  - 短信内容可控 — [concept] 指短信内容可被攻击者控制的安全漏洞
  - 客户端运行时安全测评 — [concept] 对客户端运行时安全性进行评估的测试类别
  - ContentProvider组件本地拒绝服务 — [concept] 指Content Provider组件存在本地拒绝服务漏洞
  - 中间件信息泄露 — [concept] 指中间件版本等敏感信息被暴露的安全问题
  - Service组件本地拒绝服务 — [concept] 指Service组件存在本地拒绝服务漏洞
  - TOMCAT示例文件未删除 — [concept] Tomcat服务器自带的示例文件未删除，可能泄露信息
  - 前端可读的验证码机制 — [concept] 验证码机制在前端可被读取，存在安全风险
  - 备份文件泄露 — [concept] 指备份文件被未授权访问的安全问题
  - 验证码长度可控 — [concept] 验证码长度可被控制，降低安全性
  - 无图形验证码功能 — [concept] 系统缺少图形验证码功能，存在安全风险
  - 目录遍历 — [concept] 一种通过遍历目录路径访问未授权目录的攻击方式
  - 会话令牌不应写入URL — [concept] 会话令牌不应写入URL的漏洞
  - 不安全的错误提示 — [concept] 在登录等场景中单独提示账户或密码错误，泄露信息给攻击者
  - 安装文件未删除 — [concept] 指安装文件未删除的安全问题
  - 文件遍历 — [concept] 一种通过遍历文件系统路径访问未授权文件的攻击方式
  - CAS — [acronym] 中央认证服务，用于单点登录
  - 互联网协议地址 — [concept] aliases=IP地址 用于标识网络设备的地址
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - WEB.XML配置文件泄露 — [contact] 指Web应用的WEB.XML配置文件被未授权访问的安全问题
  - 邮件验证码安全 — [contact] 指邮件验证码的安全性

---BEGIN DOCUMENT---
## 4.6.5 其他
上文：漏洞；第6列为高。
第1列为输；第2列为会话令牌不应写入URL；第3列为中；第5列为弱口令。
第5列为不安全的错误提示（单独提示账户、密码错误等）；第6列为中。
表格2：
列包括：安全通信测评、不安全的HTTP协议、高中、、敏感信息泄露、高、短信轰炸、高。
安全通信测评为服务端证书校验；高中为敏感信息未模糊化；第4列为高；敏感信息泄露为短信验证码重复利用；高为高。
安全通信测评为键盘键入安全性测评；不安全的HTTP协议为软键盘安全；高中为中；第4列为后台管理界面外网暴露；敏感信息泄露为中；高为短信验证码未绑定；短信轰炸为高。
安全通信测评为Activity组件本地拒绝服务；不安全的HTTP协议为中；高中为js文件敏感信息泄露；第4列为中；敏感信息泄露为验证码返回到前端（短信、图形验证码值）；高为高。
安全通信测评为Activity劫持；不安全的HTTP协议为高；高中为密码不应返回前端；第4列为中；敏感信息泄露为短信验证码可爆破；高为高。
安全通信测评为Activity组件绕过；不安全的HTTP协议为中；高中为内部IP地址泄露；第4列为中；敏感信息泄露为登录认证可被绕过；高为高。
安全通信测评为Broadcast Receiver组件本地拒绝服务；不安全的HTTP协议为中；高中为WEB.XML配置文件泄露；第4列为高；敏感信息泄露为短信内容可控 邮件验证码安全；高为中。
安全通信测评为客户端运行时安全测评；不安全的HTTP协议为Content Provider组件本地拒绝服务；高中为中；第4列为中间件信息泄露；敏感信息泄露为中；短信轰炸为中。
安全通信测评为Service组件本地拒绝服务；不安全的HTTP协议为中；高中为TOMCAT示例文件未删除；第4列为中；敏感信息泄露为前端可读的验证码机制 验证码可识别；高为中。
安全通信测评为本地数据文件存储安全；不安全的HTTP协议为高；高中为安装文件未删除；第4列为高；高为中。
安全通信测评为调试信息是否关闭；不安全的HTTP协议为中；高中为备份文件泄露；第4列为高；敏感信息泄露为验证码长度可控；高为中。
安全通信测评为应用完整性校验；不安全的HTTP协议为中；高中为文件遍历；第4列为中；敏感信息泄露为无图形验证码功能（登录注册页面、短信及。
安全通信测评为逆向分析；不安全的HTTP协议为中；高中为目录遍历；第4列为中 中；敏感信息泄露为邮箱认证页面、限时抢购类等）；高为中。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
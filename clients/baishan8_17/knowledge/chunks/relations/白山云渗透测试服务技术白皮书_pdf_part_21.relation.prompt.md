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

Document: 白山云渗透测试服务技术白皮书.pdf [part 21]

Known glossary terms (extract relations ONLY between these):
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 远程代码执行漏洞 — [concept] 允许攻击者在目标系统上执行任意代码的漏洞类型
  - Apache — [product] 一种广泛使用的开源Web服务器软件
  - 互联网接口无校验访问 — [concept] 互联网接口缺乏访问校验的漏洞
  - SSRF服务器端请求伪造 — [concept] aliases=SSRF 一种利用服务器端发起恶意请求以访问内部资源的攻击方式
  - 未验证的URL跳转 — [concept] 未经验证的URL重定向漏洞
  - 会话管理 — [concept] 对用户会话的创建、维护和销毁的管理机制
  - 登录信息直接写入cookie — [concept] 将登录凭证直接存储在cookie中，存在泄露风险
  - 账号可同时登陆 — [concept] 同一账号允许多个会话同时登录，可能增加安全风险
  - 未启用会话超时功能 — [concept] 系统未设置会话超时，导致会话长期有效的安全问题
  - Struts2S2-032任意代码执行 — [concept] aliases=S2-032 Struts2框架的S2-032漏洞，可导致任意代码执行
  - Struts2S2-019远程代码执行 — [concept] aliases=S2-019 Struts2框架的S2-019漏洞，可导致远程代码执行
  - 远程代码执行 — [concept] 一种允许攻击者在目标系统上执行任意代码的攻击方式
  - 会话固定 — [concept] 攻击者固定用户会话标识，诱使用户使用该标识登录的攻击方式
  - cookie属性安全 — [concept] cookie的安全属性（如HttpOnly、Secure）设置不当
  - 内网接口无校验访问 — [concept] 内网接口无校验访问漏洞
  - 互联网 — [concept] 全球性的计算机网络系统

---BEGIN DOCUMENT---
## 4.6.5 其他
上文：字参数信息进行 高 登录信息直接写入cookie 会话固定 中 中 中 效验，保证传输过程不被篡改） 会话管理 账号可同时登陆 中 SSRF服务器端请求伪造 中
内网接口无校验访问 中 未启用会话超时功能 中 互联网接口无校验访问 中 cookie属性安全 中 未验证的URL跳转 中 高 其他 Apache Struts 2 S2-045远程代码执行漏洞 Struts2 S2-032任意代码执行 Struts2 S2-019 远程代码执行 高 高
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: Web安全加速操作手册.pdf [part 18]

Known glossary terms (extract relations ONLY between these):
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 来路域名 — [concept] 访客通过该域名搜索或浏览目标域名，作为匹配字段
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - Referer — [concept] HTTP请求头中的来源页面地址，用于访问控制
  - UA — [acronym] aliases=User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息
  - URL请求参数 — [concept] URL中携带的请求参数，用于访问控制
  - POST请求参数 — [concept] POST请求中携带的参数，用于访问控制
  - URL查询字符串 — [concept] URL中问号后的查询部分，用于访问控制
  - 请求头 — [concept] HTTP请求的头部信息，用于访问控制
  - 请求时间 — [concept] 请求发生的时间，用于访问控制
  - 请求方法 — [concept] 访问云安全节点的请求方法，如 HEAD、GET、POST、PUT等
  - 请求协议 — [concept] 访问云安全节点的请求协议，如HTTP、HTTPS、Websocket 等
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - 访客区域 — [concept] 访客所在区域，作为匹配字段
  - 匹配字段 — [concept] 用于设置访问控制策略的字段名称，如URL、IP等
  - 匹配逻辑 — [concept] 用于匹配字段的规则，如包含、不包含、等于、不等于等
  - 云安全节点 — [concept] 提供云安全服务的节点
  - 源响应状态码 — [concept] 源服务器响应的请求状态码
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 源IP — [concept] 源站的 IP 地址
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - websocket — [contact] WebSocket，一种全双工通信协议。

---BEGIN DOCUMENT---
## 5.1.8.1.精准访问控制支持的匹配字段及逻辑
上文：X秒Y次 源响应状态码 源服务器响应的请求状 态码，如403，404，405 等 状态码等于 X秒 Y 次 状态码大于X秒Y 次 状态码 大于等于 X 秒Y次
表格1：
列包括：匹配字段、字段描述、匹配逻辑。
匹配字段为URL；字段描述为访问请求的 URL 地址；匹配逻辑为包含不包含等于不等于。
匹配字段为IP；字段描述为访问请求的来源IP，支持填写IP或IP段；匹配逻辑为等于不等于。
匹配字段为Referer；字段描述为访问请求的来源网址，即该访问请求是从哪个页面跳转产生的；匹配逻辑为包含不包含不存在长度大于长度等于长度小于。
匹配字段为来路域名；字段描述为访客通过该域名搜索或浏览目标域名；匹配逻辑为等于不等于。
匹配字段为访客区域；字段描述为访客所在区域；匹配逻辑为属于不属于。
匹配字段为User-Agent；字段描述为发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息；匹配逻辑为包含不包含等于不等于不存在长度大于长度等于长度小于。
匹配字段为请求类型；字段描述为访问请求的类型，常用的包括 POST、GET 等；匹配逻辑为属于不属于。
匹配字段为URL 请求参数；字段描述为URL地址中的参数部分，包括 Host、Content-Type、Cookie、Content-Length 等；匹配逻辑为包含不包含等于不等于不存在长度大于长度等于长度小于。
匹配字段为POST 请求参数；字段描述为请求的 content-type 为x-www-form-urlencoded 时，请求Body 里的参数键值对；匹配逻辑为包含不包含等于不等于不存在长度大于长度等于长度小于。
匹配字段为URL 查询字符串；字段描述为URL 查询字符串：请求URL“？”之后的部分，如a=1&b=2；匹配逻辑为包含不包含等于不等于不存在长度大于长度等于长度小于。
匹配字段为请求头；字段描述为HTTP 请求头部字段，可指定某一个字段设置策略；匹配逻辑为包含不包含等于不等于不存在长度大于。
匹配字段为请求时间；字段描述为访问云安全节点的请求；匹配逻辑为长度等于 长度小于 属于 不属于。
匹配字段为请求方法；字段描述为发起时间 访问云安全节点的请求 方法，如 HEAD、GET、；匹配逻辑为等于 不等于。
匹配字段为请求协议；字段描述为POST、PUT等 访问云安全节点的请求 协议，如HTTP、HTTPS、 Websocket 等；匹配逻辑为属于 不属于。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
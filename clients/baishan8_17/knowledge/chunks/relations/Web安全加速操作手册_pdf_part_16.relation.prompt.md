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

Document: Web安全加速操作手册.pdf [part 16]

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
  - 设备类型 — [concept] 客户端设备类型，如手机、电脑等，用于访问控制
  - IP类型 — [concept] IP地址的类型，如IPv4或IPv6，用于访问控制
  - 后缀 — [concept] 文件后缀名，用于访问控制
  - IP请求频率 — [concept] IP地址的请求频率，用于访问控制
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - .a — [concept] iOS静态库文件格式
  - 访客区域 — [concept] 访客所在区域，作为匹配字段
  - 单IP单URL请求频率 — [concept] 单个IP对单个URL的请求频率指标
  - 匹配字段 — [concept] 用于设置访问控制策略的字段名称，如URL、IP等
  - 匹配逻辑 — [concept] 用于匹配字段的规则，如包含、不包含、等于、不等于等
  - 云安全节点 — [concept] 提供云安全服务的节点
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 源IP — [concept] 源站的 IP 地址
  - PHP — [acronym] 一种开源的服务器端脚本语言
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - websocket — [contact] WebSocket，一种全双工通信协议。

---BEGIN DOCUMENT---
## 5.1.8.1.精准访问控制支持的匹配字段及逻辑
表格：匹配字段 字段描述 匹配逻辑 URL 访问请求的 URL 地址 包含不包含等于不等于 IP 访问请求的来源IP，支持填写IP或IP段 等于不等于 Referer 访问请求的来源网址，即该访问请求是从哪个页面跳转产生的 包含不包含不存在长度大于长度等于长度小于 来路域名 访客通过该域名搜索或浏览目标域名 等于不等于 访客区域 访客所在区域 属于不属于 User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息 包含不包含等于不等于不存在长度大于长度等于长度小于 请求类型 访问请求的类型，常用的包括 POST、GET 等 属于不属于 URL 请求参数 URL地址中的参数部分，包括 Host、Content-Type、Cookie、Content-Length 等 包含不包含等于不等于不存在长度大于长度等于长度小于 POST 请求参数 请求的 content-type 为x-www-form-urlencoded 时，请求Body 里的参数键值对 包含不包含等于不等于不存在长度大于长度等于长度小于 URL 查询字符串 URL 查询字符串：请求URL“？
”之后的部分，如a=1&b=2 包含不包含等于不等于不存在长度大于长度等于长度小于 请求头 HTTP 请求头部字段，可指定某一个字段设置策略 包含不包含等于不等于不存在长度大于 请求时间 访问云安全节点的请求 长度等于 长度小于 属于 不属于 请求方法 发起时间 访问云安全节点的请求 方法，如 HEAD、GET、 等于 不等于 请求协议 POST、PUT等 访问云安全节点的请求 协议，如HTTP、HTTPS、 Websocket 等 属于 不属于 设备类型 访问云安全节点的终端 应用类型，如 QQ 浏览 器、微信浏览器、PC浏 览器等 等于 不等于 IP类型 访问云安全节点的客户 端IP的属性，如搜索引 擎、合作伙伴、IDC、僵 等于 不等于 后缀 尸网络等 请求 URL 的文件名后缀， 如jpg、png、css、php等 等于 不等于 服务端口 请求的云安全节点的服 务器端口，如 80，443 等于 不等于 IP请求频率 单IP 单 URL 请求频率 客户端发出请求的频率 客户端发出单个 URL 的 •
大于 X秒Y次 •
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
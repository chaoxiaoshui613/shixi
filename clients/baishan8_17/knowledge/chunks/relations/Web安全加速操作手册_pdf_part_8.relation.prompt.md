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

Document: Web安全加速操作手册.pdf [part 8]

Known glossary terms (extract relations ONLY between these):
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 请求头 — [concept] HTTP请求的头部信息，用于访问控制
  - 后缀 — [concept] 文件后缀名，用于访问控制
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 控制台 — [concept] 管理SDK配置的Web界面
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - 缓存策略 — [concept] 配置缓存行为的策略，包括缓存类型和缓存时间等
  - 缓存类型 — [concept] 缓存策略中的分类，如后缀名、精准匹配等
  - 忽略URL — [concept] 缓存策略中忽略URL参数的选项
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 性能优化 — [concept] 产品功能模块，包括前端优化和链路优化
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 源站设置 — [concept] 指定回源地址和监听端口的设置
  - 回源请求时长 — [concept] 安全节点回源请求的 TCP 建连超时等待时间
  - 回源健康检查 — [concept] 对多个源 IP 进行健康检查，失败次数超限时禁用该源 IP
  - 回源保持长连接 — [concept] 回源时复用现有连接的功能，需源服务器支持 keepalive
  - 高级缓存 — [concept] 针对不同资源进行服务器缓存设置的配置项
  - 静态资源缓存规则 — [concept] 控制台默认添加的静态资源缓存规则
  - 缓存策略优先级 — [concept] 设置缓存策略的优先级
  - 精确匹配 — [concept] 缓存规则中的精确匹配类型
  - 模糊匹配 — [concept] 缓存规则中的模糊匹配类型
  - 游客缓存类型 — [concept] 缓存规则中的游客缓存类型
  - 回源失败次数 — [concept] 回源健康检查中设置的失败次数阈值
  - 回源失败统计时间间隔 — [concept] 回源健康检查中统计失败次数的时间间隔
  - 回源失败禁用不可用IP时间 — [concept] 回源健康检查中禁用不可用 IP 的时间
  - TCP建连超时 — [concept] TCP 连接建立的超时时间
  - keepalive — [concept] TCP 连接保活机制
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 源IP — [concept] 源站的 IP 地址
  - 缓存命中率 — [concept] 缓存命中的比例
  - 缓存优先级 — [concept] 设置缓存优先级的顺序，从上往下优先级由高到低
  - Cache-Control — [concept] HTTP请求头，控制缓存行为
  - Pragma — [concept] HTTP请求头，控制缓存行为
  - 缓存时忽略URL中的参数 — [concept] 控制缓存时是否忽略用户请求URL中问号之后的参数
  - 参数顺序识别 — [concept] 忽略URL中参数的排序，只缓存一份资源的功能
  - 遵循源站响应头部缓存规则 — [concept] 客户端缓存时间遵循源站设置的生效时长的规则
  - 回源请求 — [concept] 从CDN节点向源站发起的请求
  - 缓存 — [concept] 缓存数据
  - 不缓存 — [concept] 不缓存数据
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - HTTP/HTTPS — [concept] 超文本传输协议及其安全版本
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 5.1.2.4.回源请求时长
安全节点的回源请求 TCP 建连超时等待时间。默认值为 30 秒，最高不超过300 秒；
回源请求时长 
安全节点的回源清求TCP建连超时等待时间默认为30秒，您可以根据实际需求设置国源清求的最长等待时间，最长不超过300s。
## 5.1.2.5.回源健康检查
对于存在多个源 IP时，当安全节点在指定时间间隔内回源到某个源的失败次数连续超过指定次数时，将在指定时间内禁用此源 IP。
回源健康检查 对于存在多个源IP，当安全节点在指定时间间隔内回源到某个源的失败次数超过指定次数时，将在指定时间内禁用此源IP 
回源失败次数 
回源失败统计时间间隔 
回源失败禁用不可用IP时间
## 5.1.2.6.回源保持长连接
回源使用连接保活可以复用现有的连接（需源服务器支持 keepalive），避免每次请求都重新建立 TCP请求，可大幅提升回源性能，减小延迟。
## 5.1.3. 性能优化
【Web安全加速-业务列表】点击【控制台】按钮，进入【性能优化】；
## 5.1.3.1.高级缓存
该功能可以针对不同“后缀名”和“目录路径”及“精确匹配”的资源进行服务器缓存的设置，您可自定义资源的缓存过期时间，且支持设置缓存策略优先级。
➢ 控制台里默认添加了一条静态资源缓存规则，点击编辑可进行修改。
➢ 点击【新增】，增加缓存规则，下拉选择后缀名、精确匹配、模糊匹配、目录、游客缓存类型。
## ➢ 说明
⚫ 通过上下按钮调整顺序设置缓存优先级，从上往下优先级由高到低。不缓存优先级>缓存优先级(由上往下)
⚫ 忽略请求头中 Cache-Control 和 Pragma：默认开启，忽略本请求头在有缓存的情况下使用缓存响应，而不向源服务器请求
⚫ HTTP / HTTPS 缓存共用：同一份资源文件，HTTP 和 HTTPS 下共用缓存，可提升缓存命中率
⚫ 缓存时忽略 URL 中的参数：控制缓存时是否忽略用户请求 URL 中问号之后的参数，默认情况下不会忽略“？”之后的参数
⚫ 参数顺序识别：可将URL中参数相同，但是顺序不同的资源内容，忽略参数的排序，只缓存一份，可有效提高缓存命中率
⚫ 遵循源站响应头部缓存规则：客户端缓存时间遵循源站设置的生效时长；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
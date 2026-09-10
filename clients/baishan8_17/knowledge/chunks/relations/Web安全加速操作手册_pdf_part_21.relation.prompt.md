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

Document: Web安全加速操作手册.pdf [part 21]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 源配置 — [concept] 配置回源IP及对应回源端口
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 回源配置 — [concept] 配置回源地址、端口等参数的设置项
  - 源站 — [concept] 提供原始内容的服务器或域名
  - SSL&TLS — [concept] aliases=SSL,TLS 用于加密HTTPS通信的协议
  - 性能优化 — [concept] 产品功能模块，包括前端优化和链路优化
  - 源站配置 — [concept] 配置源站信息的页面
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 监听端口 — [concept] Web安全加速节点上开启的端口
  - 回源设置 — [concept] 配置网站回源类型的设置
  - 源站设置 — [concept] 指定回源地址和监听端口的设置
  - 高级缓存 — [concept] 针对不同资源进行服务器缓存设置的配置项
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 源IP — [concept] 源站的 IP 地址
  - 移动端跳转 — [concept] 将来自移动端的请求自动重定向到指定URL的功能
  - 浏览器缓存优化 — [concept] 通过移除请求头中Entity Tags优化前端性能的功能
  - HTTP跳转HTTPS — [concept] 一种配置项，用于将HTTP请求重定向到HTTPS。
  - 自定义HTTP响应头 — [concept] aliases=HTTP自定义响应头 允许用户自定义HTTP响应头中的header信息的功能。
  - 批量配置 — [concept] 对多个网站进行批量配置的功能
  - 保留原配置 — [concept] 一种配置选项，表示保留原有配置不变。
  - 线路设置 — [concept] 线路的配置设置
  - 追加 — [concept] 在现有基础上新增的添加方式
  - 缓存 — [concept] 缓存数据
  - 不缓存 — [concept] 不缓存数据
  - HSTS — [acronym] aliases=HTTPStrictTransportSecurity 一种安全机制，强制浏览器使用HTTPS连接。
  - TLS — [acronym] aliases=TransportLayerSecurity 一种加密协议，用于在网络通信中提供安全性。
  - 非标端口 — [concept] 非标端口，指非默认的端口号。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 高防 — [jargon] 高防IP或高防服务
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - WebP自适应 — [contact] WebP自适应，指根据客户端支持情况自动提供WebP格式图片。
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 5.1.10.2..3. 回源配置-源站设置
可批量修改所选网站的源站设置；
源站设置策略分为：保留原配置、新增、修改
保留原配置：不对当前所选网站的源站做变更；
若用户仅使用 Web 安全加速体验版、高级版，用户网站所能添加的监听端
口为 80、443；
若用户使用 Web 安全加速商业版及以上或高防 IP 旗舰版及以上套餐，用户网站可添加非标端口；
修改-回源设置变更：基于监听端口修改源站配置，当所选网站未添加该端口时无效；
修改-监听端口变更：批量修改已有监听端口信息；（请您知悉：当变更后监听端口为多个时，线路设置中端口配置无效）
当回源设置变更时，线路设置的添加策略分为追加、覆盖添加；
追加：在当前端口已有源站的基础上新增主线路或备线路；
覆盖添加：删除当前端口已配置的源站，重新添加源 IP；
## 5.1.10.2..4. 性能优化-高级缓存
高级缓存开关新增保留原配置选项，即不对所选网站是否开启做调整；
缓存或不缓存的添加方式分为追加、覆盖添加两种；
追加：即在当前的基础上新增缓存或不缓存的数据；
覆盖添加：即删除当前配置，重新添加缓存或不缓存的数据；
## 5.1.10.2..5. 性能优化-WebP 自适应
WebP自适应仅新增保留原配置选择项；
移动端跳转新增保留原配置选择项；
用户仅能在开启移动端跳转时才能进行配置，每次批量配置会把之前的配置覆盖掉；
## 5.1.10.2..7. 性能优化-浏览器缓存优化
浏览器缓存优化仅新增保留原配置选择项；
## 5.1.10.2..8. 高级配置-HTTPS
HTTPS批量操作支持保留原配置、ON、OFF；
保留原配置：针对所选域名的 HTTPS配置，不做任何修改；
OFF：关闭所选域名的HTTPS配置；
ON：支持证书保留原配置或选择新的证书，且支持对 HTTP 跳转 HTTPS、HTTP2、HSTS、支持的最小 TLS版本进行修改；
## 5.1.10.2..9. 高级配置-设置 HTTP 自定义响应头
设置 HTTP自定义响应头，批量操作时开关项新增保留原配置项； 
在添加自定义响应头时，存在追加、覆盖添加两种添加方式；
## 5.1.10.2..10. 高级配置-500 页面定制
500 页面定制批量操作时仅新增保留原配置项；选择保留原配置时不做调整；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
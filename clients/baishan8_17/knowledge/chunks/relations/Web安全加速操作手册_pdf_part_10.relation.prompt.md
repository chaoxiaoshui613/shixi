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

Document: Web安全加速操作手册.pdf [part 10]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 重定向 — [concept] 将请求转发至其他地址的处置动作
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 源配置 — [concept] 配置回源IP及对应回源端口
  - 控制台 — [concept] 管理SDK配置的Web界面
  - .a — [concept] iOS静态库文件格式
  - 证书管理 — [concept] 管理SSL/TLS证书的功能
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - YUNDUNDNS安全加速 — [product] aliases=DNS安全加速 YUNDUN 提供的 DNS 安全加速服务
  - 回源配置 — [concept] 配置回源地址、端口等参数的设置项
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - 云安全加速 — [product] 上海云盾控制台中的产品分类
  - 协议类型 — [concept] 网站加速所使用的协议类型
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 接入方式 — [concept] 网站接入Web安全加速的方式
  - 源站设置 — [concept] 指定回源地址和监听端口的设置
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 源IP — [concept] 源站的 IP 地址
  - 搜索引擎优化 — [concept] 指定IP让蜘蛛爬取，提高搜索引擎检索效率的功能
  - 搜索引擎回源IP — [concept] 搜索引擎回源使用的IP地址
  - HTTP跳转HTTPS — [concept] 一种配置项，用于将HTTP请求重定向到HTTPS。
  - 全量跳转 — [concept] 对所有HTTP请求强制重定向为HTTPS的方式
  - 指定浏览器跳转 — [concept] 仅对支持SNI的浏览器的HTTP请求重定向为HTTPS的方式
  - SNI — [acronym] SNI，服务器名称指示，用于在TLS握手时指定主机名。
  - OCSPStapling — [concept] 由优化节点获取网站证书状态并主动推送给浏览器的功能
  - OCSP — [acronym] OCSP，在线证书状态协议，用于检查证书状态。
  - 高防IP套餐 — [product] 提供高防IP服务的套餐
  - 自定义HTTP响应头 — [concept] aliases=HTTP自定义响应头 允许用户自定义HTTP响应头中的header信息的功能。
  - 默认YUNDUN错误页面 — [concept] 由YUNDUN提供的默认错误页面。
  - 默认源站错误页面 — [concept] 由源站提供的默认错误页面。
  - 自定义HTML — [concept] 用户自定义的HTML代码，用于定制错误页面或拦截页面。
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 高防 — [jargon] 高防IP或高防服务
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - websocket — [contact] WebSocket，一种全双工通信协议。
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 5.1.4.1.搜索引擎优化
支持输入指定 IP 让搜索引擎线路访问(如接入方式为 NS，则可直接在云安全加速—DNS 安全加速模块内进行搜索引擎线路的添加)
搜索引擎优化 指定IP让蜘蛛爬取，提高搜索引擎检索效率 
搜索引擎回源IP 更新
## 5.1.4.2.HTTPS
回源配置里添加 HTTPS协议类型加速的域名及源站设置，然后在证书管理模块中上传证书。上传后须在 Web安全加速-业务列表控制台—高级配置—HTTPS版块里选择证书并进行相应配置，方可开启 HTTPS加速。
表格：HTTP 跳转 HTTPS 方式 说明 关闭 不对用户请求进行强制跳转 全量跳转 对所有 HTTP 请求强制重定向为 HTTPS 指定浏览器跳转 仅对来自支持 SNI 的浏览器的 HTTP 请求重定向为HTTPS
表格1：
列包括：HTTP 跳转 HTTPS 方式、说明。
HTTP 跳转 HTTPS 方式为关闭；说明为不对用户请求进行强制跳转。
HTTP 跳转 HTTPS 方式为全量跳转；说明为对所有 HTTP 请求强制重定向为 HTTPS。
HTTP 跳转 HTTPS 方式为指定浏览器跳转；说明为仅对来自支持 SNI 的浏览器的 HTTP 请求重定向为HTTPS。
## 5.1.4.3.OCSP Stapling
浏览器需要使用 OCSP 服务检验网站证书的合法性，这里由优化节点获取网站证书的状态，主动推送给浏览器，避免因此造成的用户访问延迟；
## 5.1.4.4.WebSocket
开启开关后，即可支持 WebSocket 协议。
（仅限开通Web安全加速高级版及以上或高防 IP套餐后支持WebSocket）
WebSocket 开启WebSocket服务 开启开关 OFF
## 5.1.4.5.自定义 HTTP 响应头
设置 HTTP 响应头中的 header 信息，目前已预设9 个HTTP 请求参数且支持自定义HTTP响应头；
## 5.1.4.6.500 页面定制
定制专属 502 / 504 页面，当前支持默认 YUNDUN 错误页面、默认源站错误页面、自定义 HTML；
500页面定制 
当启用自定义 HTML 模式，可以通过编辑 HTML 代码自定义500页面，代码中不能包含JS
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
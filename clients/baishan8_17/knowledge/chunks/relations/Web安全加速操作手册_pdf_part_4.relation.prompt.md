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

Document: Web安全加速操作手册.pdf [part 4]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 源配置 — [concept] 配置回源IP及对应回源端口
  - 控制台 — [concept] 管理SDK配置的Web界面
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - 证书管理 — [concept] 管理SSL/TLS证书的功能
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 回源配置 — [concept] 配置回源地址、端口等参数的设置项
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 源站配置 — [concept] 配置源站信息的页面
  - 协议类型 — [concept] 网站加速所使用的协议类型
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 监听端口 — [concept] Web安全加速节点上开启的端口
  - TCP安全加速-高防IP — [product] 支持特殊端口需求的付费服务
  - 取源协议 — [concept] 从源站获取内容时使用的协议
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 缓存 — [concept] 缓存数据
  - 源站信息 — [concept] 源站的相关信息
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 高防 — [jargon] 高防IP或高防服务
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 4.2.1. 配置源站信息
点击【控制台】进入网站源站配置页面，在【回源配置】点击【新增】，填写源站配置。
## ➢ 协议类型说明
表格：协议类型 说明 HTTP 以HTTP方式进行网站加速 HTTPS 以HTTPS方式进行网站加速，选择该类型时，须要在“证书管理”模块上传证书
➢ 监听端口说明：
监听端口为 Web 安全加速节点上开启的端口，默认支持 80、443，若有其他特殊端口需求，可通过购买 Web 安全加速商业版及以上套餐或 TCP安全加速-高防IP支持；
➢ 取源协议说明：
客户端请求网站资源时，当 Web安全加速节点上未缓存该资源，会使用指定的协议与源建立连接获取资源。
表格：取源协议 说明 HTTP Web 安全加速节点取源获取资源时使用HTTP协议 HTTPS Web 安全加速节点取源获取资源时使用 HTTPS 协议 协议跟随 Web安全加速节点取源所使用的协议，与客户端访问协议一致。选择该项时需保障源站同时支持80和443端口，否则有可能造成取源失败。
表格1：
列包括：协议类型、说明。
协议类型为HTTP；说明为以HTTP方式进行网站加速。
协议类型为HTTPS；说明为以HTTPS方式进行网站加速，选择该类型时，须要在“证书管理”模块上传证书。
表格2：
列包括：取源协议、说明。
取源协议为HTTP；说明为Web 安全加速节点取源获取资源时使用HTTP协议。
取源协议为HTTPS；说明为Web 安全加速节点取源获取资源时使用 HTTPS 协议。
取源协议为协议跟随；说明为Web安全加速节点取源所使用的协议，与客户端访问协议一致。选择该项时需保障源站同时支持80和443端口，否则有可能造成取源失败。。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
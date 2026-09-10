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

Document: Web安全加速操作手册.pdf [part 5]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 负载均衡方式 — [concept] 多源站取源时的负载均衡策略
  - COOKIE粘住 — [concept] COOKIE粘住，一种会话保持策略，基于Cookie将请求定向到同一服务器。
  - 回源设置 — [concept] 配置网站回源类型的设置
  - 源站类型 — [concept] 源站的类型，支持IP或域名
  - 源站线路类型 — [concept] 源站线路的主备类型
  - 主备线路 — [concept] 源站线路分为主线路和备线路
  - 域名审核 — [concept] 对添加的域名进行人工审核的过程
  - 源站设置 — [concept] 指定回源地址和监听端口的设置
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 轮询 — [concept] 轮询，一种负载均衡策略，依次分配请求。
  - IP哈希 — [concept] IP哈希，一种负载均衡策略，根据IP地址哈希分配请求。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## ➢ 负载均衡方式说明：
添加多源站地址时，支持以下三种方式取源。
表格：负载均衡方式 说明 轮询 选择该模式时，将根据源站设置的优先级进行取源，设 置的权重和访问该源站的比例成正比。 IP哈希 客户端请求时，Web安全加速节点随机将请求发送到一个源站，之后同一IP的请求将被一直发送到这个源站，直到该源站被认为宕机，请求将被发送到其他源站，并继续粘住。 COOKIE 粘住 类似IP哈希，随机将客户端请求发送到一个源站，之后同一COOKIE对应的请求将被一直发送到这个源站，直到源站被认为宕机或COOKIE过期，将被发送到其他源站。
表格1：
列包括：负载均衡方式、说明。
负载均衡方式为轮询；说明为选择该模式时，将根据源站设置的优先级进行取源，设。
说明为置的权重和访问该源站的比例成正比。。
负载均衡方式为IP哈希；说明为客户端请求时，Web安全加速节点随机将请求发送到一个源站，之后同一IP的请求将被一直发送到这个源站，直到该源站被认为宕机，请求将被发送到其他源站，并继续粘住。。
负载均衡方式为COOKIE 粘住；说明为类似IP哈希，随机将客户端请求发送到一个源站，之后同一COOKIE对应的请求将被一直发送到这个源站，直到源站被认为宕机或COOKIE过期，将被发送到其他源站。。
## ➢ 回源设置：
网站回源支持 IP和域名类型。
表格：源站类型 说明 IP 支持多个外网IP 域名 支持单个源站域名
源站线路类型分主备线路，节点取源根据负载均衡方式取主线路源，当取主线路源站均失败时，才会取备用线路源；
⚫ 节点取源时将智能检测链路速度，配合负载均衡方式保障最优取源链路。
表格1：
列包括：源站类型、说明。
源站类型为IP；说明为支持多个外网IP。
源站类型为域名；说明为支持单个源站域名。
## 4.3.1. 域名审核
添加完域名和回源设置后，需待网站人工审核通过，最长时间需要 1 天。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: Web安全加速操作手册.pdf [part 19]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 请求协议 — [concept] 访问云安全节点的请求协议，如HTTP、HTTPS、Websocket 等
  - 设备类型 — [concept] 客户端设备类型，如手机、电脑等，用于访问控制
  - IP类型 — [concept] IP地址的类型，如IPv4或IPv6，用于访问控制
  - 后缀 — [concept] 文件后缀名，用于访问控制
  - IP请求频率 — [concept] IP地址的请求频率，用于访问控制
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 控制台 — [concept] 管理SDK配置的Web界面
  - 匹配条件 — [concept] 访问规则中用于匹配请求的条件部分
  - 处置方式 — [concept] 对Bots采取的处理方式，包括通用、观察、阻断、封禁、人机验证、密网牵引
  - 单IP单URL请求频率 — [concept] 单个IP对单个URL的请求频率指标
  - 匹配字段 — [concept] 用于设置访问控制策略的字段名称，如URL、IP等
  - 匹配逻辑 — [concept] 用于匹配字段的规则，如包含、不包含、等于、不等于等
  - 云安全节点 — [concept] 提供云安全服务的节点
  - 源响应状态码 — [concept] 源服务器响应的请求状态码
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 精准访问控制策略 — [concept] 针对七层提供的精准化访问控制策略
  - 管理规则 — [concept] 对已添加规则进行管理的操作规则
  - 匹配记录 — [concept] 规则的命中记录
  - 防DDoS — [concept] 防止分布式拒绝服务攻击的功能
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 统计报表 — [concept] 用于查看各项监控指标和数据的报表功能
  - 防护策略 — [concept] 用于配置防护行为的策略
  - PHP — [acronym] 一种开源的服务器端脚本语言
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - websocket — [contact] WebSocket，一种全双工通信协议。

---BEGIN DOCUMENT---
## 5.1.8.1.精准访问控制支持的匹配字段及逻辑
上文：等于。
匹配字段为请求协议；字段描述为POST、PUT等 访问云安全节点的请求 协议，如HTTP、HTTPS、 Websocket 等；匹配逻辑为属于 不属于。
匹配字段为设备类型；字段描述为访问云安全节点的终端 应用类型，如 QQ 浏览 器、微信浏览器、PC浏 览器等；匹配逻辑为等于 不等于。
匹配字段为IP类型；字段描述为访问云安全节点的客户 端IP的属性，如搜索引 擎、合作伙伴、IDC、僵；匹配逻辑为等于 不等于。
匹配字段为后缀；字段描述为尸网络等 请求 URL 的文件名后缀， 如jpg、png、css、php等；匹配逻辑为等于 不等于。
匹配字段为服务端口；字段描述为请求的云安全节点的服 务器端口，如 80，443；匹配逻辑为等于 不等于。
匹配字段为IP请求频率 单IP 单 URL 请求频率；字段描述为客户端发出请求的频率 客户端发出单个 URL 的；匹配逻辑为• 大于 X秒Y次 • 大于 X秒Y次。
匹配字段为源响应状态码；字段描述为源服务器响应的请求状 态码，如403，404，405 等；匹配逻辑为状态码等于 X秒 Y 次 状态码大于X秒Y 次 状态码 大于等于 X 秒Y次。
## 5.1.8.2.新增精准访问控制策略
针对七层提供精准化访问控制台，可以根据业务情况定制专有防护策略；
## 匹配条件
处置方式
## ➢ 管理规则
用户可对已添加的规则进行暂停、启用、删除、刷新、优先级排序等操作、以及通过处置方式或者匹配条件进行搜索
## ➢ 策略管理页面-匹配记录
点击匹配记录按钮，将跳转至统计报表-精准访问控制页面，并默认筛选该规则的命中记录；
## 5.1.9.1.防 DDoS
体验版不支持防 DDoS，如遇 DDoS 攻击，YUNDUN 会将域名解析回源停止服务；
已开启套餐所分配的资源池内全力防御服务；
## 5.1.9.2.网络安全
基于 DNS 安全流量接管，隐藏源服务器 IP；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
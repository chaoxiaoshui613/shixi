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

Document: 白山互联网暴露面检测服务.pdf [part 3]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - .a — [concept] iOS静态库文件格式
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - SSL&TLS — [concept] aliases=SSL,TLS 用于加密HTTPS通信的协议
  - 影子资产 — [concept] 企业未管理的、可能带来安全隐患的数字资产
  - 边界资产 — [concept] 企业网络边界上的资产，可能成为安全隐患
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 风险评估 — [concept] 评估系统安全风险的过程，渗透测试是其重要环节
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - 代码审计 — [concept] 对源代码进行安全审查以发现漏洞的过程
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - IaaS — [acronym] 基础设施即服务，云服务的一种模式
  - PaaS — [acronym] 平台即服务，云服务的一种模式
  - 个人信息保护法 — [concept] 中国关于个人信息保护的法律

---BEGIN DOCUMENT---
## 影子资产和边界资产成为巨大安全隐患
 云的广泛应用：94%的企业在使用云服务，导致接入节点大幅增多，基础外围防护设备难以全面覆盖
IaaS和PaaS的大量使用：例如云存储、容器
远程办公大量普及：导致接入点、设备的大量增加
 内部管理不严谨：代码泄露、文档泄露、员工信息泄露
影子资产和边界资产大量增加
对已知资产执行风险评估很容易但很难跟踪未知的数字资产。
UNMANAGED ASSETS
企业公开暴露的资产比预期的多 30%-80%每一个影子资产和边界资产都成为单一风险点
## 影子资产
通过影子资产可进入内网，内网沦陷
## 文档和员工信息泄露
可进行社工和钓鱼
## 源站服务器IP泄露
可直接绕过防护
可进行DDOS攻击
## 源代码泄露
通过泄露的源代码，可进行代码审计，为攻击提供最新的利用方式（0Day）
首页 | 宪法 | 人大机构 | 栗战书委员长 | 代表大会会议 | 常委会会议 | 委员长会议 | 权威发布 | 立法 | 监督 | 代表对外交往|选举任免 | 法律研究 |理论|机关工作|地方人大|图片|视频|直播| 专题|资料库 |国旗|国歌|国徽
当前位置：首页
中华人民共和国个人信息保护法(2021年8月20日第十三届全国人民代表大会常务委员会第三十次会议通过)
 对数据泄露进行：监测、预警、研判、应急、防止危害扩大等要求
来源：中国人大网浏览字号：大中小
2021年08月20日16:53:44
ICS 35.030 
CSS L .80
中华人民共和国国家标准GB/T 39204—2022
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
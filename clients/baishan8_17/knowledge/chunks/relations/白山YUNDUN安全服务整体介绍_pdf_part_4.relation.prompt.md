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

Document: 白山YUNDUN安全服务整体介绍.pdf [part 4]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 三级 — [concept] 该资质认证的等级，表示三级
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - 内容替换 — [concept] 一种安全功能，通过抓取源站内容进行敏感内容分析并修复，保证源站内容一致性。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 反钓鱼网站 — [concept] 仿冒合法网站的钓鱼网站
  - 仿冒APP — [concept] 仿冒正规应用的恶意应用
  - 反网络钓鱼安全服务 — [product] 包含反钓鱼网站和仿冒APP发现与关停的一站式服务
  - 钓鱼网站发现服务 — [product] 发现钓鱼、仿冒、侵权、诈骗网站的服务
  - 钓鱼网站关停服务 — [product] 对钓鱼网站进行定位、取证、关停的服务
  - 仿冒APP发现服务 — [product] 发现仿冒、侵权、二次打包、木马、诈骗APP的服务
  - 仿冒APP下架服务 — [product] 对仿冒APP进行调查取证并下架的服务
  - 钓鱼公众号监测服务 — [product] 监测微信公众号、小程序等钓鱼账号的服务
  - 钓鱼公众号冻结服务 — [product] 对钓鱼公众号进行冻结和内容处理的服务
  - IP侦测 — [concept] 通过IP地址侦测钓鱼网站的手段
  - 域名侦测 — [concept] 通过域名侦测钓鱼网站的手段
  - 爬虫侦测 — [concept] 使用爬虫技术侦测仿冒APP或钓鱼公众号的手段
  - 举报侦测 — [concept] 通过用户举报侦测钓鱼内容的手段
  - 域名冻结 — [concept] 冻结钓鱼网站域名的手段
  - 停止解析 — [concept] 停止域名解析以关停钓鱼网站的手段
  - 删除托管 — [concept] 删除钓鱼网站托管内容的手段
  - 页面替换 — [concept] 替换钓鱼网站页面内容的手段
  - 账号冻结 — [concept] 冻结钓鱼公众号账号的手段
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作

---BEGIN DOCUMENT---
## 02安全服务介绍
上文：试过程都在可以控制和调整的范围内，发现应用系统的安全弱点，提升服务安全能力
一站式反网络钓鱼安全服务，包含反钓鱼网站的发现和关停服务以及仿冒APP发现和下架服务
表格1：
列包括：等级、分级定义、适用系统。
等级为白云科技BAISAANC；分级定义为信息系统受到破坏后，会对公民、法人和其他组织的合法权益造成损害NCLL白山云BAISHAN但不损害国家安全、社会秩序和公共利益；适用系统为OUD不重要系统。
等级为第二级；分级定义为信息系统受到破坏后，会对公民、法人和其他组织的合法权益产生严重损禁止外害，或者对社会秩序和公共利益造成损害，但不损害国家安全；适用系统为一般重要系统。
等级为第三级；分级定义为信息系统受到破坏后，会对社会秩序和公共利益造成严重损害，或者对国家安全造成损害；适用系统为比较重要系统。
等级为斗技BAISH第四级HAN；分级定义为OUD信息系统受到破坏后，会对社会秩序和公共利益造成特别严重损害，或者对国家安全造成严重损害；适用系统为非常重要系统。
等级为第五级；分级定义为信息系统受到破坏后，会对国家安全造成特别严重损害；适用系统为极度重要系统。
## 钓鱼网站发现服务
发现内容：钓鱼网站、仿冒网站、侵权网站、诈骗网站等
发现手段：IP侦测、反查侦测、搜索侦测、 域名侦测、举报侦测、衍生侦测等
## 钓鱼网站关停服务
关停内容：定位追踪、调查取证、渠道投诉、 网站关停、持续监控、关停统计等
关停手段：域名冻结、停止解析、删除托管、页面替换等
## 仿冒APP发现服务
发现内容：仿冒APP、侵权APP、二次打包APP、木马APP、诈骗APP等
发现手段：搜索侦测、爬虫侦测、举报侦测、协查侦测等
## 仿冒APP下架服务
下架内容：调查取证、渠道投诉、应用下架、持续监控、下架统计等
下架手段：页面关闭、文件删除、内容更正、官方替换等
## 钓鱼公众号监测服务
发现内容：微信公众号、小程序、支付宝生活号、快手抖音账号等
发现手段：搜索侦测、爬虫侦测、举报侦测、协查侦测等
## 钓鱼公众号冻结服务
冻结内容：调查取证、渠道投诉、平台冻结、持续监控、冻结统计等
冻结手段：账号冻结、账号更正、内容删除、内容替换等
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
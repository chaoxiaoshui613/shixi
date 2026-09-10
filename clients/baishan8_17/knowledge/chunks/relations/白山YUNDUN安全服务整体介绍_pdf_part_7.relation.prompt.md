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

Document: 白山YUNDUN安全服务整体介绍.pdf [part 7]

Known glossary terms (extract relations ONLY between these):
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - 0day漏洞 — [concept] aliases=零日漏洞 0Day漏洞，指尚未公开的软件漏洞。
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 应急演练 — [product] 针对安全事件的应急响应演练服务。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 网站入侵 — [concept] 一种攻击类型，指网站系统被入侵
  - 网站钓鱼 — [concept] 一种攻击类型，指假冒网站进行钓鱼攻击
  - 病毒木马传播 — [concept] 一种攻击类型，指传播病毒或木马
  - 社会工程攻击 — [concept] aliases=社会工程学攻击,社工攻击 利用人的心理弱点进行探测、分析和欺骗的攻击方式
  - 应急演练服务 — [product] 组织模拟网络攻防场景的应急演练服务
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - 社会工程学 — [concept] 一种常见的渗透测试手段，利用人际交往获取信息。
  - 文档 — [concept] 文档文件，作为暴露面检测对象

---BEGIN DOCUMENT---
## 漏洞影响
• 挖掘到1个0DAY漏洞，可通过代码执行获取服务器权限
• 可通过越权查看和下载任意合同文档
表格：攻击类型 攻击描述 攻击危害 攻击影响 DDOS攻击 通过流量进行分布式攻击 非常大 严重 CC攻击 连接请求服务器资源耗尽 非常大 严重 数据窃取 拉取系统敏感信息数据 非常大 严重 域名劫持 劫持篡改域名信息 非常大 严重 负面舆论 发布网络安全负面舆论 非常大 严重 DNS劫持 劫持DNS服务器更改记录 大 高 网站入侵 网站系统入侵 大 高 网站钓鱼 假冒网站钓鱼构造攻击 大 高 病毒木马传播 病毒木马传播 大 高 社工攻击 社会工程学攻击 中 中
表格1：
列包括：攻击类型、攻击描述、攻击危害、攻击影响。
攻击类型为DDOS攻击；攻击描述为通过流量进行分布式攻击；攻击危害为非常大；攻击影响为严重。
攻击类型为CC攻击；攻击描述为连接请求服务器资源耗尽；攻击危害为非常大；攻击影响为严重。
攻击类型为数据窃取；攻击描述为拉取系统敏感信息数据；攻击危害为非常大；攻击影响为严重。
攻击类型为域名劫持；攻击描述为劫持篡改域名信息；攻击危害为非常大；攻击影响为严重。
攻击类型为负面舆论；攻击描述为发布网络安全负面舆论；攻击危害为非常大；攻击影响为严重。
攻击类型为DNS劫持；攻击描述为劫持DNS服务器更改记录；攻击危害为大；攻击影响为高。
攻击类型为网站入侵；攻击描述为网站系统入侵；攻击危害为大；攻击影响为高。
攻击类型为网站钓鱼；攻击描述为假冒网站钓鱼构造攻击；攻击危害为大；攻击影响为高。
攻击类型为病毒木马传播；攻击描述为病毒木马传播；攻击危害为大；攻击影响为高。
攻击类型为社工攻击；攻击描述为社会工程学攻击；攻击危害为中；攻击影响为中。
## 某国企集团 企集团
为了顺利进行二十大的网络安全保障，在22年网络安全宣传周期间，组织应急演练服务。模拟网络攻防场景，帮助安全人员了解常见的攻防流程，提高操作人员应急处理能力，熟悉问题排查、恢复、流程，降低真实事件中的应急处理时间，减少真实事件所产生的风险，同时可在演练的过程发现并完善应急处理机制。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
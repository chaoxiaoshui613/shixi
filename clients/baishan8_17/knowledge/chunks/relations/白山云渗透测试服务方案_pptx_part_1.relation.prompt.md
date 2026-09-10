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

Document: 白山云渗透测试服务方案.pptx [part 1]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 世界互联网大会 — [concept] 国际性互联网大会，YUNDUN参与其网络安保。
  - G20峰会 — [concept] 二十国集团峰会，YUNDUN参与其网络安保。
  - 世界健康大会 — [concept] 全球健康大会，YUNDUN参与其网络安保。
  - 金砖五国会议 — [concept] 金砖国家会议，YUNDUN参与其网络安保。
  - 进口博览会 — [concept] 中国国际进口博览会，YUNDUN参与其网络安保。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 大数据 — [concept] 用于安全分析的技术
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 云安全服务 — [concept] 基于云平台提供的安全防护服务
  - Anti-DDoS — [concept] 分布式拒绝服务攻击防护技术
  - 大数据安全 — [concept] 保护大数据环境中的数据安全
  - 智慧城市安全 — [concept] 针对智慧城市基础设施的安全防护
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 网络攻击 — [concept] 针对网络系统的恶意攻击行为
  - 互联网 — [concept] 全球性的计算机网络系统

---BEGIN DOCUMENT---
## **渗透测试服务解决方案**
白山云科技股份有限公司
目录
Contents
**01**
公司介绍
**02**
网络安全挑战和思考
**03**
渗透测试能力及服务方案
**04**
渗透测试实施过程
**05**
服务优势
**06**
案例分析
• - 01
• - 公司简介
• - 白山云科技
## **关于白山云盾（YUNDUN）**
白山云科技股份有限公司
贵州白山云科技股份有限公司是国内领先的专注于数据服务的云计算服务提供商。YUNDUN安全事业部专注于云安全服务、渗透测试等安全服务。
• - 白山云科技安全板块全资子公司YUNDUN创立于2011年，是新兴的智慧云安全服务商，致力于网络空间安全的观测、保护、治理。专注于Anti-DDoS、应用安全、大数据安全和智慧城市安全等领域，曾先后为93阅兵、三届世界互联网大会、G20峰会、世界健康大会、金砖五国会议、国际进口博览会等重大活动提供全方位网络安全保障。
• - 02
• - 网络安全挑战和思考
• - 白山云科技
## **网络安全挑战和思考**
安全事件频发，安全威胁升级
合规监管加强，监管压力变大
2022年2月，某公司2.1亿条简历数据被窃取
**01**
2022年2月，我国研究人员曝光美国国安局顶级后门
**02**
2022年4月，北京健康宝遭受境外网络攻击
**03**
2022年6月，学习通数据库疑泄露，1.7 亿数据被非法售卖
**04**
2022年7月，上海某机构数据库泄漏10亿公民数据
从法律层面明确网络运营者的相关职责，若发生安全事件不仅需要承担经济损失，更会面临法律风险。
**05**
靠以往堆砌安全防护产品被动地防御，难以抵御新的威胁，难以适应更严格的监管要求。需要主动的进行安全风险检测，提早进行威胁处置，防患于未然。
• - 03
• - 渗透测试能力及服务方案
• - 白山云科技
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
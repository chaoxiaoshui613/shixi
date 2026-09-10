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

Document: 08-云盾Web安全加速.pptx [part 1]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 纵深安全加速 — [concept] YUNDUN的产品理念，融合安全与加速。
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 智能边缘安全平台 — [product] YUNDUN融合的全球智能边缘安全平台。
  - 云安全服务平台 — [product] YUNDUN提供的云安全服务平台。
  - 抗DDoS服务 — [concept] 抵御分布式拒绝服务攻击的服务。
  - 公安部 — [concept] 中国的公安部门，负责网络安全等事务。
  - CNNVD — [acronym] aliases=中国国家信息安全漏洞库 中国国家信息安全漏洞库，权威漏洞信息源
  - SHCERT — [acronym] 国家应急响应中心上海分中心的技术支撑单位。
  - 公安部重大活动网络安保技术支撑单位 — [concept] 公安部授予的承担重大活动网络安全保障工作的单位称号。
  - 世界互联网大会 — [concept] 国际性互联网大会，YUNDUN参与其网络安保。
  - G20峰会 — [concept] 二十国集团峰会，YUNDUN参与其网络安保。
  - 世界健康大会 — [concept] 全球健康大会，YUNDUN参与其网络安保。
  - 金砖五国会议 — [concept] 金砖国家会议，YUNDUN参与其网络安保。
  - 进口博览会 — [concept] 中国国际进口博览会，YUNDUN参与其网络安保。
  - 安保突出贡献单位 — [concept] 进口博览会授予的荣誉称号。
  - 爬虫Bot — [concept] 网络爬虫机器人。
  - 黑客渗透 — [concept] 黑客对系统的渗透攻击。
  - 阻断 — [concept] 阻止请求通过的处置动作
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 上海云盾 — [product] 提供Web安全加速产品的公司
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 使命 — [concept] 企业使命
  - 愿景 — [concept] 企业愿景
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 边缘安全 — [concept] 边缘计算环境下的安全防护概念
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 云安全服务 — [concept] 基于云平台提供的安全防护服务
  - 抗DDoS — [concept] 分布式拒绝服务攻击防护能力
  - 互联网 — [concept] 全球性的计算机网络系统
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## ***互联网安全访问-Web安全加速***
**YUNDUN V7**
## **目录**
**YUNDUN简介**
**Web安全加速**
**资质荣誉与客户案例**
### **YUNDUN简介**
资质荣誉与客户案例
Web安全加速
## **YUNDUN简介**
上海云盾信息技术有限公司（YUNDUN），是专注于提供新一代安全产品和服务的创新创业企业。以**纵深安全加速**的产品理念，运用零信任安全思想，融合全球智能边缘安全平台，一站式解决数字业务的应用漏洞、黑客渗透、爬虫Bot、DDoS等安全威胁，满足合规要求，提高用户体验。
YUNDUN在国内最早提供了云安全服务平台，第一家提供不计量抗DDoS服务。始终坚持技术的自主创新研发，公司拥有一批在网络安全领域具有丰富经验的优秀人才，其中技术研发人员占比全员超过70%。目前已获得多项安全技术发明专利，产品通过公安部、CNNVD的权威认证，参与起草相关行业标准。
YUNDUN作为国家应急响应中心SHCERT技术支撑单位，持续为国家相关部门的网络安全通报预警工作提供支持。同时作为**“公安部重大活动网络安保技术支撑单位”**，承担了诸如世界互联网大会、G20峰会、世界健康大会、金砖五国会议、进口博览会等重大活动网络安全保障工作，获得了相关部门的高度认可并获授进口博览会“安保突出贡献单位”称号，承担了相应的社会责任。
截至目前，YUNDUN云安全服务平台日均阻断上亿次的Web漏洞威胁，拦截数十亿次的Bot请求，日均清洗DDoS峰值600Gbps以上，已成为国内该领域广受用户认可的安全服务平台。
### **企业文化**
**使命：** 构建数字世界的安全感
**愿景：** 为一千家卓越的组织提供连续五年的价值服务
**产品服务价值主张：** 始于合规，终于安全；始于信任，终于信赖
### **团队价值观**
**成就客户：** 创造客户价值，助力客户成功 **高效创新：** 协同高效，持续创新 **坦诚守信：** 坦率真诚，言出必践
**团队合作：** 心在一起，共享共担 **全力以赴：** 全情投入，追求卓越 **终身成长：** 拥抱挑战，不断迭代
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
You are a security domain fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples).

Use these predicate types:
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎

Rules:
1. subject MUST exactly match a term from the provided list — do not modify, combine, or invent terms
2. object can be a glossary term OR a short free-text description (max 30 chars)
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. Only extract facts with clear supporting text — don't invent
6. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive"}
]}

---

Document: 08-云盾Web安全加速.pptx [part 1] [subpart 1]

Known glossary terms (reference these as subjects):
  - YUNDUN — [product] 上海云盾信息技术有限公司推出的云安全服务平台，提供Web安全加速、DDoS防护、Bot管理等功能。
  - Web安全加速 — [concept] 一种将内容分发网络（CDN）加速与Web安全防护（如WAF、DDoS清洗）相结合的服务，在提升访问速度的同时保障业务安全。
  - 零信任安全 — [concept] 一种默认不信任任何访问者、需持续验证身份和权限的安全模型，常用于应对边界模糊的网络环境。
  - 纵深安全加速 — [concept] 云盾提出的安全理念，融合纵深防御与CDN加速，在多个层面部署防护措施并优化访问体验。
  - 智能边缘安全平台 — [concept] 将安全检测和防护能力部署在网络边缘节点、靠近用户侧的平台，能够就近清洗攻击并加速正常流量。
  - DDoS — [acronym] 分布式拒绝服务攻击，攻击者控制大量机器向目标发送请求，使其资源耗尽而无法提供正常服务。
  - 抗DDoS — [concept] 用于抵御DDoS攻击的防护能力，通常通过流量检测和清洗实现。
  - 爬虫Bot — [concept] 自动执行网络任务的程序，恶意爬虫可抓取数据、刷量或扫描漏洞，需进行识别和管理。
  - 不计量抗DDoS — [jargon] 不限制攻击流量大小、不按峰值流量计费的抗DDoS服务模式，攻击再大也不会因计量而停止防护。
  - 黑客渗透 — [concept] 攻击者利用漏洞或口令猜测等方式渗透进入目标系统内部的过程，常以接管系统或窃取数据为目标。
  - CNNVD — [acronym] 中国国家信息安全漏洞库，负责收集、验证和发布安全漏洞信息。
  - SHCERT — [acronym] 上海地区网络安全应急响应技术支撑中心，负责安全事件监测、通报和应急响应工作。
  - 安全加速 — [concept] 将安全防护能力（如WAF、DDoS清洗）与CDN加速服务结合，在加速的同时保障安全。
  - 云盾 — [product] 阿里云推出的云安全产品系列，涵盖DDoS防护、Web应用防火墙等多种安全能力，品牌名常直接用于指代其Web安全加速服务。
  - 阻断 — [concept] 直接拒绝请求访问，是安全防护中最常见的拦截方式。

---BEGIN DOCUMENT---
## ***互联网安全访问-Web安全加速***
**YUNDUN V7**

## **目录**
**YUNDUN简介** **Web安全加速** **资质荣誉与客户案例**

### **YUNDUN简介**
资质荣誉与客户案例 Web安全加速

## **YUNDUN简介**
上海云盾信息技术有限公司（YUNDUN），是专注于提供新一代安全产品和服务的创新创业企业。以**纵深安全加速**的产品理念，运用零信任安全思想，融合全球智能边缘安全平台，一站式解决数字业务的应用漏洞、黑客渗透、爬虫Bot、DDoS等安全威胁，满足合规要求，提高用户体验。 YUNDUN在国内最早提供了云安全服务平台，第一家提供不计量抗DDoS服务。始终坚持技术的自主创新研发，公司拥有一批在网络安全领域具有丰富经验的优秀人才，其中技术研发人员占比全员超过70%。目前已获得多项安全技术发明专利，产品通过公安部、CNNVD的权威认证，参与起草相关行业标准。 YUNDUN作为国家应急响应中心SHCERT技术支撑单位，持续为国家相关部门的网络安全通报预警工作提供支持。同时作为**“公安部重大活动网络安保技术支撑单位”**，承担了诸如世界互联网大会、G20峰会、世界健康大会、金砖五国会议、进口博览会等重大活动网络安全保障工作，获得了相关部门的高度认可并获授进口博览会“安保突出贡献单位”称号，承担了相应的社会责任。 截至目前，YUNDUN云安全服务平台日均阻断上亿次的Web漏洞威胁，拦截数十亿次的Bot请求，日均清洗DDoS峰值600Gbps以上，已成为国内该领域广受用户认可的安全服务平台。

### **企业文化**
**使命：** 构建数字世界的安全感 **愿景：** 为一千家卓越的组织提供连续五年的价值服务 **产品服务价值主张：** 始于合规，终于安全；始于信任，终于信赖

### **团队价值观**
**成就客户：** 创造客户价值，助力客户成功 **高效创新：** 协同高效，持续创新 **坦诚守信：** 坦率真诚，言出必践 **团队合作：** 心在一起，共享共担 **全力以赴：** 全情投入，追求卓越 **终身成长：** 拥抱挑战，不断迭代

## **发展历程大事记**
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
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

Document: 08-云盾Web安全加速.pptx [part 1]

Known glossary terms (reference these as subjects):
  - YUNDUN — [product] 上海云盾信息技术有限公司推出的云安全服务平台，提供Web安全加速、DDoS防护、Bot管理等功能。
  - Web安全加速 — [concept] 一种将内容分发网络（CDN）加速与Web安全防护（如WAF、DDoS清洗）相结合的服务，在提升访问速度的同时保障业务安全。
  - 零信任安全 — [concept] 一种默认不信任任何访问者、需持续验证身份和权限的安全模型，常用于应对边界模糊的网络环境。
  - 纵深安全加速 — [concept] 云盾提出的安全理念，融合纵深防御与CDN加速，在多个层面部署防护措施并优化访问体验。
  - 智能边缘安全平台 — [concept] 将安全检测和防护能力部署在网络边缘节点、靠近用户侧的平台，能够就近清洗攻击并加速正常流量。
  - DDoS — [acronym] 分布式拒绝服务攻击，攻击者控制大量机器向目标发送请求，使其资源耗尽而无法提供正常服务。
  - 抗DDoS — [concept] 用于抵御DDoS攻击的防护能力，通常通过流量检测和清洗实现。
  - 云WAF — [concept] 部署在云端的Web应用防火墙，通过DNS或反向代理接入，无需用户维护硬件，规则可实时更新。
  - 爬虫Bot — [concept] 自动执行网络任务的程序，恶意爬虫可抓取数据、刷量或扫描漏洞，需进行识别和管理。
  - CDN — [acronym] 内容分发网络，通过将内容缓存到边缘节点，让用户就近获取资源，提升网站响应速度。
  - IPv4/IPv6双栈 — [concept] 在同一网络设备上同时启用IPv4和IPv6协议，保证不同协议下的用户都能访问服务。
  - 替身安全 — [jargon] 将源站IP隐藏，使用云节点作为“替身”对外响应，使攻击无法直达源服务器的防护方式。
  - BGP代播 — [concept] 通过BGP路由通告将受攻击的IP段切换到清洗设备，由云端代为广播和过滤流量，常用于超大流量DDoS防护。
  - 清洗中心 — [concept] 专门对DDoS攻击流量进行识别和过滤的数据中心或机房，清洗后的洁净流量再返回源站。
  - 不计量抗DDoS — [jargon] 不限制攻击流量大小、不按峰值流量计费的抗DDoS服务模式，攻击再大也不会因计量而停止防护。
  - 洁净流量 — [jargon] 经过流量清洗和过滤后的正常请求流量，可以安全回源到服务器。
  - 主机安全卫士 — [product] 云盾团队早期发布的免费主机安全防护软件，用于服务器层面的安全加固和防护。
  - 太极抗D — [product] 云盾发布的新一代云抗DDoS产品，用于应对大规模DDoS攻击。
  - 红网卫士 — [product] 云盾发布的新一代云WAF产品，通过云端规则和防护能力保护Web应用。
  - 黑客渗透 — [concept] 攻击者利用漏洞或口令猜测等方式渗透进入目标系统内部的过程，常以接管系统或窃取数据为目标。
  - CNNVD — [acronym] 中国国家信息安全漏洞库，负责收集、验证和发布安全漏洞信息。
  - SHCERT — [acronym] 上海地区网络安全应急响应技术支撑中心，负责安全事件监测、通报和应急响应工作。
  - API — [acronym] 应用程序接口，软件系统之间交互的接口，常成为网络攻击的目标。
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
2019年 荣获公安部国家重大活动网络安全保卫技术支撑单位 贵州白山云科技股份有限公司全资收购上海云盾，双方强强联合，达成产品、销售、公司治理的战略合作。 融合白山云全球节点资源，发布新一代纵深安全加速产品矩阵-上线YUNDUN V6.0云平台 融合白山云全网30Tb带宽能力，全线产品不计量全力抗DDoS服务

### **2010至2019**
2016年 上线YUNDUN V4.0 发布新一代云抗D产品-太极抗D 首家获得《网站云安全防御产品销售许可证》 参与G20峰会网络安保，为数千家政府企事业单位提供服务，获得无数好评； 作为唯一的云安全厂商参与全球健康大会网络安保服务； 2013年 上线YUNDUN V2.0； 实现国内单点200G清洗能力，在华东建设数个清洗中心 2017年 上线YUNDUN V5.0 通过GB/T22080-2016/ISO/IEC27001:2013 获得高新技术企业认证 获得中华人民共和国增值电信业务经营许可证 YUNDUN云平台通过信息系统安全等级保护三级认证 荣获上海市网络安全等级保护工作先进单位 做为首届进口博览会唯一云安全服务商，圆满完成安保服务，荣获突出贡献奖 2015年 上线YUNDUN V3.0 发布新一代云WAF产品-红网卫士 通过GBT19001-2008/ISO9001:2008 参与起草《信息安全技术 网站云安全防御产品安全检测条件》行业标准 参与世界互联网大会网络安保，为智慧乌镇互联网业务提供服务 2010年 云盾创始团队发布免费云盾防火墙软件（主机安全卫士）； 梦想起航，2011年成立上海云盾信息技术有限公司； 上线YUNDUN V1.0，提供免费一站式网站安全加速云服务

## **目录**
**YUNDUN简介** **Web安全加速** **资质荣誉与客户案例**

### **Web安全加速**
Web/API一站式安全加速服务，IPv4/IPv6双栈自适应，赋能企业数字化转型建设，护航数字业务。

### **YUNDUN简介**
资质荣誉与客户案例

## **云平台全景技术架构**
异常流量 正常流量 BGP代播 软件定义 智能主动 贴合业务 **Web安全加速** **替身安全** **全网健壮云资源 构筑安全新边界** DDoS/CC 爬虫Bot 正常访客（CDN） 黑客渗透 Web/API 智能边缘安全平台 洁净流量 源服务器 **Web安全加速**

## **Web安全加速**
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
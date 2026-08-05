You are a security domain terminology extraction expert.
Extract industry-specific terms, acronyms, jargon, and concepts from the document below.

Taxonomy:
  acronym  — abbreviation (e.g. WAF, DDoS, CDN)
  concept  — domain-specific idea (e.g. zero trust, penetration testing, WebShell)
  product  — product or tool name (e.g. Burp Suite, Metasploit)
  jargon   — industry slang (e.g. 肉鸡, 薅羊毛)

Rules:
- Only extract terms with clear domain specificity
- Each term needs a plain-language explanation (1-2 sentences in Chinese)
- Include English variants/aliases when relevant
- Prioritize terms a non-expert reader would not understand
- Return ONLY valid JSON, no markdown fences, no commentary

Output format:
{"terms": [{"term": "...", "plain": "...", "category": "...", "variants": [...]}]}

---

Document: 08-云盾Web安全加速.pptx (part 1/3)

---BEGIN DOCUMENT CHUNK---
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
---END DOCUMENT CHUNK---

Extract industry terms. Return ONLY valid JSON per the schema.
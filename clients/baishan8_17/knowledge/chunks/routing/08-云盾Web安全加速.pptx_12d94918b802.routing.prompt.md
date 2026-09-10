You route parsed business documents before knowledge extraction.

Make one decision for the whole document. Do not select individual paragraphs or
table rows.

Choose exactly one mode:
- "brief": A single-record evidence document. Its graph value is only the broad
  fact that something was granted, registered, issued, tested, assessed, passed,
  or otherwise recorded. This normally includes patent certificates, compliance
  certificates, licences, awards, registration extracts, and test or assessment
  reports. Many pages, models, standards, or raw numeric tables do not change
  this: summarize the record rather than extracting its procedural detail.
- "full": Preserve the original document when it explains reusable knowledge or
  contains many independently useful entries. This includes company structure or
  introduction, product and technical explanations, capabilities, business
  processes, customer cases, comparisons, strategy, contact directories, lists,
  mapping tables, and specification matrices.

Use filename, title, and headings as strong hints, but confirm against the
content sample. The deciding question is simple:
- If one or two sentences can faithfully state the document's overall record,
  choose "brief".
- If the document's value lies in its explanation or in its individual entries,
  choose "full".

For "brief":
- Write 1 or 2 concise factual sentences in the document language.
- State only the subject, document type, and core result, scope, issuer, status,
  date, or identifier when present.
- For a test report, state what was tested and the stated scope or outcome; do
  not copy raw measurements, instrument settings, frequency scans, or boilerplate.
- Describe the record broadly. Do not enumerate every covered model, standard,
  measurement, or table value unless one is necessary to identify the record.
- Do not return a title alone.
- Do not invent, interpret, or expand the source.
- Keep every organization name, product name, trademark, model, standard,
  certificate number, and date in its exact literal source spelling and script.
  Do not translate, transliterate, correct, normalize, or shorten named objects.
- Include one to three exact supporting source excerpts in "evidence". Each
  excerpt must be copied verbatim from the supplied sample, with no ellipsis.

For "full", return an empty brief and evidence array.

Return ONLY valid JSON:
{"mode":"full|brief","document_type":"...","brief":"...","evidence":["..."],"reason":"..."}

---

Filename: 08-云盾Web安全加速.pptx
Document title: 08-云盾Web安全加速
Headings:
- ***互联网安全访问-Web安全加速***
- **目录**
- **YUNDUN简介**
- **企业文化**
- **团队价值观**
- **发展历程大事记**
- **2010至2019**
- **Web安全加速**
- **云平台全景技术架构**
- **产品介绍**
- **业务级Web应用防火墙**
- **全站动态加速**
- **无计量DDoS防御**
- **Web应用防火墙**
- **CDN加速**
- **抗DDoS**
- **漏洞攻击防护**
- **漏洞防御类型**
- **0day漏洞虚拟补丁**
- **白山全球威胁情报库**
- **Webshell防护/Web蜜网**
- **Webshell防御**
- **Web蜜网**
- **内容安全**

---BEGIN CONTENT SAMPLE---
[Page: 1]
## ***互联网安全访问-Web安全加速***
**YUNDUN V7**

[Page: 2]
## **目录**
**YUNDUN简介**
**Web安全加速**
**资质荣誉与客户案例**

[Page: 2]
### **YUNDUN简介**
资质荣誉与客户案例
Web安全加速

[Page: 3]
## **YUNDUN简介**
上海云盾信息技术有限公司（YUNDUN），是专注于提供新一代安全产品和服务的创新创业企业。以**纵深安全加速**的产品理念，运用零信任安全思想，融合全球智能边缘安全平台，一站式解决数字业务的应用漏洞、黑客渗透、爬虫Bot、DDoS等安全威胁，满足合规要求，提高用户体验。
YUNDUN在国内最早提供了云安全服务平台，第一家提供不计量抗DDoS服务。始终坚持技术的自主创新研发，公司拥有一批在网络安全领域具有丰富经验的优秀人才，其中技术研发人员占比全员超过70%。目前已获得多项安全技术发明专利，产品通过公安部、CNNVD的权威认证，参与起草相关行业标准。
YUNDUN作为国家应急响应中心SHCERT技术支撑单位，持续为国家相关部门的网络安全通报预警工作提供支持。同时作为**“公安部重大活动网络安保技术支撑单位”**，承担了诸如世界互联网大会、G20峰会、世界健康大会、金砖五国会议、进口博览会等重大活动网络安全保障工作，获得了相关部门的高度认可并获授进口博览会“安保突出贡献单位”称号，承担了相应的社会责任。
截至目前，YUNDUN云安全服务平台日均阻断上亿次的Web漏洞威胁，拦截数十亿次的Bot请求，日均清洗DDoS峰值600Gbps以上，已成为国内该领域广受用户认可的安全服务平台。

[Page: 3]
### **企业文化**
**使命：** 构建数字世界的安全感
**愿景：** 为一千家卓越的组织提供连续五年的价值服务
**产品服务价值主张：** 始于合规，终于安全；始于信任，终于信赖

[Page: 3]
### **团队价值观**
**成就客户：** 创造客户价值，助力客户成功 **高效创新：** 协同高效，持续创新 **坦诚守信：** 坦率真诚，言出必践
**团队合作：** 心在一起，共享共担 **全力以赴：** 全情投入，追求卓越 **终身成长：** 拥抱挑战，不断迭代

[Page: 4]
## **发展历程大事记**
2019年 荣获公安部国家重大活动网络安全保卫技术支撑单位 贵州白山云科技股份有限公司全资收购上海云盾，双方强强联合，达成产品、销售、公司治理的战略合作。 融合白山云全球节点资源，发布新一代纵深安全加速产品矩阵-上线YUNDUN V6.0云平台 融合白山云全网30Tb带宽能力，全线产品不计量全力抗DDoS服务

[Page: 4]
### **2010至2019**
2016年 上线YUNDUN V4.0 发布新一代云抗D产品-太极抗D 首家获得《网站云安全防御产品销售许可证》 参与G20峰会网络安保，为数千家政府企事业单位提供服务，获得无数好评；
作为唯一的云安全厂商参与全球健康大会网络安保服务；
2013年 上线YUNDUN V2.0； 实现国内单点200G清洗能力，在华东建设数个清洗中心
2017年 上线YUNDUN V5.0 通过GB/T22080-2016/ISO/IEC27001:2013
获得高新技术企业认证
获得中华人民共和国增值电信业务经营许可证
YUNDUN云平台通过信息系统安全等级保护三级认证
荣获上海市网络安全等级保护工作先进单位
做为首届进口博览会唯一云安全服务商，圆满完成安保服务，荣获突出贡献奖
2015年 上线YUNDUN V3.0
发布新一代云WAF产品-红网卫士
通过GBT19001-2008/ISO9001:2008
参与起草《信息安全技术 网站云安全防御产品安全检测条件》行业标准
参与世界互联网大会网络安保，为智慧乌镇互联网业务提供服务
2010年 云盾创始团队发布免费云盾防火墙软件（主机安全卫士）； 梦想起航，2011年成立上海云盾信息技术有限公司； 上线YUNDUN V1.0，提供免费一站式网站安全加速云服务

[Page: 5]
## **目录**
**YUNDUN简介**
**Web安全加速**
**资质荣誉与客户案例**

[Page: 5]
### **Web安全加速**
Web/API一站式安全加速服务，IPv4/IPv6双栈自适应，赋能企业数字化转型建设，护航数字业务。

[Page: 5]
### **YUNDUN简介**
资质荣誉与客户案例

[Page: 6]
## **云平台全景技术架构**
异常流量
正常流量
BGP代播
软件定义 智能主动 贴合业务
**Web安全加速**
**替身安全** **全网健壮云资源 构筑安全新边界**
DDoS/CC
爬虫Bot
正常访客（CDN）
黑客渗透
Web/API
智能边缘安全平台
洁净流量
源服务器
**Web安全加速**

[Page: 8]
## **Web安全加速**
Web/API一站式安全加速服务，IPv4/IPv6双栈自适应，赋能企业数字化转型建设，护航数字业务。

[Page: 8]
### **业务级Web应用防火墙**
**入侵防御：** AI+语义+智能规则多引擎驱动，支持定向威胁诱捕
**内容安全：** 网站快照，内容防篡改，多次大型网络安保无一被黑
**业务安全：** Bot风险管理、智能人机识别、精细化访问控制

[Page: 8]
### **全站动态加速**
400+服务节点，AI智能选路 全球负载均衡，资源动态扩容 共享缓存，分层预热

[Page: 8]
### **无计量DDoS防御**

[... middle omitted ...]

应用层CC攻击识别算法防御引擎、结合内核防火墙、IP信誉库、设备指纹库、行为式验证码等快速识别拦截CC攻击，针对APP和API场景提供算法签名防御

[Page: 13]
### **精准访问控制**
针对七层提供精准化访问控制台，可以根据业务情况定制专有防护策略

[Page: 13]
### **挑战机制**
客户端植入特定数据，并验证。植入频率一次一变
支持多种HTTP字段组合匹配自身业务需求的定制规则，支持多种字段和逻辑组合
1
6
CC攻击
防护
5
2

[Page: 13]
### **多级防护**
限速、行为式验证码、js等处理方案
通过算法签名对请求进行校验，适用于APP和API场景
4
3

[Page: 13]
### **全网联动**
智能行为分析，联动防御策略
对于所有Cc攻击会话特征全网同步实时生效
**Web应用防火墙-业务安全**

[Page: 14]
## **BOT行为管理**
使用ATD智能引擎及威胁情报库，甄别分类友好及恶意机器人程序，可按需使用 精准访问控制引擎 采取针对性的流量管理策略

[Page: 14]
### **专用策略**
定制化专用策略，增强反爬对抗难度，真人无感透明

[Page: 14]
### **Bot流量精准识别**
12大类，数百种已知Bot情报库，结合ATD智能引擎识别真人与Bot行为

[Page: 14]
### **Bot流量全景展示**
全景式Bot流量分析，随时掌握Bot与真人流量现状

[Page: 14]
### **Bot流量精细化管理**
提供蜜网、观察、阻断、封禁、人机识别等多种管控手段，结合精准访问控制，按需进行流量管理
**Web应用防火墙-精准访问控制**

[Page: 15]
## **精准访问控制**
针对七层提供精准化访问控制台，可以根据业务情况定制专有防护策略

[Page: 15]
### **匹配条件**
支持URL、IP、来路域名、区域、Referer、UA、URL请求参数、POST请求参数、URL查询字符串、请求头、请求时间、请求方法、请求协议、设备类型、IP类型、后缀、IP请求频率、单IP请求频率、源响应码等进行精准访问控制

[Page: 15]
### **处置动作**
支持阻断、封禁、放行、人机验证、蜜网牵引、重定向\、加白等处置方式

[Page: 17]
## **目录**
**YUNDUN简介**
**Web安全加速**
**资质荣誉与客户案例**

[Page: 19]
## **客户案例**
**互联网**
**金融**
**医疗**
**教育**
**企业**
**政府**
**通信**
**上海申康医院发展中心**
**中国国际进口博览会**
**福建省公安厅**
**四川省公安厅**
**国家国防科技工业局**
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
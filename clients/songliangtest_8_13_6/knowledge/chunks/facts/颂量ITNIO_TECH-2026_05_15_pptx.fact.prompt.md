You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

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
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like.
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. For an explicit public contact endpoint written as 'label: value', emit a has_contact fact. Keep the label and exact value together as the object; contact endpoints may become entities.
   Only an explicit public contact endpoint written as 'label: value' may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
6. Only extract facts with clear supporting text — don't invent
7. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: 颂量ITNIO TECH-2026.05.15.pptx

Known glossary terms (reference these as subjects):
  - 颂量ITNIOTECH — [product] aliases=ITNIOTECH,颂量,颂量ITNIO 颂量（ITNIO TECH）品牌名称，指代该公司的产品与服务。
  - CPaaS平台 — [concept] aliases=CPaaS,一站式CPaas平台 通信平台即服务，提供短信、语音等通讯能力的云平台
  - 国际短信 — [product] 一种跨国短信发送服务，属于通讯产品。
  - 短信验证码 — [product] 通过短信发送的验证码服务，用于身份验证。
  - 通知短信 — [product] 用于向用户发送通知类信息的短信服务
  - 营销短信 — [product] 用于营销推广的短信服务类型。
  - 双向短信 — [product] 支持用户上行和企业下行双向消息传输的短信服务
  - 国际语音 — [product] 一种跨国语音通话服务，属于通讯产品。
  - 云呼叫中心 — [product] 基于云的呼叫中心服务，支持人工和自动外呼。
  - 语音群呼 — [product] 批量外呼服务，支持群呼后发送短信和转接人工。
  - DID全球虚拟号码 — [product] aliases=DID号码 全球虚拟电话号码服务，支持主叫和被叫。
  - AI语音 — [product] 使用AI机器人代替人工进行电话对话的服务。
  - 语音验证码 — [product] 通过语音电话播报的验证码，用于身份验证
  - API — [concept] aliases=API接入方式 应用程序编程接口，用于开发者调用服务
  - 智能路由 — [concept] aliases=智能路由调度 平台功能，用于优化通信路由。
  - 分布式加密存储 — [concept] 分布式架构下的加密数据存储方式
  - 云通讯 — [concept] 基于云计算的通信服务
  - 出海企业 — [concept] 面向海外市场拓展业务的企业
  - 运营商直连 — [concept] aliases=运营商直连通道 与运营商直接连接的通信资源通道。
  - 断网自动重连 — [concept] aliases=断网重连 平台功能，网络断开后自动重连。
  - 防盗刷 — [concept] 防止恶意刷取或滥用的机制
  - Sender-ID — [concept] 短信发送者标识，用于品牌展示。
  - 技威时代 — [product] aliases=GWELLTIMES,GWELTIMES,技威时代GWELLTIMES 客户公司名称，专注于移动互联智能安全产品。
  - 智能摄像头 — [product] 具备智能功能的摄像头产品
  - 可视门铃 — [product] 具备可视功能的门铃产品
  - 智能泛光灯 — [product] 具备智能功能的泛光灯产品
  - BigSeller — [product] aliases=店小秘ERP 店小秘旗下专为东南亚卖家打造的本土电商ERP产品。
  - 本土电商ERP — [concept] aliases=ERP 专为特定地区卖家设计的电商企业资源计划系统。
  - 商品采集刊登 — [concept] aliases=产品刊登 电商ERP中的商品采集和刊登功能
  - 订单处理 — [concept] 电商ERP中用于处理订单的功能。
  - 进销存 — [concept] aliases=进销存管理 电商ERP中用于进货、销售和库存管理的功能。
  - 澎贝数科 — [product] aliases=PalmPay,澎贝数科PalmPay 服务于非洲用户的电子支付平台，金融科技企业。
  - 电子支付平台 — [concept] 提供电子支付服务的平台。
  - 数字化营销服务 — [concept] 利用数字技术进行的营销服务。
  - VASP证书 — [concept] aliases=菲律宾VASP证书 菲律宾虚拟资产服务提供商证书，行业认证。
  - 印度尼西亚PSE证书 — [jargon] aliases=PSE证书 印度尼西亚PSE证书，行业认证。
  - ISO27001信息安全管理体系认证 — [jargon] aliases=ISO27001 信息安全管理体系的国际标准认证。
  - ISO9001质量管理体系认证 — [jargon] aliases=ISO9001 质量管理体系的国际标准认证。
  - 深圳市颂量科技有限公司 — [product] 颂量ITNIO TECH的注册公司全称。
  - 加密存储 — [concept] 平台数据加密存储功能。
  - SIP中继 — [concept] SIP协议的中继服务，用于语音通信。
  - 自动生成统计报表 — [concept] 平台功能，自动生成统计报表。
  - 跨境电商 — [concept] 行业类别，指跨境电子商务。
  - 金融科技 — [concept] 行业类别，指金融与科技结合。
  - 社交泛娱乐 — [concept] 行业类别，指社交和泛娱乐领域。
  - 采集搬家 — [concept] 电商ERP中用于商品采集和迁移的功能。
  - 电子支付 — [concept] 通过电子方式进行的支付服务。
  - 转账汇款 — [concept] 通过电子方式进行的转账和汇款服务。
  - 中国通信企业协会会员单位 — [jargon] 中国通信企业协会的会员单位资格。
  - 云安全联盟大中华区会员单位 — [jargon] 云安全联盟大中华区的会员单位资格。
  - 深圳市跨境电子商务协会理事单位 — [jargon] 深圳市跨境电子商务协会的理事单位资格。
  - 手机话费及流量充值 — [contact] 为手机充值话费和流量的服务。

---BEGIN DOCUMENT---
## **颂量ITNIO TECH**
**深圳市颂量科技有限公司**
**www.itniotech.cn**
01
公司介绍
03
行业案例
02
产品服务
04
我们的优势
## **一、 公司介绍**
**颂量ITNIO TECH**拥有一支深耕行业近20年的核心团队，员工人数高达600+人，其中研发团队250+人、策略运营团队150+人，专注于为全球出海企业提供一站式多渠道**智能验证、营销及通知解决方案**。我们融合了**国际短信、国际语音、DID全球虚拟号码、云呼叫中心**等多个主流通讯渠道，助力出海企业轻松连接全球。
目前，颂量已为跨境电商、金融科技、社交娱乐、国际物流等行业的5,000余家企业提供服务，与店小秘**BigSeller**、技威时代、澎贝数科PalmPay等行业知名企业都达成了合作。
### **20年**
**云通讯行业沉淀**
### **600+团队**
**产研占比达40%**
### **10+**
**全球分支机构**
### **7\*24\*365**
**专业客户服务**
### **5,000+**
**全球服务企业**
### **200+**
**服务国家和地区**
03
## **二、 产品服务**
ITNIO TECH产品和服务
### **语音产品**
短信验证码
营销短信
通知短信
双向短信
DID全球虚拟号码
云呼叫中心
语音验证码
语音群呼
AI语音
行业应用
银行金融
出海游戏
出海教育
国际物流
社交泛娱乐
跨境电商
手机终端制造
04
## **2.1 国际短信**
**产品**
**服务特色**
**短信验证码**
优化路由设置，让身份验证更高效
**通知短信**
在恰当的时机给客户和目标人群发送短信通知提醒
**应用场景**
**对接方式**
用户注册/身份确认/找回密码/随机密码/交易确认等
API
服务通知/物流通知/支付通知/活动确认/系统通知/会员关怀等
API/开箱即用
**营销短信**
多种通道精准触达目标客户群体
**双向短信**
双向消息传递，以安全、私密、双向的方式建立客户联系
API/开箱即用
推广获客/新品上市/活动促销/二次营销等
预约确认/客户反馈/信息收集等
API/开箱即用
05
## **2.2 国际语音**
**产品**
**服务特色**
**应用场景**
**云呼叫中心**
网页端话机，人工拨打电话或系统自动外呼号码人工接听外呼成功的通话
双向沟通
客户服务/营销推广客服调研等
**语音群呼**
自行上传的录音文件进行批量外呼，支持群呼后发送短信和转接人工
用于单向通知
营销拉新/活动推广/消息通知类等
**DID号码**
“号码自带线路”
指定固定号码作为呼叫的外显和接听号码
支持主/被叫
营销推广/售后（技术咨询与客诉等）
**AI语音**
机器人代替人工打电话，与客户对话，触发提前设置好的意向设置，在后台形成意向数据。
**语音验证码**
通过语音电话的形式播报验证码
智能客服/精准营销/客户回访等
身份验证
注册/密码找回等
**对接方式**
SIP/API/开箱即用
API/开箱即用
SIP/API/开箱即用
SIP/API/开箱即用
API
06
## **2.3 一站式CPaas平台**
**颂量ITNIO TECH一站式CPaaS平台**，将**短信、语音**等多种通信渠道集合在一起，为企业提供**智能认证、营销推广**和**信息通知**等云通讯解决方案。
智能路由调度
断网重连
防盗刷和预警机制
加密存储
SIP中继
自动生成统计报表
支持API接入方式
07
### **语音验证码**
**短信、语音**
**智能切换验证方式**
**智能调度**
**多通道**
**智能简化对接代码**
**注册/登录**
**智能验证 高效稳定**
**信息认证**
**身份验证**
**支付确认**
08
## **三. 行业案例**
......
### **主要行业**
金融科技
跨境电商
出海游戏
社交泛娱乐
国际物流
终端制造
09
## **3.1 行业案例-技威时代**
**客户**：**技威时代 GWELLTIMES**
**行业**：互联网科技
**概况**：成立于2012年，致力于**移动互联智能安全产品及解决方案**研发，产品主要为智能摄像头、可视门铃、智能泛光灯等，服务遍布**全球209个国和地区**，公司旗下**App**有看头**用户超过8000万**。
方案应用
**应用区域：东南亚地区**
短信验证码
营销短信
通知短信
**颂量方案**：
达成效果
• - 通过品牌专属Sender-ID发送信息，培养用户心智，**提升品牌影响力**；
• - 应用颂量营销短信进行新品推广，**新品触达范围更广**；
• - 使用颂量短信验证码，**东南亚各国回填率提升至80%以上**。
10
## **3.1 行业案例-BigSeller**
**客户**：**BigSeller**
**行业**：跨境电商
**概况**：店小秘旗下**专为东南亚卖家打造的本土电商ERP**，主要为卖家提供采集搬家、产品刊登、订单处理、进销存管理等多服务，目前**年处理订单量超15亿**，年处理订单交易额超过**134亿美金**。
方案应用
**应用区域：东南亚地区**
短信验证码
**颂量方案**：
达成效果
• - 颂量短信验证码，留存更多真实用户数据和信息，用户**数据真实性提高60%**；
• - 通过电话与用户沟通，**二次沟通的成功率提高至80%**。
11
## **3.1 行业案例-澎贝数科PalmPay**
**客户**：**澎贝数科PalmPay**
**行业**：金融科技
**概况**：**服务于非洲用户的电子支付平台**，非洲增长最快的金融科技企业，提供电子支付、转账汇款、手机话费及流量充值、水电煤及有线电视缴费等服务，满足多方位支付需求并提供**数字化营销服务**。
方案应用
**应用区域：非洲全区域**
短信（验证码、营销、通知）
语音验证码
云呼叫中心
语音群呼
**颂量方案**：
达成效果
短信+语音结合，**验证信息回填率提高至80%**；
语音群呼向客户传递营销/通知信息，**催收/营销效率提升**，**节省人工外呼成本**；
借助颂量通讯资源，信息触达范围更广，**满足**更多**偏远地区通信需求**。
12
**e7d195523061f1c0859b7cdd7aa4ed7f59b9c7161f3af37f0BDF2582CD93AA24E9018C3B25F5385FA56D470EC8B0305D4B45E7D748633E730D153E6489994AF4EF700BA2C800A5572795684B1ADA125391FD79B07F4543FC4BEB9F1C00A2FE5470F894C326760DEDFCF3C6CF2D3811A734E5F127DC9578D344C30CC4257ED74204D186F495224879**
**四、 我们的优势**
**20年云通讯行业沉淀**
核心团队深耕行业近20年，深刻洞察主流出海市场政策和需求
**01**
**全球优质通信资源**
集合近1000家运营商资源，快速匹配需求
**03**
**高效、安全的CPaaS平台**
集合短信、语音等服务，多区域多节点分布式加密存储
**05**
我们的优势
**02**
**10多个全球分支机构**
业务覆盖全球200+国家和地区
**04**
**重点国家直连资源**
东南亚、中东、南美洲、非洲等热门出海市场100+直连资源
**06**
**7/24/365·客户服务**
顾问式客户服务快速解决问题
13
## **4.1 全球10余个分支机构**
颂量的总部坐落于中国创新之都深圳，目前已在香港、美国、新加坡、菲律宾、印度尼西亚、尼日利亚等**10多个**国家和地区设立了**分支机构**。
**亚洲**
深圳、香港（中国）
新加坡
雅加达（印尼）
北宁（越南）
马尼拉（菲律宾）
达卡（孟加拉）
曼谷（泰国）
印度
**北美洲**
洛杉矶（美国）
圣保罗（巴西）
**非洲**
内罗毕（肯尼亚）
拉格斯（尼日利亚）
14
## **4.2 500+优质通信资源**
**颂量集合全球近1000家优质通信资源，快速为出海企业匹配所需通信资源。**
**重点优势资源国家与地区**
**（运营商直连通道）**
**东南亚**
印尼、越南、菲律宾、泰国
**中东**
沙特、阿联酋、土耳其
**拉美**
墨西哥、巴西、秘鲁、哥伦比亚
**非洲**
尼日利亚、肯尼亚、加纳、埃及
**南亚**
印度、孟加拉、巴基斯坦
......
仅展示部分案例
15
## **4.3 荣誉和行业认证**
**菲律宾VASP证书**
**印度尼西亚PSE证书**
**ISO27001信息安全管理体系认证**
**ISO9001质量管理体系认证**
**中国通信企业协会会员单位**
**云安全联盟大中华区会员单位**
**深圳市跨境电子商务协会理事单位**
16
CONTACT
深圳市颂量科技有限公司
深圳市龙华区利金城科技工业园T2座21楼
marketing@itniotech.com
400-999-8488
www.itniotech.cn
17
值得信赖的国际
智能验证解决方案提供商
*全球短信语音服务引领者*
THANK YOU！
18
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
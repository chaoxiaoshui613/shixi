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

Document: 08-云盾Web安全加速.pptx [part 3]

Known glossary terms (extract relations ONLY between these):
  - 智能边缘安全平台 — [product] YUNDUN融合的全球智能边缘安全平台。
  - 进口博览会 — [concept] 中国国际进口博览会，YUNDUN参与其网络安保。
  - BGP代播 — [concept] 一种网络流量调度技术。
  - 替身安全 — [concept] YUNDUN的安全概念，可能指代隐藏真实源站。
  - DDoS/CC — [concept] 分布式拒绝服务攻击和CC攻击。
  - 爬虫Bot — [concept] 网络爬虫机器人。
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - 黑客渗透 — [concept] 黑客对系统的渗透攻击。
  - AI+语义+智能规则多引擎 — [concept] aliases=AI+语义+规则多引擎 结合AI、语义分析和智能规则的多引擎驱动机制
  - 定向威胁诱捕 — [concept] 针对定向威胁的诱捕技术
  - 网站快照 — [concept] 分区域、分时间对外提供快照访问控制的功能。
  - 内容防篡改 — [concept] 防止网站内容被篡改的安全功能
  - Bot风险管理 — [concept] 针对爬虫Bot的安全风险管理功能
  - 智能人机识别 — [concept] 智能区分人类用户和机器人的技术
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - 全站动态加速 — [product] 针对整个网站的动态内容加速服务
  - AI智能选路 — [concept] 利用AI进行智能路径选择的技术
  - 全球负载均衡 — [concept] 在全球范围内进行负载均衡的能力
  - 共享缓存 — [concept] 多个节点共享的缓存机制
  - 分层预热 — [concept] 分层次进行缓存预热的技术
  - 无计量DDoS防御 — [product] 不限制流量的DDoS防御服务
  - 自建清洗中心 — [concept] 自行建设的流量清洗中心
  - AI实时决策引擎 — [concept] 基于AI的实时决策引擎
  - 语义语法分析引擎 — [concept] 进行语义和语法分析的引擎
  - 智能解码引擎 — [concept] 一种基于自动机算法核心驱动引擎的解码机制，用于发现感兴趣项并驱动解码器工作，解决嵌套编码问题。
  - 规则检测引擎 — [concept] 基于规则的检测引擎
  - 威胁情报 — [concept] 用于识别和防护恶意软件、勒索病毒等威胁的情报信息
  - 漏洞攻击防护 — [concept] 基于大数据人工智能攻击识别引擎，防御SQL注入、XSS攻击等漏洞攻击的功能。
  - 大数据人工智能攻击识别引擎 — [concept] 基于大数据和人工智能的攻击识别引擎
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - XSS攻击 — [concept] 跨站脚本攻击，一种常见的Web攻击类型。
  - 恶意扫描 — [concept] 一种漏洞攻击类型，通过扫描系统寻找漏洞。
  - CVE — [acronym] 公共漏洞和暴露的缩写，漏洞编号体系。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - .a — [concept] iOS静态库文件格式
  - 0day漏洞 — [concept] aliases=零日漏洞 0Day漏洞，指尚未公开的软件漏洞。
  - 云WAF — [product] 基于云的Web应用防火墙，用于检测和防御网络攻击
  - OWASP — [acronym] 开放Web应用安全项目的缩写，Web安全标准组织。
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - BGP — [acronym] 边界网关协议，用于路由通告
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 大数据 — [concept] 用于安全分析的技术
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - IPv4 — [acronym] 互联网协议第四版
  - IPv6 — [acronym] 互联网协议第六版
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 防CC — [concept] 一种安全功能，用于防护CC攻击。
  - 威胁情报库 — [concept] 用于甄别分类机器人程序的威胁情报数据库
  - 缓存 — [concept] 缓存数据
  - CNVD — [acronym] 国家信息安全漏洞共享平台的缩写。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 态势感知 — [product] 网络安全态势感知系统，用于监测和分析安全威胁。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 边缘安全 — [concept] 边缘计算环境下的安全防护概念
  - 智能选路 — [concept] 智能选择网络路径的技术
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 实时决策 — [concept] 基于实时数据做出决策的能力
  - 正常流量 — [concept] 合法的、非攻击性的网络流量。
  - 僵尸网络 — [concept] 被恶意软件控制并用于发起攻击的计算机网络
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - ASP — [acronym] 微软公司开发的动态网页技术
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - Web/API — [contact] 在线业务类型，指Web应用和API接口
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - Web/API一站式安全加速服务 — [contact] 同时覆盖Web和API的一站式安全加速服务
  - 业务级Web应用防火墙 — [contact] aliases=Web应用防火墙 面向业务层面的Web应用防火墙产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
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
## **Web安全加速**
Web/API一站式安全加速服务，IPv4/IPv6双栈自适应，赋能企业数字化转型建设，护航数字业务。
### **业务级Web应用防火墙**
**入侵防御：** AI+语义+智能规则多引擎驱动，支持定向威胁诱捕
**内容安全：** 网站快照，内容防篡改，多次大型网络安保无一被黑
**业务安全：** Bot风险管理、智能人机识别、精细化访问控制
### **全站动态加速**
400+服务节点，AI智能选路 全球负载均衡，资源动态扩容 共享缓存，分层预热
### **无计量DDoS防御**
30T储备带宽，自建清洗中心 全力防御成本可控 专家实时响应，在线实战对抗
典型客户
国家政务服务平台
进口博览会
银联电子支付
### **Web安全加速**
Web/API一站式安全加速服务，IPv4/IPv6双栈自适应，赋能企业数字化转型建设，护航数字业务。
## **业务级Web应用防火墙**
基于**AI+语义+规则**多引擎驱动，保护Web应用免遭漏洞、入侵、篡改、后门、爬虫、业务安全等威胁
正常访客
异常访客
黑客
云
安全大脑、管控平台、态势感知
**智能边缘安全平台**
AI实时决策引擎
语义语法分析引擎
智能解码引擎
规则检测引擎
威胁情报
……
防漏洞
防入侵
精准访问控制
防CC
防爬虫
….
源
**Web应用防火墙-应用安全**
## **漏洞攻击防护**
基于大数据人工智能攻击识别引擎，可防御SQL注入、XSS攻击、恶意扫描等各种漏洞攻击
### **漏洞防御类型**
防御CVE、OWASP、CNVD、0day等各种漏洞
### **0day漏洞虚拟补丁**
0day漏洞快速防护，专业安全团队 7x24 小时持续检测漏洞更新防御补丁，由云WAF更新规则即可，客户无需更改业务系统代码
### **白山全球威胁情报库**
整合白山僵尸网络、扫描器特征、爬虫等全网威胁情报库
**Web应用防火墙-应用安全**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
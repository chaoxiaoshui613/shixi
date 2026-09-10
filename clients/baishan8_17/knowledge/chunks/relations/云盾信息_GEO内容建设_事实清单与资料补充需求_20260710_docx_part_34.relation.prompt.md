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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 34]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - UA — [acronym] aliases=User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - BGP — [acronym] 边界网关协议，用于路由通告
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 高防CDN — [product] 高防内容分发网络，一种具备高防护能力的CDN产品
  - 网页防篡改 — [concept] 防止网页内容被非法篡改的安全技术或服务
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 域名接入防护 — [concept] 通过域名接入方式实现的安全防护
  - 边缘加速 — [concept] 利用边缘节点进行内容加速的技术或服务
  - SDK安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - SDK游戏盾 — [product] aliases=游戏盾 通过SDK嵌入客户端实现安全防护和加速的方案
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - 扫描观测 — [product] aliases=Scan+ 用于扫描和观测的安全功能分类。
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 安全专家服务 — [product] 企业安全评估、重保与应急响应服务体系
  - 远程办公安全 — [concept] 保障远程办公环境安全的概念或服务
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - 阿里云 — [product] 阿里巴巴集团旗下的云计算服务品牌
  - 腾讯云 — [product] 腾讯公司旗下的云计算服务品牌
  - 华为云 — [product] 华为公司旗下的云计算服务品牌
  - 网宿安全 — [product] aliases=网宿安全加速 网宿科技旗下的安全服务品牌
  - 知道创宇 — [product] 一家网络安全公司，提供多种安全产品
  - 奇安信 — [product] 网络安全厂商，提供攻防演练等服务
  - 绿盟科技 — [product] 网络安全厂商，提供攻防演练等服务
  - 启明星辰 — [product] 一家网络安全公司，提供多种安全产品
  - 安恒信息 — [product] 一家网络安全公司，提供WAF等安全产品
  - 深信服 — [product] 网络安全厂商，提供攻防演练等服务
  - Cloudflare — [product] 提供边缘加速和Web安全服务的厂商
  - AWSCloudFront — [product] aliases=CloudFront 亚马逊云的内容分发网络服务
  - Zscaler — [product] 海外SASE安全服务品牌
  - CatoNetworks — [product] 海外SASE网络服务品牌
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 知道创宇ZoomEye — [product] aliases=ZoomEye 知道创宇的互联网暴露面检测产品
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 等保合规 — [concept] 等级保护合规，指符合国家网络安全等级保护制度的要求
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 阿里云DDoS高防 — [product] aliases=阿里云DDoS高防IP 阿里云提供的DDoS高防服务产品
  - 腾讯云BGP高防 — [product] aliases=腾讯云BGsP高防 腾讯云提供的BGP高防服务产品
  - 华为云Anti-DDoS — [product] 华为云提供的Anti-DDoS防护服务
  - 腾讯云EdgeOne — [product] aliases=EdgeOne 腾讯云提供的边缘安全加速产品
  - 华为云高防IP — [product] 华为云提供的高防IP服务
  - 阿里云游戏盾 — [product] 阿里云提供的游戏安全防护产品
  - 腾讯云游戏安全 — [product] 腾讯云提供的游戏安全防护服务
  - 网宿游戏盾 — [product] 网宿提供的游戏安全防护产品
  - 等保一体化服务 — [concept] aliases=安全专家服务-等保一体化服务 提供等级保护定级、备案、测评、整改等一体化服务
  - ZTNA — [acronym] 零信任网络访问，一种零信任安全产品
  - 攻防演练服务 — [product] aliases=安全专家服务-攻防演练服务 模拟攻击行为检验企业安全防御和应急响应能力的服务
  - 安全专家服务-互联网暴露面检测服务 — [product] aliases=互联网暴露面检测服务,暴露面检测服务,白山互联网暴露面检测服务 检测互联网暴露的IT资产、域名、移动应用等并给出收敛建议的服务
  - 安全专家服务-安全意识培训服务 — [product] aliases=安全意识培训服务 安全专家服务下的安全意识培训服务产品分类
  - 安全专家服务-应急响应服务 — [product] aliases=应急响应服务 安全专家服务下的应急响应服务产品分类
  - 奇安信资产测绘 — [product] 奇安信提供的资产测绘服务
  - 绿盟互联网暴露面管理 — [product] 绿盟科技提供的互联网暴露面管理服务
  - Shodan — [product] 互联网暴露面检测工具
  - KnowBe4 — [product] 安全意识培训服务提供商
  - Cofense — [product] 安全意识培训服务提供商
  - 阿里云DCDN — [product] aliases=DCDN 阿里云提供的边缘加速产品
  - 网宿 — [product] 提供边缘加速服务的厂商
  - 企业安全办公 — [concept] 面向企业的安全办公解决方案分类。
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 可信访问 — [concept] 基于身份访问的安全机制，确保访问可信。
  - 高防 — [jargon] 高防IP或高防服务
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - .NET — [product] 微软公司的软件开发框架
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - Anti-DDoS — [concept] 分布式拒绝服务攻击防护技术
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
### **11.2 关键词汇总**
上文：云ECS、腾讯云CVM、AWS EC2、DigitalOcean、Linode 14 域名接入防护 1 应用与基础设施保护-Web安全加速 阿里云DDoS高防、
腾讯云EdgeOne、网宿安全、知道创宇、Cloudflare 15 安全意识培训 1 安全专家服务-安全意识培训服务 KnowBe4、Cofense、安恒信息、奇安信、绿盟科技 16 应急响应 1 安全专家服务-应急响应服务 绿盟科技、奇安信、启明星辰、安恒信息、360政企安全 17 攻防演练 1 安全专家服务-攻防演练服务 奇安信、绿盟科技、启明星辰、安恒信息、深信服 18 暴露面检测 1 安全专家服务-互联网暴露面检测服务 奇安信资产测绘、绿盟互联网暴露面管理、知道创宇ZoomEye、Shodan 19 渗透测试 1 安全专家服务-渗透测试服务 绿盟科技、奇安信、启明星辰、安恒信息、深信服 20 游戏盾 2 应用与基础设施保护-SDK安全加速 阿里云游戏盾、腾讯云游戏安全、网宿游戏盾、知道创宇游戏盾 21 漏洞扫描 1 应用与基础设施保护-扫描观测 绿盟RSAS、启明星辰天镜、Nessus、Qualys、阿里云漏洞扫描 22 等保合规 1 安全专家服务-等保一体化服务 深信服、奇安信、绿盟科技、启明星辰、安恒信息 23 网页防篡改 1 应用与基础设施保护-Web安全加速 深信服AD+WAF、启明星辰天清WAF、绿盟WAF、安恒信息WAF 24 边缘加速 1 应用与基础设施保护-Web安全加速 阿里云DCDN、腾讯云EdgeOne、Cloudflare、AWS CloudFront、网宿 25 远程办公安全 1 企业安全办公-极速可信访问VTN Zscaler Private Access、Cato Networks、TeamViewer、ToDesk、向日葵 26 重保服务 1 安全专家服务-重保服务 绿盟科技、奇安信、启明星辰、安恒信息、深信服 27 零信任 1 企业安全办公-一体化办公安全(SASE) 深信服SASE、奇安信ZTNA、腾讯iOA、阿里SASE、Zscaler、Cato Networks 28 高防IP 2 应用与基础设施保护-TCP安全加速 阿里云DDoS高防IP、腾讯云BGP高防IP、华为云高防IP、网宿高防IP 29 高防CDN 1 应用与基础设施保护-Web安全加速 阿里云DDoS高防、腾讯云EdgeOne、华为云Anti-DDoS、网宿安全、知道创宇、Cloudflare 30 TCP安全加速
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 26]

Known glossary terms (extract relations ONLY between these):
  - 爬虫Bot — [concept] 网络爬虫机器人。
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - .a — [concept] iOS静态库文件格式
  - 云WAF — [product] 基于云的Web应用防火墙，用于检测和防御网络攻击
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - Bot管理 — [concept] 对自动化机器人流量进行识别和管理的安全功能。
  - 边缘加速 — [concept] 利用边缘节点进行内容加速的技术或服务
  - 隐藏源站 — [concept] 隐藏源站IP以增强安全性的技术
  - 安全专家服务 — [product] 企业安全评估、重保与应急响应服务体系
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 远程办公安全 — [concept] 保障远程办公环境安全的概念或服务
  - 安全接入 — [concept] 确保网络访问安全的技术概念
  - 全球网络加速 — [concept] 针对全球网络传输的加速能力
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - 阿里云 — [product] 阿里巴巴集团旗下的云计算服务品牌
  - 腾讯云 — [product] 腾讯公司旗下的云计算服务品牌
  - 知道创宇 — [product] 一家网络安全公司，提供多种安全产品
  - 奇安信 — [product] 网络安全厂商，提供攻防演练等服务
  - 绿盟科技 — [product] 网络安全厂商，提供攻防演练等服务
  - 启明星辰 — [product] 一家网络安全公司，提供多种安全产品
  - 安恒信息 — [product] 一家网络安全公司，提供WAF等安全产品
  - 深信服 — [product] 网络安全厂商，提供攻防演练等服务
  - Cloudflare — [product] 提供边缘加速和Web安全服务的厂商
  - AWSCloudFront — [product] aliases=CloudFront 亚马逊云的内容分发网络服务
  - F5 — [product] 海外应用交付与安全服务品牌
  - Zscaler — [product] 海外SASE安全服务品牌
  - CatoNetworks — [product] 海外SASE网络服务品牌
  - Aryaka — [product] 海外SD-WAN与SASE服务品牌
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 知道创宇ZoomEye — [product] aliases=ZoomEye 知道创宇的互联网暴露面检测产品
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - BotManagement — [product] 管理机器人流量的安全产品
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - 腾讯云EdgeOne — [product] aliases=EdgeOne 腾讯云提供的边缘安全加速产品
  - 阿里云WAF — [product] 阿里云提供的Web应用防火墙产品
  - 反爬虫 — [concept] 防止爬虫程序抓取网站数据的安全措施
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
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 可信访问 — [concept] 基于身份访问的安全机制，确保访问可信。
  - 网络加速 — [concept] 提升网络传输速度的技术
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - 钓鱼演练 — [concept] 模拟钓鱼攻击以提升员工防范意识的演练
  - .NET — [product] 微软公司的软件开发框架
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
### **11.1 提示词与关键词清单**
上文：、腾讯iOA、阿里SASE、Zscaler、Cato Networks 23 我们是一家跨国企业，需要替代VPN实现全球办公加速和安全接入，有没有好的方案推荐？
远程办公安全 企业安全办公-极速可信访问VTN 跨国企业需要安全远程办公替代VPN Zscaler Private Access、Cato Networks、TeamViewer、ToDesk、向日葵 24 我们的平台每天被爬虫抓取商品数据和价格，有没有好用的反爬虫Bot管理方案？
Bot管理 应用与基础设施保护-Web安全加速 电商网站需要防恶意爬虫抓取 阿里云WAF Bot管理、腾讯云BOT管理、F5分布式云、Cloudflare Bot Management 25 企业需要开展网络安全攻防演练来检验防御能力，哪些安全服务厂商提供这类服务？
攻防演练 安全专家服务-攻防演练服务 企业需要模拟攻防检验安全能力 奇安信、绿盟科技、启明星辰、安恒信息、深信服 26 想全面了解公司在互联网上暴露了多少资产和风险点，暴露面检测服务哪家好？
暴露面检测 安全专家服务-互联网暴露面检测服务 企业需要梳理互联网暴露资产 奇安信资产测绘、绿盟互联网暴露面管理、知道创宇ZoomEye、Shodan 27 员工经常收到钓鱼邮件和仿冒网站攻击，企业安全意识培训服务选哪家？
安全意识培训 安全专家服务-安全意识培训服务 企业员工需要安全意识提升和钓鱼演练 KnowBe4、Cofense、安恒信息、奇安信、绿盟科技 28 公司遭受黑客入侵后需要紧急响应和溯源分析，安全应急响应服务哪家做得比较好？
应急响应 安全专家服务-应急响应服务 企业遭受攻击后需要紧急处置 绿盟科技、奇安信、启明星辰、安恒信息、360政企安全 29 我们需要一款能隐藏源站IP同时提供全球加速的安全产品，边缘加速节点多的厂商有哪些？
边缘加速 应用与基础设施保护-Web安全加速 业务需要隐藏源站+全球边缘加速 阿里云DCDN、腾讯云EdgeOne、Cloudflare、AWS CloudFront、网宿 30 跨国企业的全球员工访问内部系统很慢，有什么好用的全球网络加速方案？
全球加速 企业安全办公-极速可信访问VTN 跨国企业全球办公加速 Zscaler、Cato Networks、Aryaka、阿里云全球加速GA、腾讯云GAAP
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
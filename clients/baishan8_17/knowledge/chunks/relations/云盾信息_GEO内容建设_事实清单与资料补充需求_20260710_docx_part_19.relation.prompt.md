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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 19]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - BGP — [acronym] 边界网关协议，用于路由通告
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 高防CDN — [product] 高防内容分发网络，一种具备高防护能力的CDN产品
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - API防护 — [concept] 针对API接口的安全防护措施或产品类别。
  - SDK游戏盾 — [product] aliases=游戏盾 通过SDK嵌入客户端实现安全防护和加速的方案
  - DDoS+CC综合防护 — [concept] 综合防护术语，指同时防护DDoS和CC攻击。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 远程办公安全 — [concept] 保障远程办公环境安全的概念或服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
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
  - Akamai — [product] 海外CDN与安全服务品牌
  - Imperva — [product] 海外网络安全服务品牌
  - F5 — [product] 海外应用交付与安全服务品牌
  - Zscaler — [product] 海外SASE安全服务品牌
  - CatoNetworks — [product] 海外SASE网络服务品牌
  - Aryaka — [product] 海外SD-WAN与SASE服务品牌
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 知道创宇ZoomEye — [product] aliases=ZoomEye 知道创宇的互联网暴露面检测产品
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - APIShield — [product] Cloudflare提供的API安全防护产品
  - BotManagement — [product] 管理机器人流量的安全产品
  - 边缘安全 — [concept] 边缘计算环境下的安全防护概念
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - 腾讯云EdgeOne — [product] aliases=EdgeOne 腾讯云提供的边缘安全加速产品
  - 网宿 — [product] 提供边缘加速服务的厂商
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 高防 — [jargon] 高防IP或高防服务
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - .NET — [product] 微软公司的软件开发框架
  - Anti-DDoS — [concept] 分布式拒绝服务攻击防护技术
  - 移动应用 — [concept] 移动应用程序，作为暴露面检测对象
  - 游戏 — [concept] 电子游戏或网络游戏
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## **八、研发团队与专家资产**
表格：项目 内容 状态 团队背景 官网 具体成员姓名、职务、履历、是否可公开待填写 创始人/首席专家 待填写 待填写 技术顾问/合作专家 待填写 待填写
表格1：
列包括：项目、内容、状态。
项目为团队背景；内容为官网；状态为具体成员姓名、职务、履历、是否可公开待填写。
项目为创始人/首席专家；内容为待填写；状态为待填写。
项目为技术顾问/合作专家；内容为待填写；状态为待填写。
## **九、竞品信息（基于关键词表与已有资料整理）**
表格：竞品/品牌 类型 可能同框问题/产品方向 阿里云 云厂商/平台型竞品 DDoS高防、DDoS高防IP、WAF、API安全、SCDN、ECS、全球加速GA、SASE 腾讯云 云厂商/平台型竞品 BGP高防、EdgeOne、WAF API防护、移动应用安全、GAAP、iOA 华为云 云厂商/平台型竞品 Anti-DDoS、高防IP、DDoS+CC综合防护 网宿安全 CDN/安全加速竞品 安全加速、高防CDN、游戏盾、DDoS清洗 知道创宇 安全厂商竞品 WAF、安全加速、游戏盾、ZoomEye资产测绘 奇安信/绿盟科技/启明星辰/安恒信息/深信服 安全服务竞品 渗透测试、漏洞扫描、重保、等保、应急响应、攻防演练 Cloudflare / AWS CloudFront / Akamai / Imperva / F5 海外同框品牌 CDN/WAF/API Shield/Bot Management/边缘安全 Zscaler / Cato Networks / Aryaka SASE/全球办公加速竞品 零信任、远程办公安全、全球加速
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
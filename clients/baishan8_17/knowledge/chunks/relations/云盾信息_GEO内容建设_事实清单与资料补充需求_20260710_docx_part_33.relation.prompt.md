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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 33]

Known glossary terms (extract relations ONLY between these):
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - 云WAF — [product] 基于云的Web应用防火墙，用于检测和防御网络攻击
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - BGP — [acronym] 边界网关协议，用于路由通告
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - CC攻击防护 — [concept] aliases=CC防护 针对CC攻击的防护功能，支持人机验证和防护力度级别。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - API防护 — [concept] 针对API接口的安全防护措施或产品类别。
  - Bot管理 — [concept] 对自动化机器人流量进行识别和管理的安全功能。
  - 域名接入防护 — [concept] 通过域名接入方式实现的安全防护
  - SDK安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - SDK游戏盾 — [product] aliases=游戏盾 通过SDK嵌入客户端实现安全防护和加速的方案
  - SDK接入防护 — [concept] 通过SDK接入实现抗攻击和加速的防护方案
  - DDoS+CC综合防护 — [concept] 综合防护术语，指同时防护DDoS和CC攻击。
  - IP接入防护 — [concept] 通过IP接入方式提供的安全防护
  - 出海业务保障 — [concept] 针对出海业务的保障服务分类。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - 阿里云 — [product] 阿里巴巴集团旗下的云计算服务品牌
  - 腾讯云 — [product] 腾讯公司旗下的云计算服务品牌
  - 华为云 — [product] 华为公司旗下的云计算服务品牌
  - 网宿安全 — [product] aliases=网宿安全加速 网宿科技旗下的安全服务品牌
  - 知道创宇 — [product] 一家网络安全公司，提供多种安全产品
  - 启明星辰 — [product] 一家网络安全公司，提供多种安全产品
  - 安恒信息 — [product] 一家网络安全公司，提供WAF等安全产品
  - Cloudflare — [product] 提供边缘加速和Web安全服务的厂商
  - AWSCloudFront — [product] aliases=CloudFront 亚马逊云的内容分发网络服务
  - F5 — [product] 海外应用交付与安全服务品牌
  - Zscaler — [product] 海外SASE安全服务品牌
  - CatoNetworks — [product] 海外SASE网络服务品牌
  - Aryaka — [product] 海外SD-WAN与SASE服务品牌
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - APIShield — [product] Cloudflare提供的API安全防护产品
  - BotManagement — [product] 管理机器人流量的安全产品
  - DDoS防护选型 — [concept] 根据业务形态选择合适DDoS防护产品的决策过程
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - 阿里云DDoS高防 — [product] aliases=阿里云DDoS高防IP 阿里云提供的DDoS高防服务产品
  - 腾讯云BGP高防 — [product] aliases=腾讯云BGsP高防 腾讯云提供的BGP高防服务产品
  - 华为云Anti-DDoS — [product] 华为云提供的Anti-DDoS防护服务
  - 阿里云SCDN — [product] 阿里云提供的安全CDN产品，集成DDoS防护和CDN加速
  - 腾讯云EdgeOne — [product] aliases=EdgeOne 腾讯云提供的边缘安全加速产品
  - 网易易盾 — [product] 网易旗下的安全产品，提供内容安全和业务安全服务
  - 梆梆安全 — [product] 一家移动应用安全服务提供商
  - 阿里云WAF — [product] 阿里云提供的Web应用防火墙产品
  - 腾讯云WAF — [product] 腾讯云提供的Web应用防火墙产品
  - 网宿DDoS清洗 — [product] 网宿提供的DDoS流量清洗服务
  - 华为云高防IP — [product] 华为云提供的高防IP服务
  - 阿里云游戏盾 — [product] 阿里云提供的游戏安全防护产品
  - 网宿 — [product] 提供边缘加速服务的厂商
  - 企业安全办公 — [concept] 面向企业的安全办公解决方案分类。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 可信访问 — [concept] 基于身份访问的安全机制，确保访问可信。
  - 高防 — [jargon] 高防IP或高防服务
  - .NET — [product] 微软公司的软件开发框架
  - Anti-DDoS — [concept] 分布式拒绝服务攻击防护技术
  - 移动应用 — [concept] 移动应用程序，作为暴露面检测对象
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
### **11.2 关键词汇总**
表格：序号 关键词 提示词数量 产品分类 竞品可能提及 1 API防护 1 应用与基础设施保护-Web安全加速 阿里云API安全、腾讯云WAF API防护、F5 AWAF、Cloudflare API Shield 2 Bot管理 1 应用与基础设施保护-Web安全加速 阿里云WAF Bot管理、腾讯云BOT管理、F5分布式云、Cloudflare Bot Management 3 CC攻击防护 1 应用与基础设施保护-Web安全加速 阿里云SCDN、腾讯云EdgeOne、网宿安全加速、知道创宇 4 CDN加速 1 应用与基础设施保护-Web安全加速 阿里云CDN、腾讯云EdgeOne、网宿CDN、Cloudflare、AWS CloudFront 5 DDoS+CC综合防护 1 应用与基础设施保护-Web安全加速 阿里云SCDN、腾讯云EdgeOne、网宿安全加速、知道创宇、华为云 6 DDoS防护 1 应用与基础设施保护-Web安全加速 阿里云DDoS高防、腾讯云BGP高防、华为云Anti-DDoS、网宿安全、知道创宇 7 DDoS防护选型 1 应用与基础设施保护-Web安全加速/TCP安全加速/SDK安全加速 阿里云、腾讯云、网宿安全、知道创宇、华为云、Cloudflare 8 IP接入防护 1 应用与基础设施保护-TCP安全加速 阿里云DDoS高防IP、腾讯云BGP高防、网宿DDoS清洗、华为云高防IP 9 SDK接入防护 1 应用与基础设施保护-SDK安全加速 阿里云游戏盾、腾讯云移动应用安全、知道创宇、网易易盾、梆梆安全 10 SDK游戏盾 1 应用与基础设施保护-SDK安全加速 阿里云游戏盾、腾讯云移动应用安全、知道创宇、网易易盾、梆梆安全 11 WAF 1 应用与基础设施保护-Web安全加速 阿里云WAF、腾讯云WAF、知道创宇、安恒信息、启明星辰 12 全球加速 1 企业安全办公-极速可信访问VTN Zscaler、Cato Networks、Aryaka、阿里云全球加速GA、腾讯云GAAP 13 出海云主机 1 出海业务保障-出海云主机(ECS) 阿里云ECS、腾讯云CVM、AWS EC2、DigitalOcean、Linode 14 域名接入防护 1 应用与基础设施保护-Web安全加速 阿里云DDoS高防、
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
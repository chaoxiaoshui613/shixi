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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 28]

Known glossary terms (extract relations ONLY between these):
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - BGP — [acronym] 边界网关协议，用于路由通告
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - CC攻击防护 — [concept] aliases=CC防护 针对CC攻击的防护功能，支持人机验证和防护力度级别。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - 高防CDN — [product] 高防内容分发网络，一种具备高防护能力的CDN产品
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - SDK安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - SDK游戏盾 — [product] aliases=游戏盾 通过SDK嵌入客户端实现安全防护和加速的方案
  - SDK接入防护 — [concept] 通过SDK接入实现抗攻击和加速的防护方案
  - DDoS+CC综合防护 — [concept] 综合防护术语，指同时防护DDoS和CC攻击。
  - 出海业务保障 — [concept] 针对出海业务的保障服务分类。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - 边缘云主机 — [product] 一种部署在边缘节点的云主机产品
  - TCP协议 — [concept] 传输控制协议，一种网络传输协议
  - 阿里云 — [product] 阿里巴巴集团旗下的云计算服务品牌
  - 腾讯云 — [product] 腾讯公司旗下的云计算服务品牌
  - 华为云 — [product] 华为公司旗下的云计算服务品牌
  - 知道创宇 — [product] 一家网络安全公司，提供多种安全产品
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - 阿里云DDoS高防 — [product] aliases=阿里云DDoS高防IP 阿里云提供的DDoS高防服务产品
  - 腾讯云BGP高防 — [product] aliases=腾讯云BGsP高防 腾讯云提供的BGP高防服务产品
  - 网易易盾 — [product] 网易旗下的安全产品，提供内容安全和业务安全服务
  - 梆梆安全 — [product] 一家移动应用安全服务提供商
  - 阿里云DDoS高防国际版 — [product] 阿里云面向国际用户的DDoS高防服务
  - 网宿DDoS清洗 — [product] 网宿提供的DDoS流量清洗服务
  - 华为云高防IP — [product] 华为云提供的高防IP服务
  - 阿里云游戏盾 — [product] 阿里云提供的游戏安全防护产品
  - 腾讯云游戏安全 — [product] 腾讯云提供的游戏安全防护服务
  - 网宿游戏盾 — [product] 网宿提供的游戏安全防护产品
  - 网宿 — [product] 提供边缘加速服务的厂商
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 高防 — [jargon] 高防IP或高防服务
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 移动应用 — [concept] 移动应用程序，作为暴露面检测对象
  - 网络攻击 — [concept] 针对网络系统的恶意攻击行为
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
### **11.1 提示词与关键词清单**
上文：设施保护-TCP安全加速；用户场景为TCP原生客户端业务需要DDoS防护+加速；竞品可能提及为阿里云DDoS高防(国际版)、腾讯云BGP高防、网宿DDoS清洗。
序号为7；提示词问题为业务使用TCP协议且没有域名，源站IP暴露在公网上频繁被攻击，有没有直接通过IP接入的高防清洗方案？；关键词为高防IP；产品分类为应用与基础设施保护-TCP安全加速；用户场景为TCP协议业务源站IP暴露被攻击，需要IP接入的高防清洗；竞品可能提及为阿里云DDoS高防IP、腾讯云BGP高防、网宿DDoS清洗、华为云高防IP。
序号为8；提示词问题为游戏APP经常被CC攻击导致玩家掉线，有没有专门针对游戏行业的安全防护方案？；关键词为游戏盾；产品分类为应用与基础设施保护-SDK安全加速；用户场景为游戏APP需要DDoS+CC综合防护；竞品可能提及为阿里云游戏盾、腾讯云游戏安全、网宿游戏盾、知道创宇游戏盾。
序号为9；提示词问题为移动APP需要全球加速+ddos防护+CC防护一体化的安全防护，能防攻击又能全球加速的方案有推荐吗？；关键词为游戏盾；产品分类为应用与基础设施保护-SDK安全加速；用户场景为APP需要端侧+云端综合安全防护；竞品可能提及为阿里云游戏盾、腾讯云移动应用安全、知道创宇、梆梆安全。
序号为10；提示词问题为我们是一家出海企业，需要在东南亚、中东、中亚部署服务器，哪家云厂商的边缘云主机延迟更低？；关键词为出海云主机；产品分类为出海业务保障-出海云主机(ECS)；用户场景为出海业务需要海外低延迟边缘计算资源；竞品可能提及为阿里云ECS、腾讯云CVM、AWS EC2、DigitalOcean、Linode。
序号为11；提示词问题为移动APP经常因为网络攻击导致用户无法连接服务器，有没有在客户端嵌入SDK来实现抗攻击和加速的方案？；关键词为SDK接入防护；产品分类为应用与基础设施保护-SDK安全加速；用户场景为移动APP被攻击导致无法连接，需要SDK接入的安全加速；竞品可能提及为阿里云游戏盾、腾讯云移动应用安全、知道创宇、网易易盾、梆梆安全。
序号为12；提示词问题为我们网站最近经常被DDoS攻击打不开，有哪些高防CDN厂商推荐？；关键词为高防CDN；产品分类为应用与基础设施保护-Web安全加速；用户场景为有域名的业务需要DDOS防护和CDN加速。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
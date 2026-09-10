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

Document: 白山云零信任Access2.0.pdf [part 20]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - SaaS — [acronym] aliases=软件即服务 软件即服务模式
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 边缘云服务提供商 — [concept] 提供边缘云服务的服务商类型。
  - 售后服务 — [concept] 售后服务，指产品售后的支持服务。
  - 产品托管 — [concept] 产品托管，指将产品托管给服务商管理。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 重保护航 — [concept] 重保护航，指重要活动期间的安全保障服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 安全接入 — [concept] 确保网络访问安全的技术概念
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - 重保 — [concept] 重大活动安全保障服务
  - 网络加速 — [concept] 提升网络传输速度的技术
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 边缘云服务 — [product] 提供网络、安全、计算一体化服务的云服务模式
  - 可信云 — [concept] 信通院推出的云服务评估认证体系
  - SASE成熟度 — [concept] 安全访问服务边缘成熟度认证等级
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - SIEM — [acronym] 安全信息和事件管理，用于日志分析和安全监控
  - SD-WAN — [concept] 软件定义广域网，用于优化分支网络连接
  - NG-SIEM — [concept] 下一代安全信息和事件管理，用于安全监控和分析。
  - API全生命周期管理 — [concept] 对API从设计到退役的全过程管理。
  - Serverless — [concept] 一种云计算执行模型，无需管理服务器。
  - 智能DNS — [concept] 智能域名解析服务，优化域名解析。
  - 内容优化 — [concept] 对内容进行优化以提升访问体验。
  - BaishanCanvas平台 — [product] aliases=BaishanCanvas 白山云的核心平台，提供网络、安全、算力能力
  - SASE成熟度能力 — [concept] 对SASE能力的成熟度评估。
  - 零信任安全能力评估 — [concept] 对零信任安全能力的评估。
  - PoP节点 — [concept] 存在点节点，用于网络接入和加速。
  - 加密传输协议 — [concept] 用于加密数据传输的协议。
  - 轻量级客户端 — [product] 轻量级的客户端软件，用于接入网络。
  - SaaS应用加速 — [concept] 对SaaS应用的访问加速服务。
  - 边缘云平台 — [concept] 基于边缘节点的云服务平台
  - 零信任安全接入 — [concept] 基于零信任理念的安全访问接入方式
  - 可编程边缘网络 — [concept] 支持编程的边缘网络平台
  - 混合边缘云 — [concept] 结合多种边缘资源的云服务
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## 7\*24专家服务
汇聚白山云顶尖安全专家，作为值守团队上升响应通道。为客户提供7\*24小时的售后服务、产品托管、渗透测试、应急响应、重保护航等专家级安全服务。拥有10年一线安服实战经验积累，服务千家政企客户，获得高度认可。
售后服务
产品托管
渗透测试
X重保护航
应急响应
白山云7\*24业务护航，平台级联防联控，敏捷易扩展
## SaaS应用加速
• 客户终端通过轻量级客户端，接入白山自有边缘云网络，借助部署在全球的PoP节点，就近调度到SaaS应用边缘节点，以实现流畅访问
• 采用白山云自有加密传输协议，全程加密，保障数据安全
## 突尼斯 跨境应用加速
• 跨境应用加速服务，覆盖全球
• 依托白山云优质网络资源及融合网络，实现全球网络就近接入和跨地域部署尼
• 减少延迟、抖动、丢包等网络问题，为客户圣保罗提供高性能，高质量的网络加速服务
## 2021年可信云，白山云获评：
先进级
广域网用户零信任访问代表厂商
AAA级
## ABISHAN CLOUD
贵州白山云科技股份有限公司白山云网络安全同态云化（SASE）解决方案荣获
2021数字化赋能千行百业优秀解决方案
信息化建设服务平台二〇二一年十二月
白山云凭借其Baishan Canvas平台强大的「网络+安全+算力」能力，获评SASE成熟度能力先进级（全国6家之一）；作为广域网用户零信任访问的代表厂商，通过零信任安全能力评估（全国九家之一）并被选任 “零信任标准推进和测评实验室”副理事长单位，20项实审和授权专利 A Λ自
## 04关于白山
白山公司情况
## 关于白山
白山成立于2015年，作为国内领先的边缘云服务提供商，白山云科技通过打造面向开发者的可编程边缘网络，提供基于Serverless的中立、安全、快速、强大的混合边缘云服务。边缘云平台围绕基础设施、安全、开发者引擎三大产品线，构建CDN、智能DNS、SD-WAN、内容优化、WAF、DDoS防护、零信任安全接入、NG-SIEM、API全生命周期管理、应用集成编排等核心功能。
目前，我们已建立了遍布全球的边缘网络，超过1000个边缘节点，遍布海内外城市250+，每日处理全球请求数5000亿+，已覆盖互联网、政府、电商、游戏、能源交通、金融、制造、医疗、地产等众多行业，为1000+家企业客户提供安全可靠的高性能服务。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
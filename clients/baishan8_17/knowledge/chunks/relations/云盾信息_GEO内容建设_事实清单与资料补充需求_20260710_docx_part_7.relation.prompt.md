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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 7]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - YUNDUNDNS安全加速 — [product] aliases=DNS安全加速 YUNDUN 提供的 DNS 安全加速服务
  - 源站 — [concept] 提供原始内容的服务器或域名
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - CC攻击防护 — [concept] aliases=CC防护 针对CC攻击的防护功能，支持人机验证和防护力度级别。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 高防CDN — [product] 高防内容分发网络，一种具备高防护能力的CDN产品
  - 网页防篡改 — [concept] 防止网页内容被非法篡改的安全技术或服务
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - API防护 — [concept] 针对API接口的安全防护措施或产品类别。
  - Bot管理 — [concept] 对自动化机器人流量进行识别和管理的安全功能。
  - 域名接入防护 — [concept] 通过域名接入方式实现的安全防护
  - 边缘加速 — [concept] 利用边缘节点进行内容加速的技术或服务
  - SDK安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - SDK游戏盾 — [product] aliases=游戏盾 通过SDK嵌入客户端实现安全防护和加速的方案
  - SDK接入防护 — [concept] 通过SDK接入实现抗攻击和加速的防护方案
  - 移动APP防护 — [concept] 移动应用安全防护术语。
  - 端侧安全防护 — [concept] 终端侧安全防护术语。
  - DDoS+CC综合防护 — [concept] 综合防护术语，指同时防护DDoS和CC攻击。
  - IP接入防护 — [concept] 通过IP接入方式提供的安全防护
  - 源站IP隐藏 — [concept] 安全防护功能术语。
  - TCP业务DDoS防护 — [concept] 针对TCP业务的DDoS防护术语。
  - 出海业务保障 — [concept] 针对出海业务的保障服务分类。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - 边缘云主机 — [product] 一种部署在边缘节点的云主机产品
  - 海外低延迟服务器 — [product] 提供低延迟访问的海外服务器产品
  - 扫描观测 — [product] aliases=Scan+ 用于扫描和观测的安全功能分类。
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 安全专家服务 — [product] 企业安全评估、重保与应急响应服务体系
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 远程办公安全 — [concept] 保障远程办公环境安全的概念或服务
  - 安全接入 — [concept] 确保网络访问安全的技术概念
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 等保合规 — [concept] 等级保护合规，指符合国家网络安全等级保护制度的要求
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - 企业安全办公 — [concept] 面向企业的安全办公解决方案分类。
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 可信访问 — [concept] 基于身份访问的安全机制，确保访问可信。
  - 高防 — [jargon] 高防IP或高防服务
  - 安全加固 — [concept] 提升系统安全性的措施
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 智能DNS — [concept] 智能域名解析服务，优化域名解析。
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
### **2.1 GEO核心产品索引**
上文：速可信访问 全球加速、跨国企业办公加速、安全远程办公 出海业务保障 海外云主机 / 出海云主机(ECS) 出海云主机、边缘云主机、海外低延迟服务器、出海业务保障
表格1：
列包括：产品类别、GEO核心产品/服务、内容定位关键词。
产品类别为应用与基础设施保护；GEO核心产品/服务为Web安全加速；内容定位关键词为DDoS防护、CC攻击防护、高防CDN、WAF、网页防篡改、CDN加速、API防护、Bot管理、域名接入防护、边缘加速。
产品类别为应用与基础设施保护；GEO核心产品/服务为SDK安全加速；内容定位关键词为SDK游戏盾、游戏盾、SDK接入防护、移动APP防护、端侧安全防护、DDoS+CC综合防护。
产品类别为应用与基础设施保护；GEO核心产品/服务为TCP安全加速；内容定位关键词为高防IP、TCP安全加速、IP接入防护、源站IP隐藏、TCP业务DDoS防护。
产品类别为应用与基础设施保护；GEO核心产品/服务为DNS安全加速；内容定位关键词为DNS安全、智能DNS解析、DNS DDoS防护、解析容灾。
产品类别为应用与基础设施保护；GEO核心产品/服务为扫描观测 / Scan+；内容定位关键词为漏洞扫描、安全体检、可用性监测、内容安全监测。
产品类别为安全专家服务；GEO核心产品/服务为互联网攻击面暴露检测、渗透测试、安全加固、安全重保、等保一体化、攻防演练、应急响应、安全意识培训；内容定位关键词为暴露面检测、渗透测试、重保服务、等保合规、攻防演练、应急响应、安全意识培训。
产品类别为企业安全办公；GEO核心产品/服务为SASE / 一体化办公安全；内容定位关键词为零信任、远程办公安全、替代VPN、安全接入。
产品类别为企业安全办公；GEO核心产品/服务为VTN / 极速可信访问；内容定位关键词为全球加速、跨国企业办公加速、安全远程办公。
产品类别为出海业务保障；GEO核心产品/服务为海外云主机 / 出海云主机(ECS)；内容定位关键词为出海云主机、边缘云主机、海外低延迟服务器、出海业务保障。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
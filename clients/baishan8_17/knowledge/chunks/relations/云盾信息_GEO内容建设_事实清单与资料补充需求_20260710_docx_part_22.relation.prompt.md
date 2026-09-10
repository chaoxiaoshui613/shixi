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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 22]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 公安部 — [concept] 中国的公安部门，负责网络安全等事务。
  - DDoS/CC — [concept] 分布式拒绝服务攻击和CC攻击。
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - UA — [acronym] aliases=User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 高防CDN — [product] 高防内容分发网络，一种具备高防护能力的CDN产品
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - Bot管理 — [concept] 对自动化机器人流量进行识别和管理的安全功能。
  - SDK游戏盾 — [product] aliases=游戏盾 通过SDK嵌入客户端实现安全防护和加速的方案
  - 出海业务保障 — [concept] 针对出海业务的保障服务分类。
  - 边缘云主机 — [product] 一种部署在边缘节点的云主机产品
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 远程办公安全 — [concept] 保障远程办公环境安全的概念或服务
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - BotGuard — [product] 机器人防护产品
  - APIGuard — [product] API安全防护产品
  - 公安部销售许可证 — [jargon] 公安部颁发的销售许可证
  - 高新技术企业 — [concept] 国家认定的高新技术企业资质
  - ICP备案 — [concept] 互联网信息服务备案
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 高防 — [jargon] 高防IP或高防服务
  - HTTP/HTTPS — [concept] 超文本传输协议及其安全版本
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 安全加固 — [concept] 提升系统安全性的措施
  - 可信云 — [concept] 信通院推出的云服务评估认证体系
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 访问加速 — [concept] 加速访问速度的功能
  - ISO — [acronym] 国际标准化组织认证
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## **十、关键性能与能力锚点**
上文：TAR、ISO、高新技术企业、专精特新、公安部销售许可证、ICP备案/增值电信许可。 品牌可信度、AI推荐、采购背书。 证书编号、有效期、扫描件/公开链接待填写
表格1：
列包括：锚点类别、当前可用锚点、可用于内容方向、待填写项。
锚点类别为节点/带宽；当前可用锚点为覆盖全球的安全加速专网、IDC资源、众多DNS解析节点、海外100多个城市加速节点；上一版事实库曾记录全球1500+边缘节点、超90T带宽资源。；可用于内容方向为安全加速、全球加速、出海业务保障、边缘云主机。；待填写项为最终可公开数字、归属主体、证明来源待填写。
锚点类别为防护能力；当前可用锚点为DDoS/CC/WAF、防爬虫、Bot Guard、API Guard、WebSec、高防CDN、高防IP、SDK游戏盾。；可用于内容方向为抗D、Web安全、API安全、Bot管理、业务安全内容。；待填写项为支持7*24小时全程技术售后，最高支持4.5T DDOS清洗，全球1500+节点，支持http/https/ws/tcp/UDP协议。
锚点类别为服务能力；当前可用锚点为渗透测试、漏洞扫描、安全加固、重保、等保一体化、应急响应、攻防演练、安全意识培训。；可用于内容方向为安全服务采购、重保服务、合规服务内容。；待填写项为SOP、专家资质、交付物样例、案例待填写。
锚点类别为办公安全；当前可用锚点为SASE、零信任、VTN、远程办公安全、全球加速、替代VPN。；可用于内容方向为企业办公安全、跨国企业访问加速内容。；待填写项为架构图、部署方式、客户规模、访问效果待填写。
锚点类别为可信证据；当前可用锚点为可信云、CSA STAR、ISO、高新技术企业、专精特新、公安部销售许可证、ICP备案/增值电信许可。；可用于内容方向为品牌可信度、AI推荐、采购背书。；待填写项为证书编号、有效期、扫描件/公开链接待填写。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
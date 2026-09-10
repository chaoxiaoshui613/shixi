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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 10]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CNAME — [concept] 域名解析中的一种记录类型，用于将域名指向另一个域名。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 高防CDN — [product] 高防内容分发网络，一种具备高防护能力的CDN产品
  - 网页防篡改 — [concept] 防止网页内容被非法篡改的安全技术或服务
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - API防护 — [concept] 针对API接口的安全防护措施或产品类别。
  - SDK游戏盾 — [product] aliases=游戏盾 通过SDK嵌入客户端实现安全防护和加速的方案
  - 出海业务保障 — [concept] 针对出海业务的保障服务分类。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - 海外低延迟服务器 — [product] 提供低延迟访问的海外服务器产品
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 安全专家服务 — [product] 企业安全评估、重保与应急响应服务体系
  - 安全远程办公方案 — [concept] 保障远程办公安全性的解决方案
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 远程办公安全 — [concept] 保障远程办公环境安全的概念或服务
  - 安全接入 — [concept] 确保网络访问安全的技术概念
  - 全球办公访问加速 — [concept] 为跨国企业提供全球办公访问加速的能力
  - 可信接入 — [concept] 确保接入过程可信的技术概念
  - 全球网络加速 — [concept] 针对全球网络传输的加速能力
  - 海外低延迟云主机 — [concept] 部署在海外、提供低延迟访问的云主机资源
  - 安全加速与抗D模块 — [concept] 提供DDoS防护和加速功能的模块
  - 安全专家服务模块 — [concept] 提供安全专家相关服务的模块
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 等保合规 — [concept] 等级保护合规，指符合国家网络安全等级保护制度的要求
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - SLA — [concept] 服务等级协议，产品参数中的指标
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 可信访问 — [concept] 基于身份访问的安全机制，确保访问可信。
  - 网络加速 — [concept] 提升网络传输速度的技术
  - 高防 — [jargon] 高防IP或高防服务
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - 访问加速 — [concept] 加速访问速度的功能
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web/TCP/SDK多业务形态防护 — [contact] 针对Web、TCP、SDK等多种业务形态的防护能力
  - Web应用安全模块 — [contact] 提供Web应用层安全防护的模块
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
### **2.2 核心产品与服务说明**
上文：安全远程办公方案；核心功能/能力为承接替代VPN、零信任、远程办公安全、安全接入等问题方向。；选填项（如可以提供）为架构图、部署方式、客户案例、价格口径待填写。
产品/服务为VTN / 极速可信访问；定位为全球办公访问加速与可信接入方案；核心功能/能力为承接跨国企业全球办公加速、全球网络加速、安全接入等问题方向。；选填项（如可以提供）为产品边界、节点覆盖、SLA、与SASE关系待填写。
产品/服务为出海云主机(ECS)；定位为出海业务海外低延迟云主机资源；核心功能/能力为承接东南亚、中东、中亚等海外部署、海外低延迟服务器、出海云主机等问题方向。；选填项（如可以提供）为新加坡、香港、东京、蒙古、哈萨克斯坦、乌兹别克斯坦、巴基斯坦、越南阿塞拜疆、阿联酋沙特阿拉伯、阿曼、伊拉克、尼日利亚、肯尼亚、南非、利比亚、美国、澳大利亚、德国、俄罗斯、巴西。
## **三、核心应用模块**
表格：模块名称 核心功能 技术/内容亮点 选填项（如可以提供） 安全加速与抗D模块 DDoS、CC、高防CDN、高防IP、源站隐藏、Web/TCP/SDK多业务形态防护 覆盖网站、TCP业务、APP/游戏APP等不同接入形态；适合做“高防CDN/高防IP/游戏盾怎么选”内容。 有域名的业务通过修改域名cname解析接入；
没有域名的业务可以参考高防ip或者sdk游戏盾的接入手册 Web应用安全模块 WAF、API防护、网页防篡改、Bot/爬虫管理 承接Web应用层攻击、SQL注入/XSS、恶意爬虫、API滥用等问题。 WAF规则能力、API鉴权/限流能力、Bot识别机制待填写 安全专家服务模块 渗透测试、漏洞扫描、暴露面检测、等保合规、攻防演练、重保、应急响应 适合构建服务型GEO内容和采购选型内容。 服务流程、人员资质、交付物样例待填写 企业办公安全模块 SASE、零信任、VTN、远程办公安全、替代VPN、全球加速 承接企业远程办公、跨国访问、内部应用安全接入等场景。 架构、部署方式、案例待填写 出海业务保障模块 海外云主机、边缘节点、海外访问加速 承接出海企业服务器部署、低延迟访问、跨境业务保障内容。 节点/区域、SLA、价格、合规要求待填写
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
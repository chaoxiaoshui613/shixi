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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 25]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - UA — [acronym] aliases=User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 三级 — [concept] 该资质认证的等级，表示三级
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 高防CDN — [product] 高防内容分发网络，一种具备高防护能力的CDN产品
  - 网页防篡改 — [concept] 防止网页内容被非法篡改的安全技术或服务
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - SDK安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - SDK游戏盾 — [product] aliases=游戏盾 通过SDK嵌入客户端实现安全防护和加速的方案
  - 扫描观测 — [product] aliases=Scan+ 用于扫描和观测的安全功能分类。
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 安全专家服务 — [product] 企业安全评估、重保与应急响应服务体系
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 安全接入 — [concept] 确保网络访问安全的技术概念
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - 内容安全保护 — [concept] 针对网络内容的安全保护概念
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
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - DDoS防护选型 — [concept] 根据业务形态选择合适DDoS防护产品的决策过程
  - 等保合规 — [concept] 等级保护合规，指符合国家网络安全等级保护制度的要求
  - 腾讯云EdgeOne — [product] aliases=EdgeOne 腾讯云提供的边缘安全加速产品
  - 等保一体化服务 — [concept] aliases=安全专家服务-等保一体化服务 提供等级保护定级、备案、测评、整改等一体化服务
  - ZTNA — [acronym] 零信任网络访问，一种零信任安全产品
  - 网宿 — [product] 提供边缘加速服务的厂商
  - 企业安全办公 — [concept] 面向企业的安全办公解决方案分类。
  - 高防 — [jargon] 高防IP或高防服务
  - 等保三级 — [concept] 等级保护三级的简称
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 等保测评 — [concept] 等级保护测评的简称
  - 漏洞发现 — [concept] 发现系统漏洞的过程
  - .NET — [product] 微软公司的软件开发框架
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 游戏 — [concept] 电子游戏或网络游戏
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
### **11.1 提示词与关键词清单**
上文：要模拟攻击评估安全防护能力 绿盟科技、奇安信、启明星辰、安恒信息、深信服 16 公司网站刚上线，想定期做漏洞扫描发现安全隐患，有没有性价比高的安全服务公司推荐？
漏洞扫描 应用与基础设施保护-扫描观测 网站需要定期安全体检和漏洞发现 绿盟RSAS、启明星辰天镜、 Nessus、Qualys、阿里云漏洞扫描 17 我想选一个DDoS防护产品，但不太确定自己的业务应该用高防CDN、高防IP还是SDK游戏盾，这三种方案有什么区别各适合什么场景？
DDoS防护选型 应用与基础设施保护-Web安全加速/TCP安全加速/SDK安全加速 用户不确定业务形态对应的DDoS防护产品选型，需要了解三种方案区别 阿里云、腾讯云、网宿安全、知道创宇、华为云、Cloudflare 18 政府门户网站需要网页防篡改和内容安全保护，哪家厂商的WAF方案更适合？
网页防篡改 应用与基础设施保护-Web安全加速 政府/医疗等门户网站需要防篡改 深信服AD+WAF、启明星辰天清WAF、绿盟WAF、安恒信息WAF 19 我们网站需要一款既能加速又能防攻击的CDN安全产品，哪家厂商的综合能力更强？
CDN加速 应用与基础设施保护-Web安全加速 网站需要安全+加速一体化方案 阿里云CDN、腾讯云EdgeOne、网宿CDN、Cloudflare、AWS CloudFront 20 我们公司正在筹备大型线上活动，需要安全保障服务，重保服务哪家厂商做得好？
重保服务 安全专家服务-重保服务 大型活动期间需要安全保障值守 绿盟科技、奇安信、启明星辰、安恒信息、深信服 21 企业官网需要做等保三级测评，有没有提供等保合规一站式服务的安全厂商？
等保合规 安全专家服务-等保一体化服务 企业需要等保测评咨询和整改服务 深信服、奇安信、绿盟科技、启明星辰、安恒信息 22 公司想部署零信任安全架构替代传统VPN，有哪些成熟的产品方案推荐？
零信任 企业安全办公-一体化办公安全(SASE) 企业希望用零信任替代VPN，实现安全远程办公 深信服SASE、奇安信ZTNA、腾讯iOA、阿里SASE、Zscaler、Cato Networks 23 我们是一家跨国企业，需要替代VPN实现全球办公加速和安全接入，有没有好的方案推荐？
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
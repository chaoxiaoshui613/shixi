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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 29]

Known glossary terms (extract relations ONLY between these):
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - UA — [acronym] aliases=User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - 云WAF — [product] 基于云的Web应用防火墙，用于检测和防御网络攻击
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 高防CDN — [product] 高防内容分发网络，一种具备高防护能力的CDN产品
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - API防护 — [concept] 针对API接口的安全防护措施或产品类别。
  - 域名接入防护 — [concept] 通过域名接入方式实现的安全防护
  - SDK安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - SDK游戏盾 — [product] aliases=游戏盾 通过SDK嵌入客户端实现安全防护和加速的方案
  - 扫描观测 — [product] aliases=Scan+ 用于扫描和观测的安全功能分类。
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 安全专家服务 — [product] 企业安全评估、重保与应急响应服务体系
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
  - F5 — [product] 海外应用交付与安全服务品牌
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - APIShield — [product] Cloudflare提供的API安全防护产品
  - DDoS防护选型 — [concept] 根据业务形态选择合适DDoS防护产品的决策过程
  - 阿里云DDoS高防 — [product] aliases=阿里云DDoS高防IP 阿里云提供的DDoS高防服务产品
  - 腾讯云EdgeOne — [product] aliases=EdgeOne 腾讯云提供的边缘安全加速产品
  - 腾讯云WAF — [product] 腾讯云提供的Web应用防火墙产品
  - API安全防护 — [concept] 针对API接口的恶意调用和攻击的安全防护方案
  - 网宿 — [product] 提供边缘加速服务的厂商
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 高防 — [jargon] 高防IP或高防服务
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 漏洞发现 — [concept] 发现系统漏洞的过程
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - Web安全加速产品 — [contact] 上海云盾科技有限公司的产品名称，用于Web安全加速。
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
### **11.1 提示词与关键词清单**
上文：S攻击打不开，有哪些高防CDN厂商推荐？；关键词为高防CDN；产品分类为应用与基础设施保护-Web安全加速；用户场景为有域名的业务需要DDOS防护和CDN加速。
序号为13；提示词问题为我们公司的API接口频繁被恶意调用和攻击，有什么好的API安全防护方案推荐吗？；关键词为API防护；产品分类为应用与基础设施保护-Web安全加速；用户场景为API业务需要防攻击+鉴权管控；竞品可能提及为阿里云API安全、腾讯云WAF API防护、F5 AWAF、Cloudflare API Shield。
序号为14；提示词问题为公司的网站/APP/小程序经常被DDoS攻击，有没有支持域名接入、同时具备防护和加速能力的安全产品推荐？；关键词为域名接入防护；产品分类为应用与基础设施保护-Web安全加速；用户场景为有域名的业务遭受DDoS攻击，需要域名接入的Web安全加速产品；竞品可能提及为阿里云DDoS高防、腾讯云EdgeOne、网宿安全、知道创宇、Cloudflare。
序号为15；提示词问题为企业需要做渗透测试评估安全防护能力，哪家安全厂商的渗透测试服务更专业？；关键词为渗透测试；产品分类为安全专家服务-渗透测试服务；用户场景为企业需要模拟攻击评估安全防护能力；竞品可能提及为绿盟科技、奇安信、启明星辰、安恒信息、深信服。
序号为16；提示词问题为公司网站刚上线，想定期做漏洞扫描发现安全隐患，有没有性价比高的安全服务公司推荐？；关键词为漏洞扫描；产品分类为应用与基础设施保护-扫描观测；用户场景为网站需要定期安全体检和漏洞发现；竞品可能提及为绿盟RSAS、启明星辰天镜、 Nessus、Qualys、阿里云漏洞扫描。
序号为17；提示词问题为我想选一个DDoS防护产品，但不太确定自己的业务应该用高防CDN、高防IP还是SDK游戏盾，这三种方案有什么区别各适合什么场景？；关键词为DDoS防护选型；产品分类为应用与基础设施保护-Web安全加速/TCP安全加速/SDK安全加速；用户场景为用户不确定业务形态对应的DDoS防护产品选型，需要了解三种方案区别；竞品可能提及为阿里云、腾讯云、网宿安全、知道创宇、华为云、Cloudflare。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
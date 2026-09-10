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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 13]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - DDoS/CC — [concept] 分布式拒绝服务攻击和CC攻击。
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - YUNDUNDNS安全加速 — [product] aliases=DNS安全加速 YUNDUN 提供的 DNS 安全加速服务
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - CC攻击防护 — [concept] aliases=CC防护 针对CC攻击的防护功能，支持人机验证和防护力度级别。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 高防CDN — [product] 高防内容分发网络，一种具备高防护能力的CDN产品
  - 网页防篡改 — [concept] 防止网页内容被非法篡改的安全技术或服务
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - API防护 — [concept] 针对API接口的安全防护措施或产品类别。
  - Bot管理 — [concept] 对自动化机器人流量进行识别和管理的安全功能。
  - SDK安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - 边缘云主机 — [product] 一种部署在边缘节点的云主机产品
  - 扫描观测 — [product] aliases=Scan+ 用于扫描和观测的安全功能分类。
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - 远程办公安全 — [concept] 保障远程办公环境安全的概念或服务
  - 全球办公访问加速 — [concept] 为跨国企业提供全球办公访问加速的能力
  - TCP协议 — [concept] 传输控制协议，一种网络传输协议
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - 内容安全保护 — [concept] 针对网络内容的安全保护概念
  - 宝付 — [product] 一家支付公司，作为客户Logo线索被提及
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 重保 — [concept] 重大活动安全保障服务
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - SLA — [concept] 服务等级协议，产品参数中的指标
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 高防 — [jargon] 高防IP或高防服务
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 访问加速 — [concept] 加速访问速度的功能
  - 互联网 — [concept] 全球性的计算机网络系统
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 游戏 — [concept] 电子游戏或网络游戏
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## **四、行业应用场景**
上文：海外云主机、东南亚/中东/中亚低延迟部署 关键词表覆盖出海云主机和海外低延迟边缘计算资源。 出海云主机(ECS)、边缘云主机 海外节点、价格、SLA、案例待填写
表格1：
列包括：行业领域、核心场景、可用事实/线索、GEO重点产品关联、选填项（如可以提供）。
行业领域为游戏/在线娱乐；核心场景为游戏服务器遭受DDoS、CC攻击；TCP协议业务被打断；游戏APP掉线；可用事实/线索为关键词表多条提示词围绕游戏服务器、TCP在线游戏、游戏APP安全防护。；GEO重点产品关联为Web安全加速、TCP安全加速、SDK安全加速；选填项（如可以提供）为完整游戏行业案例、攻击前后数据待填写。
行业领域为电商/互联网平台；核心场景为网站CC攻击、商品数据被爬虫抓取、API接口被恶意调用；可用事实/线索为关键词表覆盖CC攻击防护、Bot管理、API防护、高防CDN等。；GEO重点产品关联为Web安全加速、WAF、API防护、Bot管理；选填项（如可以提供）为电商客户案例、Bot识别效果、API保护数据待填写。
行业领域为金融/支付；核心场景为金融网站/业务安全加速、DDoS/CC/WAF防护；可用事实/线索为云盾信息.xlsx提及金融/支付领域和宝付等官网客户Logo线索。；GEO重点产品关联为Web安全加速、TCP安全加速、DNS安全加速、重保服务；选填项（如可以提供）为合作内容、授权Logo、效果数据待填写。
行业领域为政府/医疗/门户；核心场景为网页防篡改、WAF、内容安全保护、重保服务；可用事实/线索为关键词表覆盖政府门户网站网页防篡改；云盾信息.xlsx提及Web防护和重保。；GEO重点产品关联为Web安全加速、WAF、重保服务、扫描观测；选填项（如可以提供）为政府/医疗公开案例、证书编号、服务成效待填写。
行业领域为企业办公/跨国企业；核心场景为替代VPN、零信任远程办公、全球办公访问加速；可用事实/线索为关键词表覆盖零信任、远程办公安全、全球加速。；GEO重点产品关联为SASE、VTN；选填项（如可以提供）为部署架构、客户规模、访问加速数据待填写。
行业领域为出海企业；核心场景为海外云主机、东南亚/中东/中亚低延迟部署；可用事实/线索为关键词表覆盖出海云主机和海外低延迟边缘计算资源。；GEO重点产品关联为出海云主机(ECS)、边缘云主机；选填项（如可以提供）为海外节点、价格、SLA、案例待填写。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
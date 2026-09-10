You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

Use these predicate types:
- has_attribute   — 具有静态属性、指标或描述
- has_event       — 发生带时间锚点的事件或状态变化
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like. The only exception is has_event: its object is a concise event name and the pipeline will materialize an event node after validating the evidence.
3. Choose the representation that matches the assertion, not the document title or domain:
   - has_event: a real action, state transition, achievement, release, approval, failure, or other occurrence with an explicit temporal anchor. The object is the short event name WITHOUT the date; the context must retain the exact date/period and event wording.
   - has_attribute: a static property, metric, literal value, description, contact detail, or other fact that should remain attached to the subject rather than becoming a node.
   - Other predicates: a supported semantic relation. Do not select part_of, depends_on, uses, or has_capability merely because entities occur in the same dated list or table row.
   - Record metadata alone (certificate number, patent number, application/issue/expiry date, model number, report field) is not an event. Keep it as has_attribute evidence unless the source explicitly states a real change or achievement.
4. confidence: high = explicitly stated, medium = clearly implied, low = inferred
5. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
6. Use has_contact only for a real public contact endpoint: a phone, email, website, or similar reachable entry paired with a contact label such as phone, hotline, email, website, or customer service. Keep the label and exact value together as the object; contact endpoints may become entities. A generic 'label: value' pattern is not contact. Dates, people, certificate/patent/report numbers, model numbers, addresses in records, and arbitrary table fields must never use has_contact.
   Only a real explicit public contact endpoint may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities. A dated achievement is still allowed as has_event; the metric belongs in that event's evidence.
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
7. Only extract facts with clear supporting text — don't invent
8. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "has_event|has_attribute|provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "event|attribute|capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 3]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 公安部 — [concept] 中国的公安部门，负责网络安全等事务。
  - 增值电信业务经营许可证 — [concept] 经营增值电信业务所需的许可证
  - DDoS/CC — [concept] 分布式拒绝服务攻击和CC攻击。
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - UA — [acronym] aliases=User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - SaaS — [acronym] aliases=软件即服务 软件即服务模式
  - YUNDUNDNS安全加速 — [product] aliases=DNS安全加速 YUNDUN 提供的 DNS 安全加速服务
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 云盾安全 — [product] 白山云全资收购的安全产品线名称。
  - ISO27001 — [acronym] aliases=信息安全管理体系认证 信息安全管理体系国际标准。
  - ISO20000 — [acronym] aliases=IT服务管理体系认证 信息技术服务管理体系国际标准
  - ISO22301 — [acronym] aliases=业务连续性管理体系认证 业务连续性管理体系国际标准。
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
  - 云盾安全加速服务 — [product] 云盾推出的安全加速服务产品
  - 全链路HTTPS加密 — [concept] 实现全链路HTTPS加密的技术能力
  - 电商云盾 — [product] 面向电商行业的云盾服务
  - 金融云盾 — [product] 面向金融行业的云盾服务
  - 游戏云盾 — [product] 面向游戏行业的云盾服务
  - 可信云企业级SaaS认证 — [jargon] 针对企业级SaaS服务的可信云认证
  - 下一代WAF — [product] 下一代Web应用防火墙产品
  - BotGuard — [product] 机器人防护产品
  - APIGuard — [product] API安全防护产品
  - 天机塔风险感知平台 — [product] 风险感知平台产品
  - 盾眼 — [product] 云盾推出的安全产品
  - 盾网 — [product] 云盾推出的安全产品
  - 移动安全加速 — [product] 面向移动端的安全加速服务
  - 零信任业务安全 — [product] 基于零信任理念的业务安全服务
  - GEO安全加速网络 — [product] GEO安全加速网络产品
  - SASE国际版 — [product] SASE的国际版本
  - 公安部销售许可证 — [jargon] 公安部颁发的销售许可证
  - 安全重保服务 — [concept] 重大活动期间的安全保障服务
  - 重大活动保障 — [concept] 针对重大活动的安全保障服务
  - CSASTAR认证 — [concept] 云安全联盟推出的云安全评估认证
  - ISO9001 — [concept] 质量管理体系国际标准
  - 高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 专精特新中小企业 — [concept] 具有专业化、精细化、特色化、新颖化特征的中小企业资质
  - ICP备案 — [concept] 互联网信息服务备案
  - 公安备案 — [concept] 公安机关要求的网站备案
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 重保 — [concept] 重大活动安全保障服务
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - SLA — [concept] 服务等级协议，产品参数中的指标
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 高防 — [jargon] 高防IP或高防服务
  - 可信云 — [concept] 信通院推出的云服务评估认证体系
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 访问加速 — [concept] 加速访问速度的功能
  - ISO — [acronym] 国际标准化组织认证
  - 互联网 — [concept] 全球性的计算机网络系统
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 游戏 — [concept] 电子游戏或网络游戏
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 云端WebSec — [contact] 云端Web安全产品
  - Web安全防护系统 — [contact] Web安全防护系统产品
  - Web安全防护系统公安部销售许可证 — [contact] 公安部颁发的Web安全防护系统销售许可证明
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## **四、行业应用场景**
表格：行业领域 核心场景 可用事实/线索 GEO重点产品关联 选填项（如可以提供） 游戏/在线娱乐 游戏服务器遭受DDoS、CC攻击；TCP协议业务被打断；游戏APP掉线 关键词表多条提示词围绕游戏服务器、TCP在线游戏、游戏APP安全防护。 Web安全加速、TCP安全加速、SDK安全加速 完整游戏行业案例、攻击前后数据待填写 电商/互联网平台 网站CC攻击、商品数据被爬虫抓取、API接口被恶意调用 关键词表覆盖CC攻击防护、Bot管理、API防护、高防CDN等。 Web安全加速、WAF、API防护、Bot管理 电商客户案例、Bot识别效果、API保护数据待填写 金融/支付 金融网站/业务安全加速、DDoS/CC/WAF防护 云盾信息.xlsx提及金融/支付领域和宝付等官网客户Logo线索。 Web安全加速、TCP安全加速、DNS安全加速、重保服务 合作内容、授权Logo、效果数据待填写 政府/医疗/门户 网页防篡改、WAF、内容安全保护、重保服务 关键词表覆盖政府门户网站网页防篡改；云盾信息.xlsx提及Web防护和重保。 Web安全加速、WAF、重保服务、扫描观测 政府/医疗公开案例、证书编号、服务成效待填写 企业办公/跨国企业 替代VPN、零信任远程办公、全球办公访问加速 关键词表覆盖零信任、远程办公安全、全球加速。 SASE、VTN 部署架构、客户规模、访问加速数据待填写 出海企业 海外云主机、东南亚/中东/中亚低延迟部署 关键词表覆盖出海云主机和海外低延迟边缘计算资源。 出海云主机(ECS)、边缘云主机 海外节点、价格、SLA、案例待填写
表格1：
列包括：行业领域、核心场景、可用事实/线索、GEO重点产品关联、选填项（如可以提供）。
行业领域为游戏/在线娱乐；核心场景为游戏服务器遭受DDoS、CC攻击；TCP协议业务被打断；游戏APP掉线；可用事实/线索为关键词表多条提示词围绕游戏服务器、TCP在线游戏、游戏APP安全防护。；GEO重点产品关联为Web安全加速、TCP安全加速、SDK安全加速；选填项（如可以提供）为完整游戏行业案例、攻击前后数据待填写。
行业领域为电商/互联网平台；核心场景为网站CC攻击、商品数据被爬虫抓取、API接口被恶意调用；可用事实/线索为关键词表覆盖CC攻击防护、Bot管理、API防护、高防CDN等。；GEO重点产品关联为Web安全加速、WAF、API防护、Bot管理；选填项（如可以提供）为电商客户案例、Bot识别效果、API保护数据待填写。
行业领域为金融/支付；核心场景为金融网站/业务安全加速、DDoS/CC/WAF防护；可用事实/线索为云盾信息.xlsx提及金融/支付领域和宝付等官网客户Logo线索。；GEO重点产品关联为Web安全加速、TCP安全加速、DNS安全加速、重保服务；选填项（如可以提供）为合作内容、授权Logo、效果数据待填写。
行业领域为政府/医疗/门户；核心场景为网页防篡改、WAF、内容安全保护、重保服务；可用事实/线索为关键词表覆盖政府门户网站网页防篡改；云盾信息.xlsx提及Web防护和重保。；GEO重点产品关联为Web安全加速、WAF、重保服务、扫描观测；选填项（如可以提供）为政府/医疗公开案例、证书编号、服务成效待填写。
行业领域为企业办公/跨国企业；核心场景为替代VPN、零信任远程办公、全球办公访问加速；可用事实/线索为关键词表覆盖零信任、远程办公安全、全球加速。；GEO重点产品关联为SASE、VTN；选填项（如可以提供）为部署架构、客户规模、访问加速数据待填写。
行业领域为出海企业；核心场景为海外云主机、东南亚/中东/中亚低延迟部署；可用事实/线索为关键词表覆盖出海云主机和海外低延迟边缘计算资源。；GEO重点产品关联为出海云主机(ECS)、边缘云主机；选填项（如可以提供）为海外节点、价格、SLA、案例待填写。
## **五、已收录标杆项目与落地案例**
表格：案例方向 当前可用信息 可用于内容生产的边界 选填项（如可以提供） 金融/支付客户案例 云盾信息.xlsx记录官网客户Logo展示宝付等。 仅可写“官网展示客户Logo/客户线索”，不得写合作内容或效果。 合作单位、项目背景、攻击/性能问题、云盾方案、成果数据、是否可公开待填写 安全/企业服务客户案例 云盾信息.xlsx记录官网客户Logo展示斗象科技、墨云科技、PINGANSEC等。 仅可写“官网展示客户Logo/客户线索”。 合作内容、项目效果、授权口径待填写 互联网/电商/游戏案例 云盾信息.xlsx记录发展历程提到电商云盾、金融云盾、游戏云盾等行业化服务。 可作为行业方向线索，不可写成具体客户案例。 至少1个游戏/电商/互联网完整案例待填写 重保/重大活动案例 云盾信息.xlsx提及安全重保服务；上一版事实库记录官网曾提及重大活动保障线索。 未获证明材料前只作待确认线索。 重保项目名称、服务内容、值守周期、结果数据、授权证明待填写
表格1：
列包括：案例方向、当前可用信息、可用于内容生产的边界、选填项（如可以提供）。
案例方向为金融/支付客户案例；当前可用信息为云盾信息.xlsx记录官网客户Logo展示宝付等。；可用于内容生产的边界为仅可写“官网展示客户Logo/客户线索”，不得写合作内容或效果。；选填项（如可以提供）为合作单位、项目背景、攻击/性能问题、云盾方案、成果数据、是否可公开待填写。
案例方向为安全/企业服务客户案例；当前可用信息为云盾信息.xlsx记录官网客户Logo展示斗象科技、墨云科技、PINGANSEC等。；可用于内容生产的边界为仅可写“官网展示客户Logo/客户线索”。；选填项（如可以提供）为合作内容、项目效果、授权口径待填写。
案例方向为互联网/电商/游戏案例；当前可用信息为云盾信息.xlsx记录发展历程提到电商云盾、金融云盾、游戏云盾等行业化服务。；可用于内容生产的边界为可作为行业方向线索，不可写成具体客户案例。；选填项（如可以提供）为至少1个游戏/电商/互联网完整案例待填写。
案例方向为重保/重大活动案例；当前可用信息为云盾信息.xlsx提及安全重保服务；上一版事实库记录官网曾提及重大活动保障线索。；可用于内容生产的边界为未获证明材料前只作待确认线索。；选填项（如可以提供）为重保项目名称、服务内容、值守周期、结果数据、授权证明待填写。
## **六、发展历程**
表格：时间 事件 来源 2014 云盾安全加速服务推出。 来源：云盾信息.xlsx；是否作为公司/品牌发展起点待确认 2015 推出安全加速2.0并实现全链路HTTPS加密。 来源：云盾信息.xlsx 2016 推出电商云盾、金融云盾、游戏云盾。 来源：云盾信息.xlsx 2017 升级3.0并获得可信云企业级SaaS认证。 来源：云盾信息.xlsx；证书编号待填写 2019 推出下一代WAF、Bot Guard、API Guard、天机塔风险感知平台。 来源：云盾信息.xlsx 2020 推出盾眼、盾网、移动安全加速。 来源：云盾信息.xlsx 2021 发布SASE。 来源：云盾信息.xlsx 2022 推出零信任业务安全、GEO安全加速网络，并获得相关企业荣誉。 来源：云盾信息.xlsx；荣誉清单待填写 2023 推出云端WebSec、SASE国际版、海外云主机等。 来源：云盾信息.xlsx 2024 Web安全防护系统获得公安部销售许可证。 来源：云盾信息.xlsx；许可证编号、有效期待填写
表格1：
列包括：时间、事件、来源。
时间为2014；事件为云盾安全加速服务推出。；来源为来源：云盾信息.xlsx；是否作为公司/品牌发展起点待确认。
时间为2015；事件为推出安全加速2.0并实现全链路HTTPS加密。；来源为来源：云盾信息.xlsx。
时间为2016；事件为推出电商云盾、金融云盾、游戏云盾。；来源为来源：云盾信息.xlsx。
时间为2017；事件为升级3.0并获得可信云企业级SaaS认证。；来源为来源：云盾信息.xlsx；证书编号待填写。
时间为2019；事件为推出下一代WAF、Bot Guard、API Guard、天机塔风险感知平台。；来源为来源：云盾信息.xlsx。
时间为2020；事件为推出盾眼、盾网、移动安全加速。；来源为来源：云盾信息.xlsx。
时间为2021；事件为发布SASE。；来源为来源：云盾信息.xlsx。
时间为2022；事件为推出零信任业务安全、GEO安全加速网络，并获得相关企业荣誉。；来源为来源：云盾信息.xlsx；荣誉清单待填写。
时间为2023；事件为推出云端WebSec、SASE国际版、海外云主机等。；来源为来源：云盾信息.xlsx。
时间为2024；事件为Web安全防护系统获得公安部销售许可证。；来源为来源：云盾信息.xlsx；许可证编号、有效期待填写。
## **七、知识产权与资质荣誉**
表格：类型 名称/事实 待填写项 资质/认证 可信云企业级SaaS认证 证书编号、认证机构、有效期待填写 资质/认证 CSA STAR认证 证书编号、认证范围、有效期待填写 体系认证 ISO20000、ISO27001、ISO9001、ISO22301 证书编号、认证机构、有效期待填写 企业资质 高新技术企业 证书编号、有效期、主体名称待填写 企业资质 专精特新中小企业 认定部门、批次、证明文件待填写 产品许可 Web安全防护系统公安部销售许可证 许可证编号、产品全称、有效期待填写 备案/许可 ICP备案、增值电信业务经营许可证、公安备案 核准当前官网页脚与证照编号待填写 知识产权 专利、软著、商标、标准、检测报告 名称、编号、权利人、状态、查询链接待填写 行业协会/标准 企业标准/行业标准/协会会员 标准号、参与身份、协会名称待填写
表格1：
列包括：类型、名称/事实、待填写项。
类型为资质/认证；名称/事实为可信云企业级SaaS认证；待填写项为证书编号、认证机构、有效期待填写。
类型为资质/认证；名称/事实为CSA STAR认证；待填写项为证书编号、认证范围、有效期待填写。
类型为体系认证；名称/事实为ISO20000、ISO27001、ISO9001、ISO22301；待填写项为证书编号、认证机构、有效期待填写。
类型为企业资质；名称/事实为高新技术企业；待填写项为证书编号、有效期、主体名称待填写。
类型为企业资质；名称/事实为专精特新中小企业；待填写项为认定部门、批次、证明文件待填写。
类型为产品许可；名称/事实为Web安全防护系统公安部销售许可证；待填写项为许可证编号、产品全称、有效期待填写。
类型为备案/许可；名称/事实为ICP备案、增值电信业务经营许可证、公安备案；待填写项为核准当前官网页脚与证照编号待填写。
类型为知识产权；名称/事实为专利、软著、商标、标准、检测报告；待填写项为名称、编号、权利人、状态、查询链接待填写。
类型为行业协会/标准；名称/事实为企业标准/行业标准/协会会员；待填写项为标准号、参与身份、协会名称待填写。
## **八、研发团队与专家资产**
表格：项目 内容 状态 团队背景 官网 具体成员姓名、职务、履历、是否可公开待填写 创始人/首席专家 待填写 待填写 技术顾问/合作专家 待填写 待填写
表格1：
列包括：项目、内容、状态。
项目为团队背景；内容为官网；状态为具体成员姓名、职务、履历、是否可公开待填写。
项目为创始人/首席专家；内容为待填写；状态为待填写。
项目为技术顾问/合作专家；内容为待填写；状态为待填写。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
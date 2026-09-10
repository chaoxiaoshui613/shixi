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

Document: Web安全加速解决方案.pdf [part 2]

Known glossary terms (reference these as subjects):
  - 纵深安全加速 — [concept] YUNDUN的产品理念，融合安全与加速。
  - 公安部 — [concept] 中国的公安部门，负责网络安全等事务。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 大数据 — [concept] 用于安全分析的技术
  - IPv6 — [acronym] 互联网协议第六版
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 非标端口 — [concept] 非标端口，指非默认的端口号。
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 上海久事公共交通集团有限公司 — [concept] aliases=原巴士公交集团 一家国有独资专业从事城市公交客运的大型骨干企业，下辖5家区域性公交营运企业。
  - 统一边缘云安全平台 — [product] 白山提供的统一边缘云安全平台，用于提供云防和态势感知等安全防护。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - 态势感知 — [product] 网络安全态势感知系统，用于监测和分析安全威胁。
  - 重保驻场 — [product] 重大活动期间提供原厂驻场的安全保障服务。
  - 应急演练 — [product] 针对安全事件的应急响应演练服务。
  - 运营可视化 — [product] 将运营状态可视化展示的服务或功能。
  - 在线高可用 — [concept] 系统在线运行的高可用性指标。
  - 年度攻防演练 — [concept] 每年进行的网络安全攻防演练活动。
  - Allinone产品设计理念 — [concept] 一种产品设计理念，强调一体化集成。
  - 多租户 — [concept] 支持多个租户共享同一系统资源的架构特性。
  - 云原生 — [concept] 一种基于云计算架构的应用开发和部署理念。
  - 虚拟化 — [concept] 将物理资源抽象为虚拟资源的技术。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 重保 — [concept] 重大活动安全保障服务
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 调度算法 — [concept] 用于根据终端信誉和攻击情况分配服务节点的算法
  - 高防 — [jargon] 高防IP或高防服务
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 驻场服务 — [product] 派驻人员现场提供安全服务
  - 智能备源 — [concept] 智能备用源服务
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 智能路由 — [concept] 根据网络状况自动选择最优路径的技术
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - 生活服务 — [concept] 提供日常生活相关服务的行业
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 专家服务
专业安全专家和服务团队在线值守+驻场服务+应急响应
实践场景：
护网行动
重保（两会/阅兵/建党“100周年”）
最佳实践：
中华人民共和国中央人民政府www.gov.cn
中华人民共和国公安部
Web安全加速案例篇
## 典型案例1：中国政府网
白山基于全球1700+节点、80T储备带宽，通过自身技术力量和专属的专家团队为中国政府网构建纵深安全加速动态保障体系，为两会重点保驾护航。在会前、会中、会后三个阶段做了充足的准备预案。两会期间全国用户访问体验优秀、0次事故、流量突发时服务平稳。
相关产品：WAF、DDoS防护、全站加速、智能路由、DNS防护、智能备源、7\*24小时专家服务、运营可视化
关键实施成果
安全事故
0次
相比未加速性能提升
200%
源站减压
87%
持续在线的高可用服务
99.9%
中华人民共和国中央人民政府www.gov.cn
简繁EN注册登录
国务院
总理
新闻
政策
互动
服务
数据
国情
国家政务服务平台
习近平将出席二十国集团领导人第十六次峰会
国家主席习近平将在北京以视频方式出席10月30日至31日举行的二十国集团领导人第十六次峰会并发表重要讲话
第16届东亚峰会16th East Asia Summit
银联商务是国内领先的支付机构，累计服务包括大中型、知名企业在内的各类商户数量超过1,800万家，累计铺设终端超过2,900万台，实体服务网络覆盖中国大陆所有地级以上城市及港澳地区，并拓展至96%的县域，横跨零售批发、生活服务、金融地产、文旅教育、交通出行、医疗健康、政务公缴等多个行业。
2021年4月，白山基于自身充足的高防资源储备、优秀的调度算法、高效的回源优化以及定制平台级异构方案连续第四年中标了银联商务总公司互联网DDOS云防护综合接入服务采购项目。
相关产品：WAF、DDoS防护、全站加速、回源优化、定制化监控系统、平台级异构方案
## 关键实施成果
独享资源套餐
12组
涉及域名
500+
非标端口转发
450+
日均处理请求
1.3亿次
首页
新闻
产品
解决方案
关于我们
000 
01010
数据安全管理给敏感数据多上一把锁，对信息安全多上一份心
上海久事公共交通集团有限公司(原巴士公交集团)是一家国有独资专业从事城市公交客运的大型骨干企业，公司下辖5家区域性公交营运企业。一直以来，公交都在全面加强网站安全保护⼯作，加强网站安全监测、测评和检查，查找网站安全风险和技术隐患并及时整改，提高网站抵御攻击破坏的能力。
2022年10月，白山基于统一边缘云安全平台中标久事公交信息系统网络安全服务采购项目，在隐藏久事公交源站的同时，为HTTP、HTTPS、TCP等业务系统提供云防和态势感知安全防护，显著提高久事公交各业务系统的整体安全建设水平。
相关产品： WAF、DDoS防护、态势感知、重保驻场、应急演练、7\*24小时专家服务、运营可视化
关键实施成果
业务系统接入
50+
Ipv6规模化部署
0改造
在线高可用
99.9%
年度攻防演练
2次
上海久事公共交通集团有限公司SHANGHAI JIUSHI PUBLIC TRANSPORTATION GROUP CO.,LTD
新闻中心
乘客服务
乘客呼声
公交文化
招聘信息
安全为起点，服务无终点
All in one产品设计理念，丰富产品矩阵，简单易用且支持多租户下高性能、高可用、高扩展性
汇聚应用、网络、端点、大数据、AI、云原生、虚拟化等全栈人才，并形成统一管理矩阵
基础资源
专家服务
行业经验
核心产品
组织人才
1700+边缘节点，提供全球访问一致性的用户体验
提供7\*24小时专家运营服务，重大活动原厂驻场服务，以及深度定制开发能力
超1000+客户成功服务经验，聚焦三大领域，覆盖全行业
## 打造更高速、更安全、更经济的数字体验
A 白山云科技BAISHANCLOUD
白山云科技有限公司
Copyright © 2015-2024 Baishan. All rights reserved.
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
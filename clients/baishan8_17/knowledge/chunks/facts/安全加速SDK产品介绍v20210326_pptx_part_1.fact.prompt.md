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

Document: 安全加速SDK产品介绍v20210326.pptx [part 1]

Known glossary terms (reference these as subjects):
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - .a — [concept] iOS静态库文件格式
  - 业务数据 — [concept] 业务相关的数据
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - SaaS — [acronym] aliases=软件即服务 软件即服务模式
  - DNS — [acronym] aliases=域名系统 域名系统，用于将域名解析为IP地址
  - 缓存 — [concept] 缓存数据
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 清洗能力 — [concept] 产品参数中描述流量清洗能力的指标
  - MemcachedDDoS攻击 — [concept] 利用Memcached服务器放大流量的DDoS攻击类型
  - 高防IDC — [concept] 提供高防能力的互联网数据中心
  - 高防SAAS — [concept] 以软件即服务模式提供的DDoS防护方案
  - 边缘防护节点 — [concept] 部署在网络边缘的防护节点
  - 反向代理 — [concept] 一种代理服务器模式，隐藏被保护对象
  - 节点池 — [concept] 由多个防护节点组成的资源池
  - 调度系统 — [concept] 负责节点调度分配的系统
  - 人机识别算法 — [concept] 用于区分人类用户和机器程序的算法
  - DNS解析 — [concept] 将域名转换为IP地址的过程。
  - DNS解析劫持 — [concept] 恶意篡改DNS解析结果的行为
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - AntiDDoS-SDK — [product] aliases=安全加速SDK 安全加速SDK中嵌入到APP的SDK组件，用于终端环境检测和应用安全管控。
  - 防护策略 — [concept] 用于配置防护行为的策略
  - 防护节点 — [concept] 提供防护功能的网络节点
  - 攻击目标 — [concept] 黑客试图攻击的对象
  - 高防 — [jargon] 高防IP或高防服务
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式
  - IDC — [product] 国际数据公司，提供市场情报和咨询服务
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 游戏 — [concept] 电子游戏或网络游戏
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
• - **安全加速SDK产品介绍**
CONTENT.
目录
*P01.*
产品背景
*P02.*
功能&架构
*P03.*
应用场景
*P04.*
产品优势
*P05.*
客户案例
• - **DDoS攻击现状**
黑客
控制器
肉鸡
用户
客户端
服务器
**01**
**02**
**03**
**04**
**大流量攻击常态化**
• - 2018年3月一起Memcached DDoS攻击，峰值达1.7 Tbps标志着DDoS攻击T级时代已经来临。
**CC攻击越来越精细化**
• - IDC、PC、IoT、移动端，深度模拟业务数据发起攻击；
• - 低频攻击防御难度大。
**游戏行业仍然为DDOS首先对象**
• - 游戏行业依然是DDoS攻击的首选对象，其中手机游戏是主要攻击目标。
**攻击服务高度自动化**
• - DDOS黑色产业链快速演进，攻击服务平台化、自助化，几秒内可实现超大流量攻击。
• - **传统防护方案**
## **基于高防IDC的防护方案**
**防护特点**
• - 基于高防IDC防护方案，以IDC为中心，单点服务能力有上限；
• - 进攻方有明确目标；
• - 防守方通过肉搏的方式对抗，攻击有多大，就储备多大的带宽资源。
• - **传统防护方案**
## **基于高防SAAS的防护方案**
**防护特点**
• - 基于SAAS云平台，防护前置到边缘防护节点；
• - 通过反向代理方式，隐藏被保护对象，进攻方无法获知攻击目标，实现了替身式云防护；
• - 攻击全部牵引到防御节点，依赖于节点池、调度系统、人机识别算法。
• - **传统防护不足**
**防护节点有限，单节点防护能力有限**
• - 防护节点数量有限，攻防资源严重不对等；
• - 抗海量攻击能力有限，大攻击情况下，节点稳定性差；
• - 节点调度分配集中化，节点宕机切换延迟高，对客户业务影响面大；
**DDoS被动挨打**
**DDoS资源军备竞赛**
**防护方法单一、防护成本高**
• - CC粗颗粒度防护，依赖人工设置防护策略，漏防、误防严重；
• - 防护能力依赖带宽大小和清洗能力，防护成本高；
**DNS解析风险高**
• - DNS解析生效慢，缓存机制下节点切换延迟高；
• - 通过DNS解析，节点被暴露，更有DNS解析劫持、查询攻击风险；
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
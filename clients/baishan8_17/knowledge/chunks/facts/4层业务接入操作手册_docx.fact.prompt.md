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

Document: 4层业务接入操作手册.docx

Known glossary terms (reference these as subjects):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 四层业务 — [concept] 通过IP加端口形式访问的业务类型，属于四层转发
  - 七层业务 — [concept] 通过域名或浏览器直接输入IP加端口访问的业务类型，属于七层转发
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - tcp套餐 — [product] 提供四层转发服务的套餐，包含节点分配和转发规则
  - cname值 — [concept] 用于解析高防IP的CNAME记录值，客户需在代码中调整
  - 高防ip — [concept] 传统高防服务中使用的IP资源，用于抵御DDoS攻击。
  - 转发规则 — [concept] 四层业务中配置的转发规则，默认50条
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - 七层转发 — [concept] 基于OSI七层模型的转发方式
  - 四层转发 — [concept] 基于OSI四层模型的转发方式
  - .a — [concept] iOS静态库文件格式
  - CNAME — [concept] 域名解析中的一种记录类型，用于将域名指向另一个域名。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 源IP — [concept] 源站的 IP 地址
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 高防 — [jargon] 高防IP或高防服务
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
（文档开头）
一般的域名业务为七层转发，在web安全加速那边添加配置接入
而用户的实际业务是通过：ip+端口 这种形式访问的，属于四层业务
如： 1.1.1.1:80
**Q:所有ip+端口形式访问的都是四层业务吗？**
A：不是的，如果用户的ip+端口的访问形式是直接在浏览器中输入的，那么也是属于七层的，比如在浏览器中输入：[http://1.1.1.2:80/index.html](http://1.1.1.2:80/index.html) 这种，属于七层业务，且无法接入我司防护
只有在app内，api接口调用，或者软件内部，直接针对 ip+端口发起网络请求的业务，属于四层业务，比如在代码中：socket（1.1.1.2,80），这种业务可以接入，通过tcp安全加速来接入
**Q:什么样的四层业务客户可以接入我们？**
A:业务可以修改代码，本身具有一定的代码修改能力的客户才行，因为四层转发要修改软件内部代码
**Q:代码中如何修改？**
A:有两种方式：
• - 在代码中原本直接发起网络请求的地方，将原本对源ip+端口发起网络请求的代码，改成对 cname值 +端口发起网络请求
• - 先在代码中，通过代码将cname值解析出来高防ip，接着在原本发起网络请求的地方，对解析出来的高防ip+端口发起网络请求，此方法，要新增监听代码，来实时判断cname值解析的ip是否有变动
**Q:如何接入四层业务？**
A:
第一步，开通tcp套餐，分配节点，根据用户业务形态，分配海外或者国内节点，套餐默认转发规则为50条，扩容50条一组起步
第二步，添加转发规则
第三步，解析，每个tcp套餐都有一个cname值，将此cname值提供给客户，需要客户在代码中进行代码的调整
第四步，测试，我们能做的是测试节点到源端口是否通，通的即可，业务需要用户自行测试，可以通过日志来联调，排查用户转发是否正常
日志：tcp-access-xxxx-xx-xx
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
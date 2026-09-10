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

Document: Web安全加速操作手册.pdf [part 5]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - Referer — [concept] HTTP请求头中的来源页面地址，用于访问控制
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 封禁 — [concept] 禁止特定请求或IP访问的处置动作
  - 放行 — [concept] 允许请求通过的处置动作
  - 蜜网牵引 — [concept] 将恶意请求引导至蜜网进行监测的处置动作
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 控制台 — [concept] 管理SDK配置的Web界面
  - .a — [concept] iOS静态库文件格式
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 云安全加速 — [product] 上海云盾控制台中的产品分类
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 缓存 — [concept] 缓存数据
  - 云盾控制台 — [product] 云盾产品的管理控制台
  - 统计报表 — [concept] 用于查看各项监控指标和数据的报表功能
  - 流量带宽 — [concept] 监控项目中关于流量和带宽的指标类别
  - 命中缓存流量 — [concept] 命中缓存所产生的流量指标
  - 回源总流量 — [concept] 回源请求产生的总流量指标
  - CDN流量 — [concept] CDN节点处理的流量指标
  - 带宽峰值 — [concept] 带宽使用的最高值指标
  - 访问分析 — [concept] 监控项目中关于访问情况的指标类别
  - 总请求数 — [concept] 所有请求的总数量指标
  - 加速请求数 — [concept] 经过加速处理的请求数量指标
  - 独立IP个数 — [concept] 访问来源的独立IP数量指标
  - 页面浏览量 — [concept] 页面被浏览的次数指标
  - 请求分布 — [concept] 监控项目中关于请求来源分布的指标类别
  - 浏览器分布 — [concept] 按浏览器类型统计的请求分布指标
  - ISP分布 — [concept] 按互联网服务提供商统计的请求分布指标
  - 操作系统分布 — [concept] 按操作系统类型统计的请求分布指标
  - 状态码分析 — [concept] 监控项目中关于HTTP状态码的指标类别
  - 状态码总数 — [concept] 所有状态码的总数量指标
  - 错误码总数 — [concept] 错误状态码的总数量指标
  - 错误率 — [concept] 错误请求占总请求的比例指标
  - 热点分析 — [concept] 监控项目中关于热门内容的指标类别
  - 漏洞入侵分析 — [concept] 监控项目中关于安全攻击的指标类别
  - 攻击总次数 — [concept] 攻击发生的总次数指标
  - 攻击类型总数 — [concept] 攻击类型的总数量指标
  - 攻击IP总数 — [concept] 发起攻击的IP总数量指标
  - WAF攻击趋势 — [concept] WAF拦截攻击的变化趋势指标
  - CC攻击分析 — [concept] 监控项目中关于CC攻击的指标类别
  - 攻击峰值 — [concept] 攻击强度的最高值指标
  - 肉鸡总数 — [concept] 被控制的僵尸主机总数量指标
  - Bot面板 — [concept] 监控项目中关于Bot流量的指标类别
  - 可视化推演 — [concept] 实时展示WAF攻击数据的功能
  - 操作记录 — [concept] 查看和查询Web安全加速操作日志的功能
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 攻击事件 — [concept] 发生的攻击行为记录
  - 操作系统 — [concept] 管理计算机硬件与软件资源的系统软件
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## 5.7. 统计报表
登录云盾控制台，选择【云安全加速—Web 安全加速—统计报表】
表格：项目 监控指标 可选时间 流量带宽 命中缓存流量、回源总流量、CDN流量、带宽峰值（带宽及流量趋势图支持按命中/回源、大陆/海外、节点进行查询） 今天、昨天、7天、自定义30天内 访问分析 总请求数、加速请求数、独立IP个数、页面浏览量 今天、昨天、7天、自定义30天内 请求分布 浏览器分布、ISP分布、操作系统分布、请求次数全国分布TOP5、请求次数全球分布 TOP5 今天、昨天、7天、自定义30天内 状态码分析 状态码总数、错误码总数、错误率 今天、昨天、7天、自定义30天内 热点分析 热门 URLTOP20、热门 referer TOP20 今天、昨天、7天、自定义30天内 漏洞入侵分析 攻击总次数、攻击类型总数、攻击IP总数、TOP5攻击IP、TOP10攻击类型、攻击IP地理分布、WAF攻击趋势、入侵事件、定向攻击事件、扫描事件 今天、昨天、7天、自定义30天内 CC 攻击分析 攻击总次数、攻击峰值、肉鸡总数、TOP10今日被攻击界面、TOP10今日被攻击IP、CC 攻击趋势、CC 攻击统计地图 今天、昨天、7天、自定义30天内 Bot 面板 请求次数及占比（真人、已知合法Bot、已知恶意 Bot、未知 Bot）、Bot 请求次数趋势、Bot 访问流量趋势、动静态资源请求次数趋势、已知Bot活动分析、未知 Bot 活动分析 今天、昨天、7天、自定义30天内 精准访问控制 命中策略总次数、命中观察次数、命中人机识别次数、命中阻断次数、命中封禁次数、命中放行次数、命中蜜网牵引次数、规则详情列表 今天、昨天、7天、自定义30天内 可视化推演 实时展示 WAF 攻击数据
表格1：
列包括：项目、监控指标、可选时间。
项目为流量带宽；监控指标为命中缓存流量、回源总流量、CDN流量、带宽峰值（带宽及流量趋势图支持按命中/回源、大陆/海外、节点进行查询）；可选时间为今天、昨天、7天、自定义30天内。
项目为访问分析；监控指标为总请求数、加速请求数、独立IP个数、页面浏览量；可选时间为今天、昨天、7天、自定义30天内。
项目为请求分布；监控指标为浏览器分布、ISP分布、操作系统分布、请求次数全国分布TOP5、请求次数全球分布 TOP5；可选时间为今天、昨天、7天、自定义30天内。
项目为状态码分析；监控指标为状态码总数、错误码总数、错误率；可选时间为今天、昨天、7天、自定义30天内。
项目为热点分析；监控指标为热门 URLTOP20、热门 referer TOP20；可选时间为今天、昨天、7天、自定义30天内。
项目为漏洞入侵分析；监控指标为攻击总次数、攻击类型总数、攻击IP总数、TOP5攻击IP、TOP10攻击类型、攻击IP地理分布、WAF攻击趋势、入侵事件、定向攻击事件、扫描事件；可选时间为今天、昨天、7天、自定义30天内。
项目为CC 攻击分析；监控指标为攻击总次数、攻击峰值、肉鸡总数、TOP10今日被攻击界面、TOP10今日被攻击IP、CC 攻击趋势、CC 攻击统计地图；可选时间为今天、昨天、7天、自定义30天内。
项目为Bot 面板；监控指标为请求次数及占比（真人、已知合法Bot、已知恶意 Bot、未知 Bot）、Bot 请求次数趋势、Bot 访问流量趋势、动静态资源请求次数趋势、已知Bot活动分析、未知 Bot 活动分析；可选时间为今天、昨天、7天、自定义30天内。
项目为精准访问控制；监控指标为命中策略总次数、命中观察次数、命中人机识别次数、命中阻断次数、命中封禁次数、命中放行次数、命中蜜网牵引次数、规则详情列表；可选时间为今天、昨天、7天、自定义30天内。
项目为可视化推演；监控指标为实时展示 WAF 攻击数据。
## 5.8. 操作记录
操作记录可以查看 Web 安全加速操作记录，可以通过起止日期、日志关键词查询记录，可以导出查询的记录。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
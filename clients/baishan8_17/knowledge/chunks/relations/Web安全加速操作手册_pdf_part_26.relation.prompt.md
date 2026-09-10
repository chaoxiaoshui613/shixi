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

Document: Web安全加速操作手册.pdf [part 26]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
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

---BEGIN DOCUMENT---
## 5.7. 统计报表
登录云盾控制台，选择【云安全加速—Web 安全加速—统计报表】
表格：项目 监控指标 可选时间 流量带宽 命中缓存流量、回源总流量、CDN流量、带宽峰值（带宽及流量趋势图支持按命中/回源、大陆/海外、节点进行查询） 今天、昨天、7天、自定义30天内 访问分析 总请求数、加速请求数、独立IP个数、页面浏览量 今天、昨天、7天、自定义30天内 请求分布 浏览器分布、ISP分布、操作系统分布、请求次数全国分布TOP5、请求次数全球分布 TOP5 今天、昨天、7天、自定义30天内 状态码分析 状态码总数、错误码总数、错误率 今天、昨天、7天、自定义30天内 热点分析 热门 URLTOP20、热门 referer TOP20 今天、昨天、7天、自定义30天内 漏洞入侵分析 攻击总次数、攻击类型总数、攻击IP总数、TOP5攻击IP、TOP10攻击类型、攻击IP地理分布、WAF攻击趋势、入侵事件、定向攻击事件、扫描事件 今天、昨天、7天、自定义30天内 CC 攻击分析 攻击总次数、攻击峰值、肉鸡总数、TOP10今日被攻击界面、TOP10今日被攻击IP、CC 攻击趋势、CC 攻击统计地图 今天、昨天、7天、自定义30天内 Bot 面板 请求次数及占比（真人、已知合法Bot、已知恶意 Bot、未知 Bot）、Bot 请求次数趋势、Bot 访问流量趋势、动静态资源请求次数趋势、已知Bot活动分析、未知 Bot 活动分析 今天、昨天、7天、自定义30天内 精准访问控制 命中策略总次数、命中观察次数、命中人机识别次数、命中阻断次数、命中封禁次数、命中放行次数、命中蜜网牵引次数、规则详情列表 今天、昨天、7天、自定义30天内 可视化推演 实时展示 WAF 攻击数据
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
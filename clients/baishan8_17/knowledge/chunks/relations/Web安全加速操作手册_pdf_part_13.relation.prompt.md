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

Document: Web安全加速操作手册.pdf [part 13]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 网站快照 — [concept] 分区域、分时间对外提供快照访问控制的功能。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 控制台 — [concept] 管理SDK配置的Web界面
  - .a — [concept] iOS静态库文件格式
  - 内容替换 — [concept] 一种安全功能，通过抓取源站内容进行敏感内容分析并修复，保证源站内容一致性。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - 永远在线 — [concept] 源站宕机时提供网站快照内容的功能
  - WAF拦截页面定制 — [concept] 一种配置功能，用于定制WAF拦截页面。
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 创建快照 — [concept] 创建网站快照的操作，支持备份首页或全站内容。
  - 快照操作 — [concept] 对网站快照进行立即刷新、预览、配置、删除等操作。
  - 快照使用 — [concept] 使用网站快照的相关功能或流程。
  - 默认YUNDUN错误页面 — [concept] 由YUNDUN提供的默认错误页面。
  - 自定义HTML — [concept] 用户自定义的HTML代码，用于定制错误页面或拦截页面。
  - 浏览器渲染抓取 — [concept] 一种抓取方式，开启后爬虫以JS方式抓取页面内容。
  - 黑名单URL — [concept] 在网站快照配置中，指定不抓取的URL列表。
  - 快照服务 — [concept] 提供分时、分区的数据快照功能，用于保障业务系统安全
  - YUNDUN默认词库 — [product] YUNDUN提供的默认敏感词库
  - 默认模式 — [concept] 使用YUNDUN专人定期更新的敏感词库的模式
  - 混合模式 — [concept] aliases=温合模式 敏感词取YUNDUN默认词库与用户自定义敏感词并集的模式
  - 敏感词 — [concept] 需要被过滤和替换的敏感信息词汇
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 黑名单 — [concept] 禁止访问的域名或地区列表
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 业务级Web应用防火墙 — [contact] aliases=Web应用防火墙 面向业务层面的Web应用防火墙产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## 5.1.5.4.WAF 拦截页面定制
定制专属WAF拦截页面，不开启是默认使用Web安全加速提供的拦截页面。
WAF拦截页面定制 定制专属WAF拦截页面，不开启是默认使用Web应用防火墙提供的拦截页面 默认YUNDUN错误页面 
当启用自定义HTML模式，可以通过编辑HTML代码自定义拦截页面，代码中不能包含JS 默认YUNDUN错误页面
## 5.1.6. 内容安全
【Web安全加速-业务列表】点击【控制台】按钮，进入【内容安全】；
## 5.1.6.1.网站快照
分区域、分时间对外提供快照访问控制，强烈建议在敏感时期启用网站快照访问控制，可100%保障内容安全。
## ➢ 创建快照
备份内容支持首页、全站；
支持每日定时抓取页面内容；
## ➢ 快照操作
支持立即刷新、预览、配置、删除网站快照；其中配置支持修改备份内容（首页/全站）、浏览器渲染抓取（需要网站支持浏览器渲染，开启后爬虫会以 JS方式抓取，但需明白，开启后会加大整体爬取时长）、每日定时更新（采取独家智能算法，每日定时抓取页面内容，若抓取失败，访客继续访问时，会再次抓取页面内容）、起始抓取页面、黑名单 URL；
## ➢ 快照使用
提供分时、分区的快照服务，保障业务系统的安全。网页遭受破坏和篡改后，自动调用备份内容对外提供服务，避免篡改页面流出，以免对业务系统信誉造成不良影响。当业务系统宕机或服务不可用时可以自动调用镜像内容对外提供服务，保证业务系统永远在线。
## 5.1.6.2.内容替换
一键过滤和替换整个应用系统中敏感信息、反动言论和淫秽内容，支持YUNDUN 默认词库、定制专属敏感词库，可避免因敏感信息导致的业务系统被关停的风险。
开启自名单后只允许自名单中城名访词，开启黑名单后只禁止墨名单中城名访间
过滤和替换敏感信息、反动言论和淫秽内容 
1.默认模式·使用 YUNDUN专人定期画新的教感词岸 
2. 自定义模式：用户需要设置自定义敏感词，系统仅对自定义敏感词进行检测 
3. 温合模式：敏感词座取 YUNDUN默认词座与用户自定义敏感词并集 
4. 敏感词默认替换为\* 
5.自定义敏感词的设置上限为100个，单个敏感词长度上限为25个字 
自定义敏感词 添加 
数感词替换为
## 5.1.7. 业务安全
【Web安全加速-业务列表】点击【控制台】按钮，进入【业务安全】；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: 08-云盾Web安全加速.pptx [part 5]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 进口博览会 — [concept] 中国国际进口博览会，YUNDUN参与其网络安保。
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 来路域名 — [concept] 访客通过该域名搜索或浏览目标域名，作为匹配字段
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - Referer — [concept] HTTP请求头中的来源页面地址，用于访问控制
  - UA — [acronym] aliases=User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息
  - URL请求参数 — [concept] URL中携带的请求参数，用于访问控制
  - POST请求参数 — [concept] POST请求中携带的参数，用于访问控制
  - URL查询字符串 — [concept] URL中问号后的查询部分，用于访问控制
  - 请求头 — [concept] HTTP请求的头部信息，用于访问控制
  - 请求时间 — [concept] 请求发生的时间，用于访问控制
  - 请求方法 — [concept] 访问云安全节点的请求方法，如 HEAD、GET、POST、PUT等
  - 请求协议 — [concept] 访问云安全节点的请求协议，如HTTP、HTTPS、Websocket 等
  - 设备类型 — [concept] 客户端设备类型，如手机、电脑等，用于访问控制
  - IP类型 — [concept] IP地址的类型，如IPv4或IPv6，用于访问控制
  - 后缀 — [concept] 文件后缀名，用于访问控制
  - IP请求频率 — [concept] IP地址的请求频率，用于访问控制
  - 单IP请求频率 — [concept] 单个IP地址的请求频率，用于访问控制
  - 源响应码 — [concept] 源服务器返回的HTTP状态码，用于访问控制
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 封禁 — [concept] 禁止特定请求或IP访问的处置动作
  - 放行 — [concept] 允许请求通过的处置动作
  - 人机验证 — [concept] 验证请求来自人类而非机器的处置动作
  - 蜜网牵引 — [concept] 将恶意请求引导至蜜网进行监测的处置动作
  - 重定向 — [concept] 将请求转发至其他地址的处置动作
  - 加白 — [concept] 将请求或IP加入白名单的处置动作
  - 上海申康医院发展中心 — [concept] 客户案例中的医疗机构名称
  - 中国国际进口博览会 — [concept] 客户案例中的展会活动名称
  - 福建省公安厅 — [concept] 客户案例中的政府机构名称
  - 四川省公安厅 — [concept] 客户案例中的政府机构名称
  - 国家国防科技工业局 — [concept] 客户案例中的政府机构名称
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 控制台 — [concept] 管理SDK配置的Web界面
  - .a — [concept] iOS静态库文件格式
  - 匹配条件 — [concept] 访问规则中用于匹配请求的条件部分
  - 处置方式 — [concept] 对Bots采取的处理方式，包括通用、观察、阻断、封禁、人机验证、密网牵引
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 防护策略 — [concept] 用于配置防护行为的策略
  - 互联网 — [concept] 全球性的计算机网络系统
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 业务级Web应用防火墙 — [contact] aliases=Web应用防火墙 面向业务层面的Web应用防火墙产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
### **Bot流量精细化管理**
提供蜜网、观察、阻断、封禁、人机识别等多种管控手段，结合精准访问控制，按需进行流量管理
**Web应用防火墙-精准访问控制**
## **精准访问控制**
针对七层提供精准化访问控制台，可以根据业务情况定制专有防护策略
### **匹配条件**
支持URL、IP、来路域名、区域、Referer、UA、URL请求参数、POST请求参数、URL查询字符串、请求头、请求时间、请求方法、请求协议、设备类型、IP类型、后缀、IP请求频率、单IP请求频率、源响应码等进行精准访问控制
### **处置动作**
支持阻断、封禁、放行、人机验证、蜜网牵引、重定向\、加白等处置方式
## **目录**
**YUNDUN简介**
**Web安全加速**
**资质荣誉与客户案例**
## **客户案例**
**互联网**
**金融**
**医疗**
**教育**
**企业**
**政府**
**通信**
**上海申康医院发展中心**
**中国国际进口博览会**
**福建省公安厅**
**四川省公安厅**
**国家国防科技工业局**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
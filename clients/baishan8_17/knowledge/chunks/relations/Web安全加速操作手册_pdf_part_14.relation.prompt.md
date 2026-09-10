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

Document: Web安全加速操作手册.pdf [part 14]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - 威胁情报 — [concept] 用于识别和防护恶意软件、勒索病毒等威胁的情报信息
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 封禁 — [concept] 禁止特定请求或IP访问的处置动作
  - 放行 — [concept] 允许请求通过的处置动作
  - 人机验证 — [concept] 验证请求来自人类而非机器的处置动作
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - 防盗链 — [concept] 一种安全功能，用于防止其他网站盗用资源。
  - 区域屏蔽 — [concept] 允许或禁止特定区域终端用户访问网站资源的功能
  - 源站保护 — [concept] 限制回源请求和隐藏源站地址以保护源站的功能。
  - 访客鉴权 — [concept] 支持时间戳防盗链和域名路径维度鉴权的功能。
  - Bot行为管理 — [concept] 使用ATD智能引擎及威胁情报库甄别分类友好及恶意机器人程序的功能
  - 处置方式 — [concept] 对Bots采取的处理方式，包括通用、观察、阻断、封禁、人机验证、密网牵引
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 普通 — [concept] 漏洞攻击防护的等级之一，较为宽松，基本无误防。
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - 白名单 — [concept] 允许访问的域名或地区列表
  - 黑名单 — [concept] 禁止访问的域名或地区列表
  - 回源请求 — [concept] 从CDN节点向源站发起的请求
  - 防CC — [concept] 一种安全功能，用于防护CC攻击。
  - 防护等级 — [concept] 防CC功能中的防护严格程度等级，分为默认、普通、严格和验证码四种
  - 算法签名 — [concept] 用于请求校验的算法签名机制
  - ATD智能引擎 — [product] 用于甄别分类机器人程序的智能引擎
  - 威胁情报库 — [concept] 用于甄别分类机器人程序的威胁情报数据库
  - Bots类型 — [concept] 系统预设的12种机器人程序类型
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 访问控制引擎 — [concept] 控制访问的引擎
  - 文档 — [concept] 文档文件，作为暴露面检测对象

---BEGIN DOCUMENT---
## 5.1.7.1.防盗链
保护网站资源不被外部盗用；
## 5.1.7.2.区域屏蔽
可根据业务需求，允许或禁止特定区域的终端用户对网站资源的访问；
区域屏蔽 可根据业务需求，允许或禁止特定区域的终端用户对网站资源的访问 
可根据业务需求，允许或禁止特定区域的终端用户对网站资源的访问 
开启白名单后只允许白名单中地区访间，开启黑名单后只禁止黑名单中地区访问城名 
支持按国家、省市维度进行配置 
电踏准访问控制引整驱动，开启防御后具体防御策略配置请至随准访问控制引警处查看
## 5.1.7.3.源站保护
根据源站处理性能，设置一定时间内回源请求次数限制，配置后超出的请求将被丢弃，可有效防止回源请求过大导致服务器过载
根据源站处理性能，设置一定时间内回源请求次数限制，配置后超出的清求格被丢弃，可有效防止回源清求讨大导致服务器过载 
2. 设置前请确认正常业务回源请求大小，否则可能影响业务使用体验 
回源请求数
## 5.1.7.4.防 CC
有效防止 CC 攻击。YUNDUN 全局默认对搜索引擎放行，防护等级分为默认、普通、严格和验证码四种，防护的严格程度层层递进，适合对服务体验和安全性侧重不同的用户。
置 
默认：系统只对灾难性攻击行为为用户进行安全拦截 
普通：系统会智能识别出可疑请求，并且自动选择合适的验证方式（建议正在遗受到CC攻击时开启） 
严格：建议仅在正在受到CC攻击且防御不佳时开启
## 5.1.7.5.访客鉴权
通过算法签名对请求进行校验，可 100%识别针对应用的各种 CC攻击，无漏报误报，适用于 APP和API 场景；
注：访客鉴权一旦开启，该域名下的所有请求必须鉴权通过才能正常访问，斗则请求将被拒绝，务必对接测试通过后再切业务。
访客鉴权 
开启访问鉴权功能前，请将生成的密钥部署到请求中，并按援入文档步逐完成清求签名。 
开启此功能后，安全节点将开启访问校验，校验通过的予以放行，未通过校验的请求将被拦截。接入幕助
## 5.1.7.6.Bot 行为管理
使用 ATD 智能引擎及威胁情报库，甄别分类友好及恶意机器人程序，可按需使用 精准访问控制引擎 采取针对性的流量管理策略；
系统预设 12 种 Bots 类型，用户可以选择相应的 Bots 进行处置方式的选择，处置方式有：通用、观察、阻断、封禁、人机验证、密网牵引；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 17]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 公安部 — [concept] 中国的公安部门，负责网络安全等事务。
  - UA — [acronym] aliases=User-Agent 发起访问请求的客户端的浏览器标识、渲染引擎标识和版本信息等浏览器相关信息
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - SaaS — [acronym] aliases=软件即服务 软件即服务模式
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 云盾安全 — [product] 白山云全资收购的安全产品线名称。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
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
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 可信云 — [concept] 信通院推出的云服务评估认证体系
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 游戏 — [concept] 电子游戏或网络游戏
  - 云端WebSec — [contact] 云端Web安全产品
  - Web安全防护系统 — [contact] Web安全防护系统产品
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## **六、发展历程**
上文：SASE国际版、海外云主机等。 来源：云盾信息.xlsx 2024 Web安全防护系统获得公安部销售许可证。 来源：云盾信息.xlsx；许可证编号、有效期待填写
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
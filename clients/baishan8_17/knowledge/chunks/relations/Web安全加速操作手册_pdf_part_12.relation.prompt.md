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

Document: Web安全加速操作手册.pdf [part 12]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - 漏洞攻击防护 — [concept] 基于大数据人工智能攻击识别引擎，防御SQL注入、XSS攻击等漏洞攻击的功能。
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - XSS攻击 — [concept] 跨站脚本攻击，一种常见的Web攻击类型。
  - 恶意扫描 — [concept] 一种漏洞攻击类型，通过扫描系统寻找漏洞。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 封禁 — [concept] 禁止特定请求或IP访问的处置动作
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 大数据 — [concept] 用于安全分析的技术
  - 观察模式 — [concept] 漏洞攻击防护的一种模式，实时检测分析攻击但不进行拦截。
  - 拦截模式 — [concept] 漏洞攻击防护的一种模式，发现攻击时进行实时拦截。
  - 封禁模式 — [concept] 漏洞攻击防护的一种模式，实时拦截攻击并将攻击IP加入黑名单。
  - 普通 — [concept] 漏洞攻击防护的等级之一，较为宽松，基本无误防。
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - AI引擎 — [concept] 用于漏洞攻击防护的智能算法模型，深度检测网站后门。
  - 黑名单 — [concept] 禁止访问的域名或地区列表
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 大数据分析 — [concept] 对访问及防护日志进行的大规模数据分析
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - Shell — [concept] 操作系统的命令行解释器
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - Web蜜网 — [contact] 针对高风险攻击者使用的工具及攻击手法的诱捕技术。
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## ➢ 模式分为观察模式、拦截模式和封禁模式
观察模式：实时检测分析攻击，但不对攻击进行拦截
拦截模式：发现有攻击时，YUNDUN 进行实时拦截
封禁模式：发现有攻击时，YUNDUN 进行实时拦截，同时会将触发一定规则的攻击IP加入黑名单中
➢ 等级分为普通和严格
普通：较为宽松，基本无误防
严格：严格检查，综合多方面因子，可能导致误防
当您发现在严格模式下存在较多误拦截，或者业务存在较多不可控的用户输
智能算法模型，深度检测系统中存在的网站后门
入（例如富文本编辑器、技术论坛等），建议您选择普通模式
当您需要更严格地防护 SQL注入、命令执行、路径穿越时，建议您选择严格模式。
注：Web安全加速-体验版仅支持观察模式，且不支持开启 AI 引擎；
漏洞攻击防护 基于大数据人工智能攻击识别引警，可防御SOI注入 XSS攻击，恶意扫描等各种漏洞攻击，同时通过访客行为和安全大数据分 
析，深层次拦截WebShel 
如需具体配置，请跳转至精准访问控制 
1. 模式分为观察模式、拦截模式和封禁模式 观察模式 
观察模式：实时检测分析攻击，但不对攻击进行拦截 拦截模式 
拦截模式：发现有攻击时，YUNDUN进行实时拦截 
封禁模式：发现有攻击时，YUNDUN进行实时拦截，同时会将触发一定规则的攻击IP加入黑名单中 
2. 等级分为普通和严格 
普通：较为宽松，基本无误防 
严格：严格检查，综合多方面因子，可能导致误防 
当您发现在严格模式下存在较多误拦载，或省业备存在较多不可控的用户输入（例如富文本编报器，技术论坛等），建议您选择普通模式 
等级选择 普通 9 严格 
AI引擎
## 5.1.5.2.WebShell
智能算法模型，深度检测系统中存在的网站后门。
## 5.1.5.3.Web 蜜网
依多年攻防实战经验，推出了针对高风险攻击者使用的工具及其攻击手法的诱捕技术，同时支持多种实施部署方案。
开启 Web密网，选择开启模式，根据提示填写内容。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: Web安全加速操作手册.pdf [part 11]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 漏洞攻击防护 — [concept] 基于大数据人工智能攻击识别引擎，防御SQL注入、XSS攻击等漏洞攻击的功能。
  - 大数据人工智能攻击识别引擎 — [concept] 基于大数据和人工智能的攻击识别引擎
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - XSS攻击 — [concept] 跨站脚本攻击，一种常见的Web攻击类型。
  - 恶意扫描 — [concept] 一种漏洞攻击类型，通过扫描系统寻找漏洞。
  - 控制台 — [concept] 管理SDK配置的Web界面
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 大数据 — [concept] 用于安全分析的技术
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - 默认YUNDUN错误页面 — [concept] 由YUNDUN提供的默认错误页面。
  - 默认源站错误页面 — [concept] 由源站提供的默认错误页面。
  - 自定义HTML — [concept] 用户自定义的HTML代码，用于定制错误页面或拦截页面。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 大数据分析 — [concept] 对访问及防护日志进行的大规模数据分析
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 5.1.4.7.502/504 页面定制
定制专属 502 / 504 页面，当前支持默认 YUNDUN 错误页面、默认源站错误页面、自定义 HTML；
502 /504 页面定制
## 5.1.4.8.公益 404
定制专属 404 页面，当前支持默认源站错误页面、自定义 HTML、公益404；
## 5.1.5. 应用安全
【Web安全加速-业务列表】点击【控制台】按钮，进入【应用安全】；
## 5.1.5.1.漏洞攻击防护
基于大数据人工智能攻击识别引擎，可防御 SQL 注入、XSS 攻击、恶意扫描等各种漏洞攻击。同时通过访客行为和安全大数据分析，深层次拦截 WebShel。可以在左上角下拉菜单栏里选择更换防护模式。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
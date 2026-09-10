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

Document: Web安全加速操作手册.pdf [part 22]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 网站快照 — [concept] 分区域、分时间对外提供快照访问控制的功能。
  - 漏洞攻击防护 — [concept] 基于大数据人工智能攻击识别引擎，防御SQL注入、XSS攻击等漏洞攻击的功能。
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - AI引擎 — [concept] 用于漏洞攻击防护的智能算法模型，深度检测网站后门。
  - WAF拦截页面定制 — [concept] 一种配置功能，用于定制WAF拦截页面。
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 自定义HTML — [concept] 用户自定义的HTML代码，用于定制错误页面或拦截页面。
  - 浏览器渲染抓取 — [concept] 一种抓取方式，开启后爬虫以JS方式抓取页面内容。
  - 批量配置 — [concept] 对多个网站进行批量配置的功能
  - 保留原配置 — [concept] 一种配置选项，表示保留原有配置不变。
  - 红网通用后台诱导 — [concept] 一种Web蜜网配置模式，用于诱导攻击者。
  - YUNDUN页面 — [product] 一种默认的WAF拦截页面，由YUNDUN提供。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - Web蜜网 — [contact] 针对高风险攻击者使用的工具及攻击手法的诱捕技术。
  - 自有定制Web蜜网 — [contact] 一种Web蜜网配置模式，允许用户自定义蜜网。
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## 5.1.10.2..11. 高级配置-502/504 页面定制
502/504 页面定制批量操作时仅新增保留原配置项；选择保留原配置时不做 调整；
公益 404 批量操作时仅新增保留原配置项；选择保留原配置时不做调整；
## 5.1.10.2..13. 应用安全-漏洞攻击防护
漏洞攻击防护批量操作支持保留原配置、ON、OFF；
保留原配置：针对所选域名的漏洞攻击防护配置，不做任何修改；
OFF：关闭所选域名的漏洞攻击防护配置；
ON：对域名的漏洞攻击防护模式保留原配置或选择新的模式，且支持对等级选择、AI 引擎进行配置；
## 5.1.10.2..14. 应用安全-Web 蜜网
Web蜜网批量配置支持保留原配置、OFF、红网通用后台诱导、自有定制 Web蜜网；
保留原配置：即针对所选域名的 Web蜜网配置不做任何修改；
OFF：针对所选域名的Web蜜网，统一 OFF；
红网通用后台诱导、自有定制 Web蜜网可参考 Web蜜网配置；
## 5.1.10.2..15. 应用安全-WAF 拦截页面定制.
WAF 拦截页面定制批量配置支持保留原配置、默认 YUNDUN 页面、自定义HTML；
## 5.1.10.2..16. 内容安全-网站快照
网站快照批量配置支持保留原配置、ON、OFF 三项配置；
其中保留原配置为所选域名的网站快照配置不做任何修改；
OFF 为所选域名的网站快照配置全部 OFF；
ON 支持为所选域名修改备份内容、浏览器渲染抓取、每日定时更新、快照时间时间、区域模式进行修改；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
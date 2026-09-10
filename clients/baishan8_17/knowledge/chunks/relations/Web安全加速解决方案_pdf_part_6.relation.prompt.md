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

Document: Web安全加速解决方案.pdf [part 6]

Known glossary terms (extract relations ONLY between these):
  - 公安部 — [concept] 中国的公安部门，负责网络安全等事务。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - .a — [concept] iOS静态库文件格式
  - 0day漏洞 — [concept] aliases=零日漏洞 0Day漏洞，指尚未公开的软件漏洞。
  - 纵深防御 — [concept] 一种安全防护机制，在请求检测和响应检测阶段都有检测模块介入。
  - 云WAF — [product] 基于云的Web应用防火墙，用于检测和防御网络攻击
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - 网页快照 — [concept] 对网页内容进行快照保存的功能
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - IPv4 — [acronym] 互联网协议第四版
  - IPv6 — [acronym] 互联网协议第六版
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 可视化推演 — [concept] 实时展示WAF攻击数据的功能
  - 回源策略 — [concept] 回源策略，指决定如何从源站获取内容的策略。
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - Bot管理 — [concept] 对自动化机器人流量进行识别和管理的安全功能。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 重保 — [concept] 重大活动安全保障服务
  - H5 — [acronym] HTML5的简称，指移动端网页应用
  - 驻场服务 — [product] 派驻人员现场提供安全服务
  - 智能备源 — [concept] 智能备用源服务
  - 防篡改 — [concept] 防止交易数据被篡改的安全机制
  - 网络空间主权 — [concept] 国家在网络空间的主权概念
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## 场景1：保护并加速网站/Web应用程序
表格：场景 在线电商 门户网站 小程序 H5
《国民经济和社会发展第十三个五年规划纲要》(2016-2020年)《推进互联网协议第六版(IPv6)规模部署行动计划》
表格1：
列包括：场景、在线电商、门户网站、小程序、H5。
## 场景2：顺应政策及市场趋势，零改动升级IPv6
• IPv4/IPv6双栈
实现同应用同时服务IPv4和IPv6用户，平稳过渡IPv4和IPv6共存的时期
• 落实政策指标
集安全、加速、高可用于一体，满足各项政策验证指标
• “天窗”深度改造 全面改造“天窗”问题，根据网页灵活定制改造方案，实现源站零改动
## “没有网络安全就没有国家安全”
由于日趋复杂的国家安全形势和网络空间主权斗争，各政府、企事业单位的网站及核心业务信息系统在一些重要活动期间往往面临更严峻的网络安全挑战。
解决方案：
## 纵深防御
DDoS不计量兜底防护
云WAF+0Day漏洞应急响应解决漏洞攻击
Bot管理、网页快照实现防爬防篡改
## 可用性监控
业务可用性监控+可视化推演大屏
## 立体灾备
全方位监控实现故障快速切换
智能回源策略保障源站可用性
智能备源功能实现源站永久在线
## 专家服务
专业安全专家和服务团队在线值守+驻场服务+应急响应
实践场景：
护网行动
重保（两会/阅兵/建党“100周年”）
最佳实践：
中华人民共和国中央人民政府www.gov.cn
中华人民共和国公安部
Web安全加速案例篇
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
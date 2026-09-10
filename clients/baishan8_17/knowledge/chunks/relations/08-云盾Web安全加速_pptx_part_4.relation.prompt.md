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

Document: 08-云盾Web安全加速.pptx [part 4]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 网站快照 — [concept] 分区域、分时间对外提供快照访问控制的功能。
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - 威胁情报 — [concept] 用于识别和防护恶意软件、勒索病毒等威胁的情报信息
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 控制台 — [concept] 管理SDK配置的Web界面
  - .a — [concept] iOS静态库文件格式
  - Bot行为管理 — [concept] 使用ATD智能引擎及威胁情报库甄别分类友好及恶意机器人程序的功能
  - IP信誉库 — [concept] 记录IP信誉等级的数据库
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 大数据 — [concept] 用于安全分析的技术
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 敏感词 — [concept] 需要被过滤和替换的敏感信息词汇
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 算法签名 — [concept] 用于请求校验的算法签名机制
  - ATD智能引擎 — [product] 用于甄别分类机器人程序的智能引擎
  - 威胁情报库 — [concept] 用于甄别分类机器人程序的威胁情报数据库
  - CC攻击防护 — [concept] aliases=CC防护 针对CC攻击的防护功能，支持人机验证和防护力度级别。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 设备指纹 — [concept] 用于识别设备的唯一标识信息。
  - 大数据分析 — [concept] 对访问及防护日志进行的大规模数据分析
  - 防护策略 — [concept] 用于配置防护行为的策略
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - Shell — [concept] 操作系统的命令行解释器
  - 访问控制引擎 — [concept] 控制访问的引擎
  - 业务级Web应用防火墙 — [contact] aliases=Web应用防火墙 面向业务层面的Web应用防火墙产品
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - Web蜜网 — [contact] 针对高风险攻击者使用的工具及攻击手法的诱捕技术。
  - Web应用 — [contact] 通过浏览器访问的应用程序类型
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## **Webshell防护/Web蜜网**
通过访客行为和安全大数据分析，深层次发现拦截WebShell、诱捕黑客攻击手法
### **Webshell防御**
独有的双向流量和私有的WebShell特征库，高效精准的发现系统中存在的WebShell
### **Web蜜网**
针对高风险攻击者使用的工具及其攻击手法的诱捕技术，可以将攻击者引导至YUNDUN蜜罐网络中或者客户自定义的蜜罐网络中，在不影响业务的情况下，挖掘记录攻击者攻击方式。支持多种实施部署方案
**Web应用防火墙-内容安全**
## **内容安全**
支持分区域、分时间对外提供快照访问控制及敏感信息过滤服务
### **网站快照**
支持分时分区域网站快照功能。支持一键预览、更新、推送备份内容。当源服务器出现异常时可保障服务永久在线。
### **敏感信息替换**
一键过滤和替换整个应用系统中敏感信息、反动言论和淫秽内容，支持定制专属敏感词库
**Web应用防火墙-业务安全**
## **CC攻击防护**
应用层CC攻击识别算法防御引擎、结合内核防火墙、IP信誉库、设备指纹库、行为式验证码等快速识别拦截CC攻击，针对APP和API场景提供算法签名防御
### **精准访问控制**
针对七层提供精准化访问控制台，可以根据业务情况定制专有防护策略
### **挑战机制**
客户端植入特定数据，并验证。植入频率一次一变
支持多种HTTP字段组合匹配自身业务需求的定制规则，支持多种字段和逻辑组合
1
6
CC攻击
防护
5
2
### **多级防护**
限速、行为式验证码、js等处理方案
通过算法签名对请求进行校验，适用于APP和API场景
4
3
### **全网联动**
智能行为分析，联动防御策略
对于所有Cc攻击会话特征全网同步实时生效
**Web应用防火墙-业务安全**
## **BOT行为管理**
使用ATD智能引擎及威胁情报库，甄别分类友好及恶意机器人程序，可按需使用 精准访问控制引擎 采取针对性的流量管理策略
### **专用策略**
定制化专用策略，增强反爬对抗难度，真人无感透明
### **Bot流量精准识别**
12大类，数百种已知Bot情报库，结合ATD智能引擎识别真人与Bot行为
### **Bot流量全景展示**
全景式Bot流量分析，随时掌握Bot与真人流量现状
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
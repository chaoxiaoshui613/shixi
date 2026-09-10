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

Document: Web安全加速技术白皮书 v2.0 20200423.docx [part 8]

Known glossary terms (extract relations ONLY between these):
  - CNNVD — [acronym] aliases=中国国家信息安全漏洞库 中国国家信息安全漏洞库，权威漏洞信息源
  - 恶意扫描 — [concept] 一种漏洞攻击类型，通过扫描系统寻找漏洞。
  - CVE — [acronym] 公共漏洞和暴露的缩写，漏洞编号体系。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 阻断 — [concept] 阻止请求通过的处置动作
  - .a — [concept] iOS静态库文件格式
  - 云WAF — [product] 基于云的Web应用防火墙，用于检测和防御网络攻击
  - 云WAF检测防御模块 — [concept] 云WAF中负责检测攻击行为并进行防御的模块
  - 诱导模块 — [concept] 负责将攻击者引导至蜜罐系统的模块
  - 指定目录诱导 — [concept] 一种诱导模式，通过预设目录识别黑客扫描行为并引导至蜜罐
  - 威胁设备诱导 — [concept] 一种诱导模式，将发起恶意攻击的终端设备引导至蜜罐系统
  - 大数据分析模块 — [concept] 对攻击数据进行统计分析并生成防御规则的模块
  - AI模型 — [concept] 用于检测恶意扫描或攻击的人工智能模型
  - 规则双引擎 — [concept] 结合规则和AI模型的检测引擎
  - OWASP — [acronym] 开放Web应用安全项目的缩写，Web安全标准组织。
  - 检测防御模块 — [concept] ADS中负责攻击检测与防御的模块
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 大数据 — [concept] 用于安全分析的技术
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 终端设备 — [concept] 用户使用的设备，如手机、电脑等。
  - 大数据分析 — [concept] 对访问及防护日志进行的大规模数据分析
  - 检测防御 — [concept] 对安全威胁进行检测和防御的过程
  - ASP — [acronym] 微软公司开发的动态网页技术
  - Shell — [concept] 操作系统的命令行解释器
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - Web蜜罐 — [contact] 一种诱捕攻击者的安全系统，用于发现新型攻击手法
  - WEB蜜罐系统 — [contact] 用于捕获攻击者攻击手法的蜜罐系统
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
### **2.2.2 原理和技术实现**
WEB蜜罐系统包括云WAF检测防御模块、诱导模块、WEB蜜罐系统和大数据分析模块。
• 1. **云WAF检测防御模块**
主要用来检测访客访问是否有攻击行为，需要进行阻断等。与WEB蜜罐紧密相关的是，检测是否需要进行诱导，以及采用何种方式诱导。
• 2. **诱导模块**
诱导方案主要分为两种模式，一种是“指定目录诱导”，如当一个站点没有”／admin”目录，但是黑客扫描带”/admin”目录时，基本可以判断黑客在尝试猜解系统后台地址，如有此种方式出现将会将诱导至WEB蜜罐中；第二种诱捕方式为“威胁设备诱导”，此种方式会将识别出来的发起了恶意攻击的终端设备（如浏览器、APP等）诱导至蜜罐系统；
指定目录诱导过程：
正常访客在访问业务系统时有一定的顺序性，比如先访问首页，然后点登录或注册等页面，并且访问页面一般均为存在的页面；而黑客在攻击业务系统前一般会对业务系统后台进行猜解，如/admin、/login等。
步骤一：设置需要进行诱导的目录，如：“／admin”
步骤二：访客发起请求，访问云WAF防御集群下的某站点；
步骤三：云WAF检测是否开启了WEB蜜罐并且为目录诱导模式
如果开启了WEB蜜罐，检测其模式是否为“指定目录诱导”，如果是，检测访客访问目录是否为预设的目录，如果访客访问的目录为预设的目录，则请求将直接被引导至蜜罐；
威胁设备诱导过程：
步骤一：
云WAF检测模块判断某IP请求中是否有攻击风险；
对访客发起的请求body体及响应数据通过AI模型+规则双引擎进行检测，检测其是否进行了恶意扫描或恶意攻击，模型及规则来源于多年的经验积累、国内外权威系统如CNNVD、CVE、OWASP等。常规攻击分析一般采用规则方式或者按照漏洞风险级别作为威胁程度的纬度。该系统中的云WAF在定义威胁程度时是按照攻击将会对系统产生的影响为纬度，如在整个云WAF系统中，某黑客仅针对某一个系统进行了攻击，则此攻击针对性明显，将会被系统识别为高危攻击；当攻击者触发了云WAF的拦截并且拦截页面在浏览器中成功显示、进行了低频探测、有对Webshell进行访问等类型的高危动作均会被识别为高风险攻击。此步骤主要为了判断需要将哪些用户诱导至蜜罐系统中。
步骤二：检查是否开启了WEB蜜罐，并且模式是否为“威胁设备诱导”；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: Web安全加速技术白皮书 v2.0 20200423.docx [part 9]

Known glossary terms (extract relations ONLY between these):
  - 恶意扫描 — [concept] 一种漏洞攻击类型，通过扫描系统寻找漏洞。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - .a — [concept] iOS静态库文件格式
  - 云WAF — [product] 基于云的Web应用防火墙，用于检测和防御网络攻击
  - 诱导模块 — [concept] 负责将攻击者引导至蜜罐系统的模块
  - 威胁设备诱导 — [concept] 一种诱导模式，将发起恶意攻击的终端设备引导至蜜罐系统
  - 大数据分析模块 — [concept] 对攻击数据进行统计分析并生成防御规则的模块
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - IP画像 — [concept] 基于多维信息形成的IP特征描述
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 大数据 — [concept] 用于安全分析的技术
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 暴力破解 — [concept] 通过尝试大量口令组合来破解用户凭证的攻击方式
  - 大数据分析 — [concept] 对访问及防护日志进行的大规模数据分析
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - Web蜜罐 — [contact] 一种诱捕攻击者的安全系统，用于发现新型攻击手法
  - WEB蜜罐系统 — [contact] 用于捕获攻击者攻击手法的蜜罐系统
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
### **2.2.2 原理和技术实现**
上文：问等类型的高危动作均会被识别为高风险攻击。此步骤主要为了判断需要将哪些用户诱导至蜜罐系统中。
步骤二：检查是否开启了WEB蜜罐，并且模式是否为“威胁设备诱导”；
步骤三：如果攻击无威胁或威胁程度低则云WAF节点直接至真实Server去取数据；如果有恶意扫描或者高危攻击将通过将黑客诱导至WEB蜜罐；
如果没有攻击的话走正常的云WAF访问路径，云WAF节点代理访客去真正的源服务器取数据，然后返回给访客。如果有攻击的话会将其通过诱导模块诱导至蜜网系统。
• 3. **WEB蜜罐系统**
通过诱导模块诱导后黑客将访问到带非强口令账号的“企业核心系统”的蜜罐系统，黑客进行相关破解后将可获得登录蜜罐系统权限；
将黑客诱导至WEB蜜罐系统后，开始记录其各种攻击，如暴力破解、木马上传等。如果黑客入侵成功了WEB蜜罐系统，可以确定此黑客威胁程度高，针对企业系统威胁程度高。
对黑客攻击样本手法进行统计分析；通过统计黑客采用的各种攻击方式，发现云WAF还未知的攻击方式方法。
• 4. **大数据分析模块**
将统计结果作为该攻击IP画像的一个纬度，可视化展示此黑客的威胁程度。
在将黑客引导至WEB蜜罐时，“威胁设备诱导”方式采用的的是云WAF已知的攻击方式，及防御模型分析结果。攻击者被引导至蜜罐后采用的攻击手法中如果有当前云WAF未知的攻击手法、样本信息的话，如0day。结合人工分析、实时分析、离线分析等方式，可以生成云WAF新的防御规则，比如针对获取的0day，云WAF生成相关防御规则及模型，并将其使用与云WAF的防护中，由此来提升云WAF防御未知威胁的能力。
大数据分析模块将黑客攻击手法模型化，直接下发至云WAF检测模块。主动提升云WAF的防御能力。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: Web安全加速技术白皮书 v2.0 20200423.docx [part 5]

Known glossary terms (extract relations ONLY between these):
  - 智能解码引擎 — [concept] 一种基于自动机算法核心驱动引擎的解码机制，用于发现感兴趣项并驱动解码器工作，解决嵌套编码问题。
  - 阻断 — [concept] 阻止请求通过的处置动作
  - .a — [concept] iOS静态库文件格式
  - 自动机算法 — [concept] 一种算法，作为智能解码引擎的核心驱动，用于发现感兴趣项。
  - 自动机算法核心驱动引擎 — [concept] 基于有限状态机实现的高效规则驱动引擎，类似epoll机制
  - 风险处理模块 — [concept] 根据业务配置执行处置动作的模块
  - 嵌套编码 — [concept] 指攻击payload中多层编码的情况，智能解码引擎通过递进式解码处理。
  - 机器学习模型 — [concept] 用于Webshell识别的预测模型，基于训练数据生成。
  - 漏洞防护 — [concept] 安全防护功能，用于检测和阻断携带攻击payload的请求。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 观察模式 — [concept] 漏洞攻击防护的一种模式，实时检测分析攻击但不进行拦截。
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - Shell — [concept] 操作系统的命令行解释器
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - 智能Webshell识别 — [contact] 基于机器学习模型对响应流量进行Webshell识别的功能，精确度可达99%以上。

---BEGIN DOCUMENT---
### **2.1.2 原理和技术实现**
上文：作。
**风险处理模块**，主要是根据业务系统配置的处置动作做相应的处理，如阻断请求并返回阻断响应页面或者观察模式下的日志采集等。
• - **智能解码引擎**
智能解码引擎，亦是一个重要的组件。主要负责将请求报文内容中存在编码的内容还原为最原始最真实的内容，化繁为简，统一化，大大降低了检测的复杂度、极大减轻了检测的负担。试想，一段原始内容的字符串，可以通过编码方式的不同、或者编码不同部分的内容，进而演变出多种变体，如果在制定相关安全策略时还需要尽可能多的考虑每一种变体，那将是灾难性的。另外，对于想利用编码方式尝试绕过检测的攻击来说，通过解码引擎，它就像是一个照妖镜，可以还原出最真实的样子给到检测引擎，让编码绕过无处藏身。
智能解码引擎的驱动仍然是依靠自动机算法核心驱动引擎，发现感兴趣的项，进而驱动相应的解码器工作。该触发过程基本和上述的攻击检测过程原理一致，只不过兴趣点的不同，最终触发的执行动作也不同。另外，一个不同点，就是每次解码后的内容输出，将作为下次解码扫描的输入，这样的实现主要是为了解决嵌套编码的问题。
该机制另外一大优点为无需强制依赖于用户指定解码顺序和解码类型，完全依据请求内容，做感兴趣的解码，而且解码过程是递进式，即便攻击者在攻击payload中使用多种编码手段、层层编码，也是可以正确还原。
• - **智能Webshell 识别， 让Webshell无所遁形**
除了在漏洞防护的请求流程检测中，我们对Webshell的请求通信数据做识别外，我们还在响应的流量中加入了Webshell识别能力。
该能力，是智能防护的一大特色功能。因为该Webshell识别功能，完全基于机器学习模型进行预测检测，在识别真正的Webshell上精确度可到达99%以上。
智能Webshell识别，基于响应流量，通过引入机器学习模型做识别，一大优势就是，无需考虑Webshell源文件进行如何的变形及加密，因为攻击者通常为了逃避服务器上对文件内容的检测，无需考虑请求通信中是否含有特征，只要黑客攻击者尝试访问Webshell时，都可以被识别出来。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: Web安全加速技术白皮书 v2.0 20200423.docx [part 6]

Known glossary terms (extract relations ONLY between these):
  - 阻断 — [concept] 阻止请求通过的处置动作
  - .a — [concept] iOS静态库文件格式
  - 漏洞防护 — [concept] 安全防护功能，用于检测和阻断携带攻击payload的请求。
  - WAF攻击检测 — [concept] Web应用防火墙的攻击检测模块，用于识别请求中的攻击payload。
  - 纵深防御 — [concept] 一种安全防护机制，在请求检测和响应检测阶段都有检测模块介入。
  - 响应处理引擎 — [concept] 处理响应流量的引擎，根据Webshell检测标识决定是否进行检测。
  - 向量化模块 — [concept] 将文本数据转换为数字数据的模块，基于词袋文件进行向量化矩阵转换。
  - 词袋文件 — [concept] Webshell训练时生成的词汇表文件，用于向量化转换。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - ASP — [acronym] 微软公司开发的动态网页技术
  - PHP — [acronym] 一种开源的服务器端脚本语言
  - JSP — [acronym] Java服务器页面技术
  - Shell — [concept] 操作系统的命令行解释器
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - Webshell检测标识模块 — [contact] 用于标记可疑请求的模块，排除静态资源请求，关注动态脚本访问。
  - WebshellLightGBM模块 — [contact] 使用LightGBM模型对向量化矩阵数据进行计算，输出0-1之间的概率值。
  - WebShell检测 — [contact] 基于双向流量检测引擎识别WebShell的功能。
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
### **2.1.2 原理和技术实现**
上文：行如何的变形及加密，因为攻击者通常为了逃避服务器上对文件内容的检测，无需考虑请求通信中是否含有特征，只要黑客攻击者尝试访问Webshell时，都可以被识别出来。
• 1. 当请求过来时，当开启了漏洞防护功能，此时是先经过漏洞防护检测模块【即图中WAF攻击检测】，未发现携带攻击的payload，此时会向后进行；
• 2. Webshell的访问，特别是首次访问，通常只是一个简单的GET访问，不会携带任何的Webshell特征语句。在这种情况下，如上诉经过WAF攻击检测时，由于未携带Webshell通信特征的payload，此时WAF是不会做出阻断操作的；当在进行Webshell通信时，比如已经连接并登录成功Webshell后，此时通信请求中通常会携带有较为明显的Webshell通信特征，此时WAF攻击检测模块识别出，可及时做出阻断处理，禁止Webshell请求回源。总而言之，该段表述主要是说明，Webshell的防护是一个纵深防御的机制，在请求检测阶段和响应检测阶段都有检测模块介入，WAF攻击检测具备检测Webshell请求流量的能力；同时，对于可疑、疑似，但却不携带恶意payload的请求，我们依旧会在后继的检测关注中进行进一步的识别，如下所诉；
• 3. 在进入Webshell检测标识模块时，此模块的作用主要是标记有嫌疑的请求，将诸如静态文件资源【图片、js文件、css文件】等无嫌疑的资源请求排除，因为Webshell自身就是一种具备执行属性的脚本文件，所以我们会特别关注对于动态脚本文件的访问【诸如php、jsp(x)、asp(x)等】。该模块会关注这几个维度：访问动态脚本、属于孤立页面、具备一定的Webshell通信特征等，结合打分机制标识后继是否需要进行响应流量检测；
• 4. 在从源上接受到响应后进入响应处理引擎中，会根据之前的Webshell检测标识来决定是否需要进行处理。如果需要进行Webshell检测，则会进行相应的处理逻辑，诸如响应头的处理检测、响应体的接受等；
• 5. 之后针对响应体，在向量化模块中，将会依据Webshell的训练时生成的词袋文件，进行向量化矩阵转换，即将文本数据转为数字数据；
• 6. 转换好的向量化矩阵数据，会输入到Webshell LightGBM模块中，根据已经提前训练好的模型文件，进行相应的计算，最终会计算出一个0-1之间的值，类似于概率值，值约接近于1则说明判定为Webshell的可能性越大；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
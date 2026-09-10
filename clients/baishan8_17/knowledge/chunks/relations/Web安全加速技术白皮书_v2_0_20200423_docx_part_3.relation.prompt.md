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

Document: Web安全加速技术白皮书 v2.0 20200423.docx [part 3]

Known glossary terms (extract relations ONLY between these):
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 自动机算法 — [concept] 一种算法，作为智能解码引擎的核心驱动，用于发现感兴趣项。
  - 语义分析引擎 — [concept] 用于语义分析的检测引擎，是三大核心检测引擎之一。
  - 规则引擎 — [concept] 用于规则检测的引擎，是三大核心检测引擎之一。
  - 机器学习模型检测引擎 — [concept] aliases=AI模型检测引擎 基于机器学习模型进行攻击检测的引擎，是实时漏洞防护体系中的最后一道防线
  - XSS注入 — [concept] 一种常见的Web攻击方式，通过注入恶意脚本进行攻击。
  - SQL注入防护 — [concept] 针对SQL注入攻击的防护检测类型
  - XSS注入防护 — [concept] 针对XSS注入攻击的防护检测类型
  - 命令执行防护 — [concept] 针对命令执行攻击的防护检测类型
  - 自动机算法核心驱动引擎 — [concept] 基于有限状态机实现的高效规则驱动引擎，类似epoll机制
  - IO多路复用 — [concept] 一种IO处理机制，可同时监听多个描述符的读写事件
  - SELECT — [concept] IO多路复用机制之一，需要遍历所有感兴趣项
  - POLL — [concept] IO多路复用机制之一
  - EPOLL — [concept] IO多路复用机制之一，可高效触发感兴趣事件
  - 机器学习模型 — [concept] 用于Webshell识别的预测模型，基于训练数据生成。
  - 漏洞防护 — [concept] 安全防护功能，用于检测和阻断携带攻击payload的请求。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 多路复用 — [concept] HTTP2的特性，允许多个请求共享一个连接
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型

---BEGIN DOCUMENT---
### **2.1.2 原理和技术实现**
上文：注入语句中掺杂一些干扰因素、特殊字符符号或构建、拼接成较为独特的语句，这对于漏洞防护体系来说，特别是仅依靠正则表达式规则的防护来说，对抗成本和要求是较为严格的。
语义检测，是不同于规则检测SQL注入防护、XSS注入防护的另外一种检测方法，在对抗SQL注入、XSS注入的各类奇葩绕过上具有天然的抗干扰能力，透过“表面现象看本质”，在引擎的内部层层剥离语句，排除干扰因素，构建识别其本质涵义。所以，语义检测上对SQL注入和XSS注入的识别不仅仅效果好、抗干扰能力强，而且误报率极小。
**机器学习模型检测引擎**，则主要作为实时漏洞防护体系中最后一道主要防线，弥补剩下的、极小概率未知的攻击威胁。通过海量攻击威胁数据训练出的机器学习模型，依靠其自身的泛化学习能力，承担着对经过语义分析引擎和规则分析引擎检测后，仍具备可疑攻击风险的请求报文进行进一步的深入检测。目前，机器学习模型检测引擎中内置了三种攻击类型的检测：SQL注入防护、XSS注入防护、命令执行防护。由于应用场景为边缘节点上的实时检测，而机器学习模型在检测时会进行大量的向量转化与计算，属于CPU计算密集型，为了减低计算带来的性能损失，避免模型计算给访客带来访问不佳体验，所以我们在设计上，将机器学习模型检测放在了检测系统中靠后的位置，而且可以进行机器学习模型检测的报文要具备一定的感兴趣特质（即达到一定的可疑性）。经过机器学习模型计算，输入的报文最终会计算出一个0-1之间的值，可以简单的理解为一个概率值，越接近于1则说明其具备攻击的可能性越高。
**自动机算法核心驱动引擎**，其核心思想来源于IO的多路复用思想。对于系统研发或者后端底层的研发人员来说，对于select、poll、epoll机制一定不陌生，他们都是IO多路复用机制，可以监听多个描述符的读/写事件，一旦某个描述符准备就绪（即有可读或可写事件发生），就能够将准备就绪的事件通知给关心的应用程序去处理该事件。
我们知道在利用规则引擎规则检测攻击上，大多数漏洞防护产品的实现上，基于遍历思想。即当请求达到时，会对规则库中的每条规则都进行匹配检测处理，以确定请求是否具备危险行为。很明显，这种做法是出力不讨好的，而且多数规则是基于正则表达式模式匹配，无论从性能方面考虑，还是处理速度上，都是不可取的策略。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
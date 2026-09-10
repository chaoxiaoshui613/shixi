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

Document: Web安全加速技术白皮书 v2.0 20200423.docx [part 4]

Known glossary terms (extract relations ONLY between these):
  - 智能解码引擎 — [concept] 一种基于自动机算法核心驱动引擎的解码机制，用于发现感兴趣项并驱动解码器工作，解决嵌套编码问题。
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 自动机算法 — [concept] 一种算法，作为智能解码引擎的核心驱动，用于发现感兴趣项。
  - 风险决策模块 — [concept] 依据检测结果进行决策的模块。
  - 自动机算法核心驱动引擎 — [concept] 基于有限状态机实现的高效规则驱动引擎，类似epoll机制
  - IO多路复用 — [concept] 一种IO处理机制，可同时监听多个描述符的读写事件
  - SELECT — [concept] IO多路复用机制之一，需要遍历所有感兴趣项
  - POLL — [concept] IO多路复用机制之一
  - EPOLL — [concept] IO多路复用机制之一，可高效触发感兴趣事件
  - 有限状态机 — [concept] 用于自动机算法核心驱动引擎的状态机模型
  - 事项表 — [concept] 绑定在感兴趣项上的检测动作映射表
  - 多模式匹配 — [concept] 在一次扫描中同时发现多个感兴趣项的过程
  - 风险处理模块 — [concept] 根据业务配置执行处置动作的模块
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 多路复用 — [concept] HTTP2的特性，允许多个请求共享一个连接
  - 观察模式 — [concept] 漏洞攻击防护的一种模式，实时检测分析攻击但不进行拦截。
  - 风险评估 — [concept] 评估系统安全风险的过程，渗透测试是其重要环节

---BEGIN DOCUMENT---
### **2.1.2 原理和技术实现**
上文：测处理，以确定请求是否具备危险行为。很明显，这种做法是出力不讨好的，而且多数规则是基于正则表达式模式匹配，无论从性能方面考虑，还是处理速度上，都是不可取的策略。
领悟IO的多路复用思想，我们实现一种依据具体的请求内容，做到只对该请求内容感兴趣的规则才做相应的检测。言下之意，对该请求不敢兴趣、无任何关系的规则即会直接忽略，从而规避掉无意义的检测，从未大大提高检测效率。
在实现类似IO多路复用思想机制上，能够实现出类似epoll机制的驱动机制是最理想的。因为如果是类似select机制，需要对所有预置的感兴趣项扫描遍历一遍，找出其中出现的感兴趣，再做触发处理，效果上还是达不到我们想要的。
所以，我们最终实现的一种类似epoll机制思想的核心驱动引擎----自动机算法核心驱动引擎。自动机算法核心驱动引擎，通过构造出的一个有限状态机，对请求报文内容，从前向后，游标式扫描，扫描过程中发现感兴趣项，则立即触发该感兴趣项上绑定注册好的事项表，进而驱动相应事项的具体检测逻辑与评估逻辑。检测并评估后，如果未能达到风险评级，则会依靠已经维持的状态，继续向后进行接下来的扫描，从而发现是否还有其他感兴趣的项。
感兴趣项上绑定注册好的事项表，也是我们在构造有限状态机时，构建的一个具备映射关系的事项表。简单地说，感兴趣的项，可以理解成一个简明且具备代表性的字符串。事项表，则由一串可以执行具体检测动作的事项构成。即事项表中的每一项，对应需要进行的具体检测动作相绑定（该检测动作可能是SQL语义检测，也可能是SQL的正则表达式规则检测），进而触发驱动相应的检测执行。事项表中至少存在一个事项。当存在多个事项时，则表示感兴趣的项与多个具体检测动作相绑定，会依次执行多个检测动作。
寻找感兴趣的项的操作是极其轻量的，如果把待检测的请求内容看作是一串字符串，其过程类似于从前向后扫描一遍，在扫描的过程中，可以同时发现所有感兴趣的项，即多模式匹配过程。该算法均摊情况下，具有近似于线性的时间复杂度，即给定一个长度为n的字符串，其中含有感兴趣的项数为m，则时间复杂度约为O（n+m）。
除此之外，还有两个主要的模块：风险决策模块和风险处理模块。
**风险决策模块**，在三大引擎实时的检测中实时地与之交互，完成打分机制、风险评估等工作。
**风险处理模块**，主要是根据业务系统配置的处置动作做相应的处理，如阻断请求并返回阻断响应页面或者观察模式下的日志采集等。
• - **智能解码引擎**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
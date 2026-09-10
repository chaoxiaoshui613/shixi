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

Document: Web安全加速技术白皮书 v2.0 20200423.docx [part 2]

Known glossary terms (extract relations ONLY between these):
  - 规则检测引擎 — [concept] 基于规则的检测引擎
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - 阻断 — [concept] 阻止请求通过的处置动作
  - .a — [concept] iOS静态库文件格式
  - 自动机算法 — [concept] 一种算法，作为智能解码引擎的核心驱动，用于发现感兴趣项。
  - 机器学习模型检测引擎 — [concept] aliases=AI模型检测引擎 基于机器学习模型进行攻击检测的引擎，是实时漏洞防护体系中的最后一道防线
  - XSS注入 — [concept] 一种常见的Web攻击方式，通过注入恶意脚本进行攻击。
  - Fuzzing技术 — [concept] aliases=模糊测试 一种模糊测试技术，用于绕过防护尝试。
  - 0day漏洞 — [concept] aliases=零日漏洞 0Day漏洞，指尚未公开的软件漏洞。
  - 机器学习模型 — [concept] 用于Webshell识别的预测模型，基于训练数据生成。
  - 漏洞防护 — [concept] 安全防护功能，用于检测和阻断携带攻击payload的请求。
  - AI模型 — [concept] 用于检测恶意扫描或攻击的人工智能模型
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型

---BEGIN DOCUMENT---
### **2.1.2 原理和技术实现**
• - **“1+3”核心防护体系**
漏洞防护核心体系主要由“1+3”防护体系构成，“1”指的是自动机算法驱动机制，“3”则指的是由规则检测引擎、语义检测引擎、机器学习模型检测引擎这三大引擎组成。
**规则检测引擎**，主要用于紧急漏洞、新型漏洞、0day漏洞等快速响应、有效实施防护，达到快速响应、快速防护、及时阻断新型漏洞对应用及业务造成攻击的风险。之所以仍保留规则检测引擎，正是由于其具备天生的可靠性、可控性、灵活性。试想下，在新型漏洞出现的时候，并且恰好现有的语义检测引擎和AI模型检测引擎均不能识别时，此时若针对该新型漏洞，进行新的机器学习模型训练迭代，一方面新的机器学习模型进行训练迭代，需要足够的新型样本数据，这就需要一个前提条件，要准备足够的样本数据，另外还要考虑训练时长及精度的参数调优等问题，在及时性以及效果上很难保证快速响应、快速防护；同样的对于语义检测引擎，我们能要考虑新型攻击的指纹特征、语法树构建等因素，甚至需要完善内部的代码处理逻辑，并进行新的编译与发布。
总而言之，规则检测引擎与其他的引擎相比，在快速响应、快速防护、灵活调整、可控性强上仍具备其天然优势。
**语义检测引擎**，主要用于应对各种绕过手法，目前支持SQL注入语义检测和XSS注入语义检测。SQL注入和XSS注入是最容易出现且容易被利用的攻击，对于黑客攻击者来说，也总是喜爱尝试寻找SQL或XSS的注入点，一旦发现业务系统中存在SQL注入点或XSS注入点，则会重点作为攻破的入口之一， 可谓是业务系统漏洞的重灾区。即便业务系统业务接口逻辑中做了一些安全策略或者开启了漏洞防护功能，黑客也总是绞尽脑汁进行各种尝试，试图寻找绕过点。攻击者通常会利用一种技术思想---Fuzzing技术（模糊测试），作为绕过防护尝试的方针。总体思路就是利用脚本或工具，在主体的注入语句中掺杂一些干扰因素、特殊字符符号或构建、拼接成较为独特的语句，这对于漏洞防护体系来说，特别是仅依靠正则表达式规则的防护来说，对抗成本和要求是较为严格的。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
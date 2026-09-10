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

Document: Web安全加速技术白皮书 v2.0 20200423.docx [part 1]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 漏洞入侵模块 — [concept] 用于检测和处置针对Web系统脆弱性的入侵行为的模块。
  - 自动机算法 — [concept] 一种算法，作为智能解码引擎的核心驱动，用于发现感兴趣项。
  - 语义分析引擎 — [concept] 用于语义分析的检测引擎，是三大核心检测引擎之一。
  - 规则引擎 — [concept] 用于规则检测的引擎，是三大核心检测引擎之一。
  - 机器学习引擎 — [concept] 用于机器学习检测的引擎，是三大核心检测引擎之一。
  - 风险决策模块 — [concept] 依据检测结果进行决策的模块。
  - 风险处置模块 — [concept] 依据检测结果进行处置的模块。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 上海云盾 — [product] 提供Web安全加速产品的公司
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - Shell — [concept] 操作系统的命令行解释器
  - 法律责任 — [concept] 法律概念，指违反法律应承担的责任
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - Web安全加速产品 — [contact] 上海云盾科技有限公司的产品名称，用于Web安全加速。
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
（文档开头）
Web安全加速产品技术白皮书
上海云盾科技有限公司
2020年4月
表格：版本 完成时间 起草人 修订 v1.0 2020年4月21日 朱传江、刘美麟 朱传江、刘美麟 v2.0 2020年4月23日 高力、刘贺 朱传江、刘美麟
表格1：
列包括：版本、完成时间、起草人、修订。
版本为v1.0；完成时间为2020年4月21日；起草人为朱传江、刘美麟；修订为朱传江、刘美麟。
版本为v2.0；完成时间为2020年4月23日；起草人为高力、刘贺；修订为朱传江、刘美麟。
# **保密申明**
本文为上海云盾信息技术有限公司Web安全加速产品核心技术秘密和商业秘密，文中出现的任何文字叙述、文档格式、插图、照片、方法、过程等内容，除另有特别注明，仅供内部学习使用，禁止外部传播。
任何个人、机构在履行商业合作过程中，以任何方式获知了本文，均对本文负有保密义务，不得向任何第三方透露或泄露其中部分或全部内容。否则，我方有权追究泄密方法律责任，并且由此产生的一切后果由泄密方承担。
### **2.1.1 模块说明**
漏洞入侵模块由自动机算法驱动，基于语义分析引擎、规则引擎和机器学习引擎三大部分，面向针对Web系统脆弱性造成的入侵行为进行检测和处置。自动机算法驱动引擎可灵活调配三大核心检测引擎对威胁进行检测，三大核心检测引擎极大程度地提升了漏洞检测的准确率和召回率，具有很强的抗干扰性；同时，风险决策模块和风险处置模块可以依据检测结果进行决策和处置，使整个威胁防御过程更灵活，更贴合用户需求。
同时，针对Webshell，该模块提供了专门的完全基于机器学习的检测引擎，以确保精确识别真正的Webshell。这种检测方式无需考虑Webshell源文件进行如何的变形及加密，亦无需考虑请求通信中是否含有特征，只要黑客攻击者尝试访问Webshell时，均可被识别。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
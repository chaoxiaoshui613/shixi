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

Document: 白山云渗透测试服务技术白皮书.pdf [part 6]

Known glossary terms (extract relations ONLY between these):
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 操作记录 — [concept] 查看和查询Web安全加速操作日志的功能
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 内部测试 — [concept] 从内部网络进行的渗透测试
  - 外部测试 — [concept] 从外部网络进行的渗透测试
  - 测试方式 — [concept] 测试的具体方法或手段
  - 单次服务 — [concept] 一次性提供的服务
  - 年度服务 — [concept] 按年度提供的服务
  - 渗透测试方法论 — [concept] 渗透测试的方法论体系
  - 渗透测试模型 — [concept] 描述渗透测试从五个方面进行测试的框架
  - 信息收集技术 — [concept] 渗透测试中收集目标系统信息的技术手段
  - 站点信息收集 — [concept] 收集WEB服务信息、数据库信息和站点结构的过程
  - 单次服务和年度服务 — [concept] 按服务周期划分的服务类型
  - 时间的控制 — [concept] 对服务时间进行管理控制
  - 目标对象的选择 — [concept] 选择测试目标对象的过程

---BEGIN DOCUMENT---
## 目录
上文：.... 5
3.2.1 内部测试和外部测试 .........................................................
3.2.2 测试方式 ................................................................... 6
3.2.3 单次服务和年度服务 ......................................................... 6
3.3 服务流程 .............. ...................................................... 6
3.4 服务特点和优势 ........................................................
3.6 服务注意事项 .........................................................
3.6.1 时间的控制 ................................................................. 8
3.6.6 目标对象的选择 ............................................................. 9
3.6.7 操作记录 ................................................................... 9
四.渗透测试方法论 ................................................................... 10
4.1 渗透测试模型 .................................................................. 10
4.2 信息收集技术 ............
4.2.1 系统和应用信息收集 ........................................................ 11
4.2.2 站点信息收集 .............................................................. 11
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
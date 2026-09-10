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

Document: 白山云渗透测试服务技术白皮书.pdf [part 5]

Known glossary terms (extract relations ONLY between these):
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 概述 — [concept] 报告中对测试总体情况的概述章节
  - 脆弱性评估 — [concept] 评估系统脆弱性的过程，与渗透测试相区别
  - 基本概念 — [concept] 服务中涉及的基础定义和术语
  - 客户收益 — [concept] 客户从服务中获得的益处
  - 政策文件 — [concept] 与服务相关的政策文件
  - 服务范围 — [concept] 服务覆盖的边界和内容
  - 内部测试 — [concept] 从内部网络进行的渗透测试
  - 外部测试 — [concept] 从外部网络进行的渗透测试
  - 渗透测试的必要性 — [concept] 说明进行渗透测试的重要性和理由
  - 政策文件或标准 — [concept] 服务实施所依据的政策或标准

---BEGIN DOCUMENT---
## 目录
一.服务概述 .......................................................................... 1
1.1 基本概念 ............ ...................................................... 1
1.2 渗透测试与脆弱性评估区别 ....................................................... 1
1.3 渗透测试的必要性 ............................................................... 1
1.4 客户收益 ....................................................................... 2
二.服务的实施标准或原则 .............................................................. 2
2.1 政策文件或标准 ................................................................. 2
2.2 服务原则 ....................................................................... 3
三.渗透测试服务内容 .................................................................. 5
3.1 服务范围 ............................................................... ...... 5
3.2 服务方式 .......... ................................................... 5
3.2.1 内部测试和外部测试 .........................................................
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
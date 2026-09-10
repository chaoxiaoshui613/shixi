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

Document: XXX公司互联网暴露面检测报告模版.docx

Known glossary terms (extract relations ONLY between these):
  - 风险资产 — [concept] 存在安全风险的信息资产
  - 风险分布 — [concept] 风险在不同资产或区域的分布情况
  - 收敛处置建议 — [concept] 针对风险收敛和处置提出的建议
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - 概述 — [concept] 报告中对测试总体情况的概述章节
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 互联网 — [concept] 全球性的计算机网络系统

---BEGIN DOCUMENT---
# XXX公司互联网暴露面检测报告模版 - concise document brief
该文档为XXX公司互联网暴露面检测报告模版，概述了检测发现的风险资产、风险分布及收敛处置建议，并附有详细数据附件。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
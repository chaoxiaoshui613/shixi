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

Document: 白山云渗透测试报告模板（demo）.pdf

Known glossary terms (extract relations ONLY between these):
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 渗透测试报告模板 — [concept] 用于记录渗透测试过程与结果的报告模板
  - 测试声明 — [concept] 报告中声明测试范围、授权等信息的章节
  - 概述 — [concept] 报告中对测试总体情况的概述章节
  - 漏洞详情 — [concept] 记录发现的漏洞详细信息的章节
  - 安全建议 — [concept] 针对漏洞提出的安全改进建议章节
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 文档 — [concept] 文档文件，作为暴露面检测对象

---BEGIN DOCUMENT---
# 白山云渗透测试报告模板（demo） - concise document brief
该文档是白山云科技提供的渗透测试报告模板（demo），用于记录对XX公司XX系统的渗透测试过程与结果，包含测试声明、概述、步骤、漏洞详情及安全建议等章节。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
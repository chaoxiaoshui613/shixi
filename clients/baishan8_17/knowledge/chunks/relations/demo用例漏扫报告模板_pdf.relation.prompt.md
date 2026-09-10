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

Document: demo用例漏扫报告模板.pdf

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 立即扫描 — [concept] 一种执行方式，指立即开始扫描
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 上海云盾 — [product] 提供Web安全加速产品的公司
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - YUNDUNWeb漏洞扫描报告 — [contact] 上海云盾信息技术有限公司生成的Web漏洞扫描报告类型
  - web全面扫描 — [contact] 一种扫描模式，指对Web应用进行全面扫描

---BEGIN DOCUMENT---
# demo用例漏扫报告模板 - concise document brief
该报告为上海云盾信息技术有限公司生成的YUNDUN Web漏洞扫描报告，针对目标站点rsbot.lvluoyun.com进行扫描，共发现10个漏洞（高危1个、中危1个、低危6个、信息2个），扫描模式为web全面扫描，执行方式为立即扫描。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
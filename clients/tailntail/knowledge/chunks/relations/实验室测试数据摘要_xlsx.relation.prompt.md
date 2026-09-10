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
6. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 实验室测试数据摘要.xlsx

Known glossary terms (extract relations ONLY between these):
  - dB — [acronym] 分贝，增益或衰减单位
  - 水泵 — [concept] 用于输送液体的机械设备
  - 老化测试 — [concept] 通过长时间运行检验产品性能稳定性的测试方法
  - FDA认证 — [jargon] 美国食品药品监督管理局颁发的认证
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
（文档开头）
表格：上述是水泵的老化测试数据，略去中间的过程数据，只关注开始和结束时间的数据
1、测试仪器与水泵距离为30cm，噪音≤26 dB
2、水泵寿命，连续运行10000h无衰减
3、已取得FDA认证，详见认证与合规文件
表格1：
列包括：上述是水泵的老化测试数据，略去中间的过程数据，只关注开始和结束时间的数据
1、测试仪器与水泵距离为30cm，噪音≤26 dB
2、水泵寿命，连续运行10000h无衰减
3、已取得FDA认证，详见认证与合规文件。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
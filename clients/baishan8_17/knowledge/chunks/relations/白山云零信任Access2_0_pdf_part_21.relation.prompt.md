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

Document: 白山云零信任Access2.0.pdf [part 21]

Known glossary terms (extract relations ONLY between these):
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - JUMEI.COM — [product] 大型互联网客户名称
  - 互联网 — [concept] 全球性的计算机网络系统

---BEGIN DOCUMENT---
## 数字白山
5G/loT时代，让世界每一台设备都能高质量的连接
8
8地办公：北京、上海、深圳、广州、厦门、贵阳、西雅图、新加坡
700+ 
复合型创新人才结构，包括：各大一线云厂 
商、海外等人
67.6%技术人员占比
400+ 已提交专利申请
203已获得专利
5000亿+每日处理全球请求数5000亿+
## 大型互联网
JUMEI.COM
## Thanks
A 白山云科技BAISHANCLOUD
Copyright © 2015-2022 Baishan. All rights reserved.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
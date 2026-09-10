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

Document: 白山云零信任Access2.0竞品比对.pdf

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 零信任产品 — [product] 基于零信任安全理念的产品
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 白山云零信任Access2.0 — [product] aliases=Access2.0 白山云推出的基于零信任理念的安全产品，版本为2.0
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 白山云零信任 — [product] 白山云提供的零信任安全产品/方案
  - Access2.0 — [product] 白山云零信任产品的版本名称
  - 文档 — [concept] 文档文件，作为暴露面检测对象

---BEGIN DOCUMENT---
# 白山云零信任Access2.0竞品比对 - concise document brief
该文档为白山云零信任Access2.0的竞品比对材料，对比了其与传统VPN及其他零信任产品的差异，并介绍了产品特性、优势及获得的认证荣誉。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
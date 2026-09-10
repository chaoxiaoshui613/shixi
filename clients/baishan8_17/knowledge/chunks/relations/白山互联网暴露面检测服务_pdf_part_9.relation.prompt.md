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

Document: 白山互联网暴露面检测服务.pdf [part 9]

Known glossary terms (extract relations ONLY between these):
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 互联网 — [concept] 全球性的计算机网络系统
  - 电商 — [concept] aliases=电子商务 电子商务的简称，指通过互联网进行的商业活动
  - 音视频 — [concept] 音频和视频内容的统称
  - 游戏 — [concept] 电子游戏或网络游戏
  - 在线教育 — [concept] 通过互联网进行的教育活动
  - 生活服务 — [concept] 提供日常生活相关服务的行业
  - 荔枝 — [product] 音视频领域的品牌或平台名称
  - 看联招聘 — [product] 资讯领域的品牌或平台名称

---BEGIN DOCUMENT---
## 感谢信
部信息心
表格：互联网 电商 音视频 游戏 在线教育 资讯 生活服务 荔枝 看联招聘
表格1：
列包括：互联网、电商、音视频、游戏、在线教育、资讯、生活服务。
音视频为荔枝；资讯为看联招聘。
## 用技术的力量，突破你的渴望
白山云科技有限公司
Copyright © 2015-2023 Baishan. All rights reserved.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
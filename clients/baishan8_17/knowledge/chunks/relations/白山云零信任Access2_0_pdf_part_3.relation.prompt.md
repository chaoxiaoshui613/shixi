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

Document: 白山云零信任Access2.0.pdf [part 3]

Known glossary terms (extract relations ONLY between these):
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 总体国家安全观 — [concept] 中国国家安全领域的总体指导思想
  - 数据安全治理体系 — [concept] 用于保障数据安全的治理体系
  - 法律责任 — [concept] 法律概念，指违反法律应承担的责任
  - 总则 — [concept] 法律文件中的总则部分
  - 附则 — [concept] 法律文件中的附则部分
  - 个人信息保护法 — [concept] 中国关于个人信息保护的法律

---BEGIN DOCUMENT---
## 第一章 总 则
第一条 为了规范数据处理活动，保障数据安全，促进数据开发利用，保护个人、组织的合法权益，维护国家主权、安全和发展利益，制定本法。
第二条 在中华人民共和国境内开展数据处理活动及其安全监管，适用本法在中华人民共和国境外开展数据处理活动，损害中华人民共和国国家安全、公共利益或者公民、组织合法权益的，依法追究法律责任第三条 本法所称数据，是指任何以电子或者其他方式对信息的记录。数据处理，包括数据的收集、存储、使用加工、传输、提供、公开等。数据安全，是指通过采取必要措施，确保数据处于有效保护和合法利用的状态，以及具条保障持续安全状态的能力。第四条 维护数据安全，应当坚持总体国家安全观，建立健全数据安全治理体系，提高数据安全保障能力。
## 中华人民共和国主席令
第九十一号
《中华人民共和国个人信息保护法》已由中华人民共和国第十三届全国人民代表大会常务委员会第三十次会议于2021年8月20日通过，现予公布，自2021年11月1日起施行。
中华人民共和国主席习近平
2021年8月20日
## 中华人民共和国个人信息保护法
(2021年8月20日第十三届全国人民代表大会常务委员会第三十次会议通过)
目 录
第一章 总 则
第二章 个人信息处理规则第一节 一般规定
第二节 敏感个人信息的处理规则
第一章 总 则
第三节 国家机关处理个人信息的特别规定
第一条 为了保护个人信息权益，规范个人
信息处理活动，促进个人信息合理利用，根据宪法，制定本法。
第三章 个人信息跨境提供的规则
第二条 自然人的个人信息受法律保护，任
第四章个人在个人信息处理活动中的权利
第五章 个人信息处理者的义务
第六章 履行个人信息保护职责的部门第七章 法律责任
何组织、个人不得侵害自然人的个人信息权益。第三条 在中华人民共和国境内处理自然人个人信息的活动，适用本法。
第八章 附 则
在中华人民共和国境外处理中华人民共和国境内自然人个人信息的活动，有下列情形之一的，也适用本法：
(一）以向境内自然人提供产品或者服务为目的；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
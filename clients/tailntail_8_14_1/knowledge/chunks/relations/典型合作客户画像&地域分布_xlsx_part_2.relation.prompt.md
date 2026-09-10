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

Document: 典型合作客户画像&地域分布.xlsx [part 2]

Known glossary terms (extract relations ONLY between these):
  - 亚马逊 — [concept] 电商平台，客户销售渠道之一
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 储粮桶 — [product] 宠物储粮容器，合作品类之一
  - 客户类型 — [concept] 表格字段，指客户销货方式
  - 销往国家 — [concept] 表格字段，指客户销售的国家或地区
  - 美国 — [concept] 国家名称，销往国家之一
  - 欧洲 — [concept] 地区名称，销往地区之一
  - 日本 — [concept] 国家名称，销往国家之一

---BEGIN DOCUMENT---
（文档开头）
上文：量/月订单量：按客户的实际合作实际情况填写，注意单位
合作年限：按合作年限的实际情况填写，注意单位，不足1年，换算小数表示 
目前出货前三大国家美国、欧洲、日本
表格1：
列包括：客户类型、销往国家、合作品类、年订单量级/月订单量级（年/月）、合作年限（年）。
客户类型为亚马逊（TJYY)；销往国家为澳大利亚；合作品类为饮水机；年订单量级/月订单量级（年/月）为8000/666；合作年限（年）为5+。
客户类型为亚马逊（JLT)；销往国家为美国/欧洲/日本；合作品类为饮水机；年订单量级/月订单量级（年/月）为70000/6000；合作年限（年）为3+。
客户类型为国内（MA)；销往国家为天猫/京东；合作品类为储粮桶；年订单量级/月订单量级（年/月）为60000/5000；合作年限（年）为5+。
客户类型为饮水机；销往国家为6000/500。
客户类型为国内；销往国家为京东；合作品类为饮水机；年订单量级/月订单量级（年/月）为1000/0；合作年限（年）为0.2。
客户类型为乐天；销往国家为日本；合作品类为饮水机；年订单量级/月订单量级（年/月）为6000/500；合作年限（年）为4+。
客户类型为独立站；销往国家为美国/墨西哥；合作品类为饮水机；年订单量级/月订单量级（年/月）为60000/5000；合作年限（年）为2+。
客户类型为亚马逊（PDL&NY)；销往国家为美国/欧洲；合作品类为饮水机；年订单量级/月订单量级（年/月）为35000/3000；合作年限（年）为4+。
客户类型为线上/线下；销往国家为荷兰/波兰；合作品类为饮水机；年订单量级/月订单量级（年/月）为13000/1000；合作年限（年）为2+。
客户类型为线上/亚马逊；销往国家为阿根廷/美国；合作品类为饮水机；年订单量级/月订单量级（年/月）为8000/666；合作年限（年）为4+。
客户类型为线上/线下；销往国家为韩国；合作品类为饮水机；年订单量级/月订单量级（年/月）为1000/0；合作年限（年）为0.2。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
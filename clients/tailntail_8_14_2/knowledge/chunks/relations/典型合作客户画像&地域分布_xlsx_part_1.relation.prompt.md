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

Document: 典型合作客户画像&地域分布.xlsx [part 1]

Known glossary terms (extract relations ONLY between these):
  - 宠物喂水器 — [product] aliases=宠物饮水器,宠物饮水机,饮水机 一种为宠物提供饮用水的设备，是本实用新型专利的名称。
  - 宠物喂食器 — [product] aliases=喂食器 一种用于自动或半自动喂养宠物的设备外观设计
  - 亚马逊 — [product] 电商平台，客户销货渠道之一
  - 线下连锁宠物店 — [concept] 线下销售渠道，宠物用品零售店
  - 除味器 — [product] 宠物除味设备，合作品类之一
  - 储粮桶 — [product] 公司研发的用于储存宠物粮食的容器产品
  - 客户类型 — [concept] 表格字段，表示客户销货方式
  - 销往国家 — [concept] 表格字段，表示产品销往的国家或地区
  - 合作品类 — [concept] 表格字段，表示合作的产品类别
  - 合作年限 — [concept] 表格字段，表示合作持续的年数
  - 乐天 — [product] 日本电商平台，客户类型之一
  - 天猫 — [product] 中国电商平台，销往国家之一
  - 京东 — [product] 中国电商平台，销往国家之一
  - 美国 — [concept] 国家名称，销往国家之一
  - 德国 — [concept] 国家名称，销往国家之一
  - 英国 — [concept] 国家名称，销往国家之一
  - 韩国 — [concept] 国家名称，销往国家之一
  - 加拿大 — [concept] 国家名称，销往国家之一
  - 澳大利亚 — [concept] 国家名称，销往国家之一

---BEGIN DOCUMENT---
（文档开头）
表格：客户类型 
销往国家 
合作品类 
年订单量级/月订单量级（年/月） 
合作年限（年） 
亚马逊（TJYY) 
澳大利亚 
饮水机 
8000/666 
5+ 
亚马逊（JLT) 
美国/欧洲/日本 
饮水机 
70000/6000 
3+ 
国内（MA) 
天猫/京东 
储粮桶 
60000/5000 
5+ 
饮水机 
6000/500 
国内 
京东 
饮水机 
1000/0 
0.2 
乐天 
日本 
饮水机 
6000/500 
4+ 
独立站 
美国/墨西哥 
饮水机 
60000/5000 
2+ 
亚马逊（PDL&NY) 
美国/欧洲 
饮水机 
35000/3000 
4+ 
线上/线下 
荷兰/波兰 
饮水机 
13000/1000 
2+ 
线上/亚马逊 
阿根廷/美国 
饮水机 
8000/666 
4+ 
线上/线下 
韩国 
饮水机 
1000/0 
0.2
表格：填写要求：
客户类型：主要写客户销货的方式（亚马逊、线下连锁宠物店等等）
销往国家：按客户实际情况填写（美国、德国、英国、韩国、加拿大等等）
合作品类：按实际情况填写即可（饮水机/喂食器/除味器/储粮桶）
年订单量/月订单量：按客户的实际合作实际情况填写，注意单位
合作年限：按合作年限的实际情况填写，注意单位，不足1年，换算小数表示 
目前出货前三大国家美国、欧洲、日本
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
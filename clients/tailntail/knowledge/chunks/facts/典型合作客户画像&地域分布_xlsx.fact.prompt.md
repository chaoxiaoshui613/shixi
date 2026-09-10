You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

Use these predicate types:
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like.
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. For an explicit public contact endpoint written as 'label: value', emit a has_contact fact. Keep the label and exact value together as the object; contact endpoints may become entities.
   Only an explicit public contact endpoint written as 'label: value' may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
6. Only extract facts with clear supporting text — don't invent
7. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: 典型合作客户画像&地域分布.xlsx

Known glossary terms (reference these as subjects):
  - L — [concept] 火线
  - N — [concept] 零线
  - 喂食器 — [product] 公司专利产品之一，宠物智能用品
  - 亚马逊 — [product] 电商平台，客户销货渠道之一
  - 线下连锁宠物店 — [concept] 实体零售渠道，客户销货方式之一
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 除味器 — [product] 宠物除味设备，合作品类之一
  - 储粮桶 — [product] 公司研发的用于储存宠物粮食的容器产品
  - 客户类型 — [concept] 表格字段，表示客户销货方式
  - 销往国家 — [concept] 表格字段，表示产品销往的国家或地区
  - 乐天 — [product] 日本电商平台，客户类型之一
  - 天猫 — [product] 中国电商平台，销往渠道之一
  - 京东 — [product] 中国电商平台，销往渠道之一
  - 美国 — [concept] 国家名称，销往国家之一
  - 韩国 — [concept] 国家名称，销往国家之一
  - 德国 — [concept] 国家名称，销往国家之一
  - 英国 — [concept] 国家名称，销往国家之一
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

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
表格2：
列包括：填写要求：
客户类型：主要写客户销货的方式（亚马逊、线下连锁宠物店等等）
销往国家：按客户实际情况填写（美国、德国、英国、韩国、加拿大等等）
合作品类：按实际情况填写即可（饮水机/喂食器/除味器/储粮桶）
年订单量/月订单量：按客户的实际合作实际情况填写，注意单位
合作年限：按合作年限的实际情况填写，注意单位，不足1年，换算小数表示。
填写要求：
客户类型：主要写客户销货的方式（亚马逊、线下连锁宠物店等等）
销往国家：按客户实际情况填写（美国、德国、英国、韩国、加拿大等等）
合作品类：按实际情况填写即可（饮水机/喂食器/除味器/储粮桶）
年订单量/月订单量：按客户的实际合作实际情况填写，注意单位
合作年限：按合作年限的实际情况填写，注意单位，不足1年，换算小数表示为目前出货前三大国家美国、欧洲、日本。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
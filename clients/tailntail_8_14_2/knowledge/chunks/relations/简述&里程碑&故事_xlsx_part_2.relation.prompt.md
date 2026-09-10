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

Document: 简述&里程碑&故事.xlsx [part 2]

Known glossary terms (extract relations ONLY between these):
  - 杨友明 — [concept] aliases=YoumiYang,杨友明先生 公司创始人，技术型连续创业者
  - 高新技术企业 — [concept] 公司资质认定，指科技型高新技术企业
  - 宠物喂水器 — [product] aliases=宠物饮水器,宠物饮水机,饮水机 一种为宠物提供饮用水的设备，是本实用新型专利的名称。
  - 储粮桶 — [product] 公司研发的用于储存宠物粮食的容器产品
  - 称重喂食碗 — [product] 公司首款产品，具有称重功能的宠物喂食碗
  - 1.0代饮水机 — [product] 公司推出的第一代饮水机产品

---BEGIN DOCUMENT---
（文档开头）
上文：创始人杨友明先生和团队，一起到客户处解释情况，争取时间完善产品，最终产品成功上线后，也给我们的客户带来了一个不错的市场反响，并在投入市场后的第二个月进行了加单。
表格1：
列包括：创始人背景简述、创始人 杨友明（Youmi Yang），一位热爱生活、心怀匠心的技术型连续创业者。
深耕家电行业多年，曾历练于多家知名家电大厂，沉淀了扎实的小家电研发功底与行业视野。他天生细腻敏锐，善于从日常烟火里捕捉生活琐碎痛点，痴迷于用技术创新，为普通人解决生活里的小麻烦、小不便。深耕产品设计、钻研技术机理多年，他对用户真实需求、产品功能创新有着自己独到的理解与落地思路。始终坚守非创新、不出品的初心信条，不跟风、不将就，只为做出真正好用、贴心、有温度的产品。
在他的创业理念里，从来没有做不到的设计与构想，只有愿意沉下心、慢慢打磨的匠心，宁愿延迟交付，也绝不妥协创新与体验。。
创始人背景简述为团队里程碑事件；创始人 杨友明（Youmi Yang），一位热爱生活、心怀匠心的技术型连续创业者。
深耕家电行业多年，曾历练于多家知名家电大厂，沉淀了扎实的小家电研发功底与行业视野。他天生细腻敏锐，善于从日常烟火里捕捉生活琐碎痛点，痴迷于用技术创新，为普通人解决生活里的小麻烦、小不便。深耕产品设计、钻研技术机理多年，他对用户真实需求、产品功能创新有着自己独到的理解与落地思路。始终坚守非创新、不出品的初心信条，不跟风、不将就，只为做出真正好用、贴心、有温度的产品。
在他的创业理念里，从来没有做不到的设计与构想，只有愿意沉下心、慢慢打磨的匠心，宁愿延迟交付，也绝不妥协创新与体验。为2018.9.19 起点标记（公司成立/首款产品启动）
— 首款产品：称重喂食碗
2019.8.8 1.0代饮水机
2020.4.12 GMV破50万
2021.9.1 第2条产线投产
2022.1.12 海外大客户首单签约
2022.8.10 全球爆款储粮桶研发成功
2023.1 取得高新技术企业认定至今
2023.10.30 月产能破10万。
创始人背景简述为研发团队故事；创始人 杨友明（Youmi Yang），一位热爱生活、心怀匠心的技术型连续创业者。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: 简述&里程碑&故事.xlsx

Known glossary terms (reference these as subjects):
  - N — [concept] 零线
  - 杨友明 — [product] aliases=YoumiYang,杨友明先生 公司创始人，技术型连续创业者
  - 高新技术企业 — [concept] 公司资质认定，指科技型高新技术企业
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 储粮桶 — [product] 公司研发的用于储存宠物粮食的容器产品
  - 用户体验 — [concept] 用户体验
  - 称重喂食碗 — [product] 公司首款产品，具有称重功能的宠物喂食碗
  - 1.0代饮水机 — [product] 公司推出的第一代饮水机产品
  - 素洁饮水机 — [product] 公司的一款饮水机产品，初期用户体验待改进
  - 高新技术企业认定 — [concept] 国家对高新技术企业的资质认定
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 团队里程碑事件:2018.9.19 — [contact] aliases=团队里程碑事件 公开联系方式：团队里程碑事件=2018.9.19

---BEGIN DOCUMENT---
（文档开头）
表格：创始人背景简述 
创始人 杨友明（Youmi Yang），一位热爱生活、心怀匠心的技术型连续创业者。
深耕家电行业多年，曾历练于多家知名家电大厂，沉淀了扎实的小家电研发功底与行业视野。他天生细腻敏锐，善于从日常烟火里捕捉生活琐碎痛点，痴迷于用技术创新，为普通人解决生活里的小麻烦、小不便。深耕产品设计、钻研技术机理多年，他对用户真实需求、产品功能创新有着自己独到的理解与落地思路。始终坚守非创新、不出品的初心信条，不跟风、不将就，只为做出真正好用、贴心、有温度的产品。
在他的创业理念里，从来没有做不到的设计与构想，只有愿意沉下心、慢慢打磨的匠心，宁愿延迟交付，也绝不妥协创新与体验。 
团队里程碑事件 
2018.9.19 起点标记（公司成立/首款产品启动）
— 首款产品：称重喂食碗
2019.8.8 1.0代饮水机
2020.4.12 GMV破50万
2021.9.1 第2条产线投产
2022.1.12 海外大客户首单签约
2022.8.10 全球爆款储粮桶研发成功
2023.1 取得高新技术企业认定至今
2023.10.30 月产能破10万 
研发团队故事 
为了解决噪音、操作简化等需求，三个部件打手板次数多达40次 
素洁饮水机初期用户体验并非最佳，交期在即，为了将产品完善好，创始人杨友明先生和团队，一起到客户处解释情况，争取时间完善产品，最终产品成功上线后，也给我们的客户带来了一个不错的市场反响，并在投入市场后的第二个月进行了加单。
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
深耕家电行业多年，曾历练于多家知名家电大厂，沉淀了扎实的小家电研发功底与行业视野。他天生细腻敏锐，善于从日常烟火里捕捉生活琐碎痛点，痴迷于用技术创新，为普通人解决生活里的小麻烦、小不便。深耕产品设计、钻研技术机理多年，他对用户真实需求、产品功能创新有着自己独到的理解与落地思路。始终坚守非创新、不出品的初心信条，不跟风、不将就，只为做出真正好用、贴心、有温度的产品。
在他的创业理念里，从来没有做不到的设计与构想，只有愿意沉下心、慢慢打磨的匠心，宁愿延迟交付，也绝不妥协创新与体验。为为了解决噪音、操作简化等需求，三个部件打手板次数多达40次。
创始人背景简述为素洁饮水机初期用户体验并非最佳，交期在即，为了将产品完善好，创始人杨友明先生和团队，一起到客户处解释情况，争取时间完善产品，最终产品成功上线后，也给我们的客户带来了一个不错的市场反响，并在投入市场后的第二个月进行了加单。。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
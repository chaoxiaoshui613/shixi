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

Document: 部分专利与产品对应表（可对外展示）.xlsx [part 1]

Known glossary terms (extract relations ONLY between these):
  - 一种可伸缩调节的夹取器 — [product] aliases=可伸缩调节的夹取器 专利名称，指一种可伸缩调节的夹取器
  - 实用新型专利 — [concept] 中国专利法中的一种专利类型，保护产品的形状、构造或者其结合所提出的适于实用的新的技术方案。
  - 一种可旋转排污的宠物饮水器 — [product] aliases=可旋转排污的宠物饮水器 该专利的正式名称，指一种可旋转排污的宠物饮水器
  - 宠物投食器用倾倒警报装置 — [product] 一种用于宠物投食器的倾倒警报装置，属于实用新型专利
  - 宠物烘干箱 — [product] 用于烘干宠物毛发的设备
  - 一种宠物脚踏智能饮水机 — [product] aliases=宠物脚踏智能饮水机 该专利的名称，指一种通过宠物脚踏方式供水的智能饮水设备
  - 感应式宠物饮水机 — [product] 一种通过感应方式为宠物提供饮水的设备
  - 一种打翻后不溢水的宠物喂水装置 — [product] aliases=打翻后不溢水的宠物喂水装置 该专利的名称，指一种在打翻后不会溢水的宠物喂水装置
  - 拾取器的夹头装置 — [product] 一种用于拾取器的夹头装置，属于实用新型专利
  - 一种新型宠物喂食器 — [product] aliases=宠物喂食器B,新型宠物喂食器 该专利的正式名称，指代一种宠物喂食器产品
  - 逗猫棒 — [product] aliases=一种逗猫棒 该专利的实用新型名称，指一种逗猫棒产品
  - 宠物饮水机 — [product] aliases=宠物饮水器 一种为宠物提供饮用水的设备，是本实用新型专利的名称。
  - 宠物喂食器 — [product] aliases=喂食器 一种用于自动或半自动喂养宠物的设备外观设计
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 储粮桶 — [product] 宠物储粮容器，合作品类之一
  - 宠物喂养用水粮碗 — [product] 一种用于宠物喂养的、同时容纳水和粮食的碗具外观设计
  - 外观设计专利 — [concept] 专利类型，指对产品外观设计授予的专利权
  - 宠物喂水器 — [product] 一种用于宠物饮水的设备，本专利保护其外观设计
  - 抽真空 — [concept] 将容器内空气抽出形成真空状态的过程
  - 滤盒 — [product] 一种过滤装置的外观设计产品名称
  - 用于拾取器的伸缩管 — [product] 一种用于拾取器的伸缩管专利名称
  - 电源盒 — [product] 一种用于供电的盒状设备
  - 除臭盒可充电 — [product] 一种可充电的除臭盒产品，作为外观设计专利的客体
  - 饮水机旋涡式 — [product] aliases=饮水机漩涡式 一种外观设计专利的产品名称，指旋涡式饮水机
  - 软胶气密性密封贴合机构 — [product] 软胶气密性密封贴合机构
  - 伸缩式拾便器 — [product] 可伸缩的拾便器
  - 伸缩杆的按压式手柄 — [product] 伸缩杆的按压式手柄
  - 集成式宠物饮水机 — [product] 集成式宠物饮水机
  - 宠物饮水机的水位视窗结构 — [product] 宠物饮水机的水位视窗结构
  - 易于开启的真空储粮桶 — [product] 易于开启的真空储粮桶
  - 智能抽真空储粮器 — [product] aliases=智能真空储粮桶 智能抽真空储粮器
  - 宠物饮水机4L — [product] 宠物饮水机（4L）
  - 线控宠物饮水机 — [product] 线控宠物饮水机
  - 储粮桶的密封结构 — [product] 储粮桶的密封结构
  - 监控水温的宠物饮水机 — [product] 监控水温的宠物饮水机
  - 宠物饮水机6L — [product] 宠物饮水机（6L）
  - 专利号 — [concept] 专利的唯一编号标识

---BEGIN DOCUMENT---
（文档开头）
表格：专利号
专利类型
专利名称
对应产品功能
6586438
外观设计专利证书
宠物喂食器（B）
6512887
外观设计专利证书
宠物喂食器
6513321
外观设计专利证书
宠物喂水器
6372385
外观设计专利证书
宠物喂养用水粮碗
16791311
实用新型专利证书
宠物饮水机
7224066
外观设计专利证书
宠物饮水器
6856476
外观设计专利证书
除臭盒（可充电）
7312064
外观设计专利证书
电源盒
7292115
外观设计专利证书
滤盒
14163070
实用新型专利证书
一种宠物烘干箱
13845064
实用新型专利证书
一种宠物脚踏智能饮水机
14031734
实用新型专利证书
一种宠物投食器用倾倒警报装置
13242540
实用新型专利证书
一种打翻后不溢水的宠物喂水装置
13841916
实用新型专利证书
一种逗猫棒
13858138
实用新型专利证书
一种感应式宠物饮水机
16109304
实用新型专利证书
一种可伸缩调节的夹取器
16796353
实用新型专利证书
一种可旋转排污的宠物饮水器
17002145
实用新型专利证书
一种拾取器的夹头装置
16557784
实用新型专利证书
一种新型宠物喂食器
7319848
外观设计专利证书
饮水机（漩涡式）
17004791
实用新型专利证书
用于拾取器的伸缩管
18898950
实用新型专利证书
一种软胶气密性密封贴合机构
17129656
实用新型专利证书
一种伸缩式拾便器
17507722
实用新型专利证书
伸缩杆的按压式手柄
18021753
实用新型专利证书
集成式宠物饮水机
18067021
实用新型专利证书
宠物饮水机的水位视窗结构
18291617
实用新型专利证书
易于开启的真空储粮桶
7620520
外观设计专利证书
智能抽真空储粮器
7678619
外观设计专利证书
智能真空储粮桶
7747753
外观设计专利证书
智能宠物饮水机（2）
7777274
外观设计专利证书
宠物饮水机（4L）
20662656
实用新型专利证书
线控宠物饮水机
20714728
实用新型专利证书
储粮桶的密封结构
21839224
实用新型专利证书
监控水温的宠物饮水机
8590472
外观设计专利证书
宠物饮水机（6L）
8675126
外观设计专利证书
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
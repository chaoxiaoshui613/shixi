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

Document: 部分专利与产品对应表（可对外展示）.xlsx [part 1]

Known glossary terms (extract relations ONLY between these):
  - L — [concept] 火线
  - 一种可伸缩调节的夹取器 — [product] 本实用新型专利的名称，指一种可伸缩调节的夹取器
  - 实用新型专利证书 — [concept] 国家知识产权局颁发的证明实用新型专利权授予的证书。
  - 实用新型专利 — [concept] 中国专利法下的一种专利类型，指对产品的形状、构造或者其结合所提出的适于实用的新的技术方案
  - 专利号 — [concept] 专利的唯一标识编号，本专利的专利号为ZL2020 30740587.6。
  - 一种可旋转排污的宠物饮水器 — [product] 专利名称，指一种可旋转排污的宠物饮水器
  - 一种宠物投食器用倾倒警报装置 — [product] 一种用于宠物投食器的倾倒警报装置，是本实用新型专利的名称。
  - 一种宠物烘干箱 — [product] 一种用于宠物烘干的设备，作为专利名称出现
  - 实用新型 — [concept] 中国专利法中的一种专利类型，指对产品的形状、构造或者其结合所提出的适于实用的新的技术方案
  - 一种宠物脚踏智能饮水机 — [product] 一种宠物用脚踏式智能饮水机，作为实用新型专利的名称
  - 感应式宠物饮水机 — [product] 一种通过感应方式为宠物提供饮水的设备
  - 一种打翻后不溢水的宠物喂水装置 — [product] 一种宠物喂水装置，设计为打翻后不溢水
  - 一种拾取器的夹头装置 — [product] 一种用于拾取器的夹头装置，作为实用新型专利名称
  - 一种新型宠物喂食器 — [product] 该专利的实用新型名称，指一种宠物喂食器的新型设计
  - 一种逗猫棒 — [product] 实用新型专利的名称，指一种逗猫棒产品
  - 宠物饮水机 — [product] 一种用于宠物饮水的装置，本专利的实用新型名称。
  - 喂食器 — [product] 公司专利产品之一，宠物智能用品
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 储粮桶 — [product] 公司研发的用于储存宠物粮食的容器产品
  - 宠物喂养用水粮碗 — [product] 一种用于宠物喂养的、同时容纳水和粮食的碗的外观设计专利名称
  - 外观设计专利证书 — [concept] 国家知识产权局颁发的证明外观设计专利权授予的官方证书
  - 宠物喂水器 — [product] 一种用于宠物饮水的装置，本外观设计专利的名称。
  - 外观设计专利 — [concept] 一种专利类型，保护产品的外观设计，本证书所授予的专利类型。
  - 专利证书 — [concept] 证明专利权授予的官方文件。
  - 宠物喂食器 — [product] 一种用于自动或半自动喂养宠物的设备，本专利的外观设计名称。
  - 宠物饮水器 — [product] 一种用于宠物饮水的装置，本外观设计专利的名称。
  - 抽真空 — [concept] 将容器内空气抽出形成真空的过程
  - 滤盒 — [product] 外观设计专利的名称，指一种过滤盒产品的外观设计
  - 用于拾取器的伸缩管 — [product] 一种用于拾取器的伸缩管实用新型专利
  - 电源盒 — [product] 一种外观设计专利的名称，指用于容纳电源的盒子
  - 除臭盒可充电 — [product] aliases=除臭盒 一种可充电的除臭盒外观设计专利名称
  - 宠物脚踏智能饮水机 — [product] 一种宠物饮水机，通过脚踏方式控制出水
  - 宠物投食器用倾倒警报装置 — [product] 用于宠物投食器的倾倒报警装置
  - 打翻后不溢水的宠物喂水装置 — [product] 一种防止打翻后溢水的宠物喂水装置
  - 逗猫棒 — [product] 逗猫用的玩具棒
  - 可伸缩调节的夹取器 — [product] 可伸缩调节的夹取工具
  - 可旋转排污的宠物饮水器 — [product] 可旋转排污的宠物饮水器
  - 拾取器的夹头装置 — [product] 拾取器的夹头部分
  - 新型宠物喂食器 — [product] 新型宠物喂食器
  - 软胶气密性密封贴合机构 — [product] 软胶气密性密封贴合机构
  - 伸缩式拾便器 — [product] 伸缩式拾便器
  - 伸缩杆的按压式手柄 — [product] 伸缩杆的按压式手柄
  - 集成式宠物饮水机 — [product] 集成式宠物饮水机
  - 宠物饮水机的水位视窗结构 — [product] 宠物饮水机的水位视窗结构
  - 易于开启的真空储粮桶 — [product] 易于开启的真空储粮桶
  - 智能抽真空储粮器 — [product] 智能抽真空储粮器
  - 智能真空储粮桶 — [product] 智能真空储粮桶
  - 线控宠物饮水机 — [product] 线控宠物饮水机
  - 储粮桶的密封结构 — [product] 储粮桶的密封结构
  - 监控水温的宠物饮水机 — [product] 监控水温的宠物饮水机
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 11:23.5681 — [contact] aliases=11 公开联系方式：11=23.5681
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 11:24.5716 — [contact] aliases=11 公开联系方式：11=24.5716
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 11:221.3400 — [contact] aliases=11 公开联系方式：11=221.3400
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 11:2021-06-10 — [contact] aliases=11 公开联系方式：11=2021-06-10
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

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
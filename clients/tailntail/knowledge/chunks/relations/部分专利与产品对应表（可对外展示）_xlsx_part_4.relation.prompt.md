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

Document: 部分专利与产品对应表（可对外展示）.xlsx [part 4]

Known glossary terms (extract relations ONLY between these):
  - 1A — [concept] 1安培电流额定值
  - L — [concept] 火线
  - 实用新型专利证书 — [concept] 国家知识产权局颁发的证明实用新型专利权授予的证书。
  - 实用新型专利 — [concept] 中国专利法下的一种专利类型，指对产品的形状、构造或者其结合所提出的适于实用的新的技术方案
  - 专利号 — [concept] 专利的唯一标识编号，本专利的专利号为ZL2020 30740587.6。
  - 实用新型 — [concept] 中国专利法中的一种专利类型，指对产品的形状、构造或者其结合所提出的适于实用的新的技术方案
  - 宠物饮水机 — [product] 一种用于宠物饮水的装置，本专利的实用新型名称。
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 储粮桶 — [product] 公司研发的用于储存宠物粮食的容器产品
  - 外观设计专利证书 — [concept] 国家知识产权局颁发的证明外观设计专利权授予的官方证书
  - 外观设计专利 — [concept] 一种专利类型，保护产品的外观设计，本证书所授予的专利类型。
  - 专利证书 — [concept] 证明专利权授予的官方文件。
  - 宠物饮水器 — [product] 一种用于宠物饮水的装置，本外观设计专利的名称。
  - 抽真空 — [concept] 将容器内空气抽出形成真空的过程
  - 用于拾取器的伸缩管 — [product] 一种用于拾取器的伸缩管实用新型专利
  - 电源盒 — [product] 一种外观设计专利的名称，指用于容纳电源的盒子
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
上文：791；专利类型为实用新型专利证书；专利名称为用于拾取器的伸缩管。
专利号为18898950；专利类型为实用新型专利证书；专利名称为一种软胶气密性密封贴合机构。
专利号为17129656；专利类型为实用新型专利证书；专利名称为一种伸缩式拾便器。
专利号为17507722；专利类型为实用新型专利证书；专利名称为伸缩杆的按压式手柄。
专利号为18021753；专利类型为实用新型专利证书；专利名称为集成式宠物饮水机。
专利号为18067021；专利类型为实用新型专利证书；专利名称为宠物饮水机的水位视窗结构。
专利号为18291617；专利类型为实用新型专利证书；专利名称为易于开启的真空储粮桶。
专利号为7620520；专利类型为外观设计专利证书；专利名称为智能抽真空储粮器。
专利号为7678619；专利类型为外观设计专利证书；专利名称为智能真空储粮桶。
专利号为7747753；专利类型为外观设计专利证书；专利名称为智能宠物饮水机（2）。
专利号为7777274；专利类型为外观设计专利证书；专利名称为宠物饮水机（4L）。
专利号为20662656；专利类型为实用新型专利证书；专利名称为线控宠物饮水机。
专利号为20714728；专利类型为实用新型专利证书；专利名称为储粮桶的密封结构。
专利号为21839224；专利类型为实用新型专利证书；专利名称为监控水温的宠物饮水机。
专利号为8590472；专利类型为外观设计专利证书；专利名称为宠物饮水机（6L）。
专利号为8675126；专利类型为外观设计专利证书；专利名称为电源盒（1.5S）。
专利号为8757000；专利类型为外观设计专利证书；专利名称为宠物饮水机（1.5S）。
专利号为22774835；专利类型为实用新型专利证书；专利名称为宠物饮水机。
专利号为22534431；专利类型为实用新型专利证书；专利名称为宠物饮水机。
专利号为23173622；专利类型为实用新型专利证书；专利名称为双层桶体的排气结构及其真空储粮桶。
专利号为23329210；专利类型为实用新型专利证书；专利名称为储粮桶的密封结构及其真空储粮桶。
专利号为23069271；专利类型为实用新型专利证书；专利名称为储粮桶的桶盖开启结构及其真空储粮桶。
专利号为9065107；专利类型为外观设计专利证书；专利名称为宠物饮水器（带口腔清洁功能）。
专利号为9218834；专利类型为外观设计专利证书；专利名称为宠物饮水机（C011A）。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
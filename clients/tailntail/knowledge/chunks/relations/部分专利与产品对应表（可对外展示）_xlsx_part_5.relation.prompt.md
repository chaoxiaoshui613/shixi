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

Document: 部分专利与产品对应表（可对外展示）.xlsx [part 5]

Known glossary terms (extract relations ONLY between these):
  - 1A — [concept] 1安培电流额定值
  - 实用新型专利证书 — [concept] 国家知识产权局颁发的证明实用新型专利权授予的证书。
  - 实用新型专利 — [concept] 中国专利法下的一种专利类型，指对产品的形状、构造或者其结合所提出的适于实用的新的技术方案
  - 专利号 — [concept] 专利的唯一标识编号，本专利的专利号为ZL2020 30740587.6。
  - 实用新型 — [concept] 中国专利法中的一种专利类型，指对产品的形状、构造或者其结合所提出的适于实用的新的技术方案
  - 宠物饮水机 — [product] 一种用于宠物饮水的装置，本专利的实用新型名称。
  - 喂食器 — [product] 公司专利产品之一，宠物智能用品
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 储粮桶 — [product] 公司研发的用于储存宠物粮食的容器产品
  - 水泵 — [concept] 用于输送液体的机械设备
  - 外观设计专利证书 — [concept] 国家知识产权局颁发的证明外观设计专利权授予的官方证书
  - 外观设计专利 — [concept] 一种专利类型，保护产品的外观设计，本证书所授予的专利类型。
  - 专利证书 — [concept] 证明专利权授予的官方文件。
  - 宠物饮水器 — [product] 一种用于宠物饮水的装置，本外观设计专利的名称。
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 11:23.5681 — [contact] aliases=11 公开联系方式：11=23.5681
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 11:24.5716 — [contact] aliases=11 公开联系方式：11=24.5716
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 11:221.3400 — [contact] aliases=11 公开联系方式：11=221.3400
  - 11:2021-06-10 — [contact] aliases=11 公开联系方式：11=2021-06-10
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
（文档开头）
上文：；专利类型为外观设计专利证书；专利名称为宠物饮水器（带口腔清洁功能）。
专利号为9218834；专利类型为外观设计专利证书；专利名称为宠物饮水机（C011A）。
专利号为23768990；专利类型为实用新型专利证书；专利名称为真空储粮桶。
专利号为9588514；专利类型为外观设计专利证书；专利名称为宠物饮水机（素洁）。
专利号为9873709；专利类型为外观设计专利证书；专利名称为宠物饮水机控制模组（C015）。
专利号为9282253；专利类型为外观设计专利证书；专利名称为宠物饮水机（016）。
专利号为23946890；专利类型为实用新型专利证书；专利名称为用于宠物饮水机的水泵。
专利号为9585466；专利类型为外观设计专利证书；专利名称为喂食器（冰封）。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
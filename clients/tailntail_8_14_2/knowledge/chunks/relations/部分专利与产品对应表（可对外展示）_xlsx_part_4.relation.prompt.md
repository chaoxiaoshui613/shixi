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
  - 实用新型专利 — [concept] 中国专利类型之一，指对产品的形状、构造或者其结合所提出的适于实用的新的技术方案。
  - 专利号 — [concept] 专利的编号标识，用于唯一识别一项专利
  - 宠物喂水器 — [product] aliases=宠物饮水器,宠物饮水机,饮水机 一种为宠物提供饮用水的设备，是本实用新型专利的名称。
  - 储粮桶 — [product] 公司研发的用于储存宠物粮食的容器产品
  - 外观设计专利 — [concept] 专利类型，指对产品外观设计给予保护的专利
  - 抽真空 — [concept] 将容器内部空气抽出形成真空的过程
  - 用于拾取器的伸缩管 — [product] 一种用于拾取器的伸缩管专利名称
  - 电源盒 — [product] 一种用于供电的盒状设备
  - 一种软胶气密性密封贴合机构 — [product] 软胶气密性密封贴合机构专利
  - 一种伸缩式拾便器 — [product] 伸缩式拾便器专利
  - 伸缩杆的按压式手柄 — [product] 伸缩杆的按压式手柄专利
  - 集成式宠物饮水机 — [product] 集成式宠物饮水机专利
  - 宠物饮水机的水位视窗结构 — [product] 宠物饮水机的水位视窗结构专利
  - 易于开启的真空储粮桶 — [product] 易于开启的真空储粮桶专利
  - 智能抽真空储粮器 — [product] 智能抽真空储粮器外观设计专利
  - 智能真空储粮桶 — [product] 智能真空储粮桶外观设计专利
  - 宠物饮水机4L — [product] 4L容量宠物饮水机外观设计专利
  - 线控宠物饮水机 — [product] 线控宠物饮水机专利
  - 储粮桶的密封结构 — [product] 储粮桶的密封结构专利
  - 监控水温的宠物饮水机 — [product] 监控水温的宠物饮水机专利
  - 宠物饮水机6L — [product] 6L容量宠物饮水机外观设计专利
  - 电源盒1.5S — [product] 1.5S型号电源盒外观设计专利
  - 宠物饮水机1.5S — [product] 1.5S型号宠物饮水机外观设计专利
  - 宠物饮水器带口腔清洁功能 — [product] 带口腔清洁功能的宠物饮水器外观设计专利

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
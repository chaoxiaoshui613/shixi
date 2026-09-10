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

Document: 部分专利与产品对应表（可对外展示）.xlsx [part 5]

Known glossary terms (extract relations ONLY between these):
  - 实用新型专利 — [concept] 中国专利法中的一种专利类型，保护产品的形状、构造或者其结合所提出的适于实用的新的技术方案。
  - 宠物饮水机 — [product] aliases=宠物饮水器 一种为宠物提供饮用水的设备，是本实用新型专利的名称。
  - 宠物喂食器 — [product] aliases=喂食器 一种用于自动或半自动喂养宠物的设备外观设计
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 储粮桶 — [product] 宠物储粮容器，合作品类之一
  - 外观设计专利 — [concept] 专利类型，指对产品外观设计授予的专利权
  - 水泵 — [concept] 用于输送液体的机械设备
  - 专利号 — [concept] 专利的唯一编号标识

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
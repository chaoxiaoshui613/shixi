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

Document: C04不锈钢与C019素洁净污分离饮水机对比分析.xlsx [part 2]

Known glossary terms (extract relations ONLY between these):
  - C04不锈钢饮水机 — [product] 一款不锈钢材质的饮水机产品型号
  - C019素洁净污分离饮水机 — [product] 一款具备净污分离功能的饮水机产品型号
  - 无刷直流电机 — [concept] 一种采用无刷直流技术的电机
  - 减震结构 — [concept] 用于减少震动的结构设计
  - 外卷边工艺 — [concept] 不锈钢桶桶身的一种卷边工艺
  - 内卷边工艺 — [concept] 不锈钢桶桶身的一种卷边工艺，行业首创
  - 活性炭+PP棉复合滤芯 — [product] 由活性炭和PP棉组合而成的复合滤芯
  - 余氯去除率 — [concept] 衡量去除余氯效果的指标
  - 滤材配比 — [concept] 滤材的配比方案
  - 流道设计 — [concept] 水流通道的设计
  - 净污分离 — [concept] 将净水和污水进行物理隔离的设计概念
  - 单水箱循环 — [concept] 采用单一水箱进行循环的设计
  - 污水箱 — [concept] 用于存放污水的箱体
  - 净水箱 — [concept] 用于存放净水的箱体
  - 物理结构过滤 — [concept] 通过物理结构实现过滤的方式
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 水泵 — [concept] 用于输送液体的机械设备
  - 滤芯 — [concept] 饮水机等设备中用于过滤的耗材部件

---BEGIN DOCUMENT---
（文档开头）
上文：-35dB 
≤26dB 
联合开发水泵 
滤芯依赖 
依赖滤芯耗材，2-4周更换，月均成本50-100元 
0滤芯设计，物理结构过滤 
消除滤芯寿命不可控痛点
表格1：
列包括：C04不锈钢饮水机。
C04不锈钢饮水机为对比维度；第2列为行业常见方案；第3列为我司方案；第4列为差异说明。
C04不锈钢饮水机为水泵噪音；第2列为30-35dB（主流区间28.5-33.2dB）；第3列为≤25dB；第4列为与泵厂联合开发，无刷直流电机+减震结构，低于行业主流10dB。
C04不锈钢饮水机为水泵寿命；第2列为标称2000-5000h，实测多3-6个月故障（约2000h）；第3列为≥100000h，良率95%；第4列为行业标称虚标严重，我司联合泵厂定制开发，实测寿命翻倍。
C04不锈钢饮水机为工艺创新；第2列为不锈钢桶桶身使用外卷边工艺；第3列为不锈钢桶桶身使用内卷边工艺；第4列为为了外观更美观，行业首创内卷边工艺。
C04不锈钢饮水机为滤芯过滤效果；第2列为活性炭+PP棉复合滤芯，余氯去除率初始约80%，2周后衰减至50%以下；第3列为余氯去除率≥90%，3-4周衰减≤10%；第4列为优化滤材配比与流道设计，延长有效过滤周期。
C04不锈钢饮水机为C019素洁净污分离饮水机。
C04不锈钢饮水机为对比维度；第2列为行业常见方案；第3列为我司方案；第4列为差异说明。
C04不锈钢饮水机为净污分离；第2列为单水箱循环，宠物饮用后回流水与净水混合，毛发/残渣反复循环；第3列为污水箱与净水箱物理分离，互不串流；第4列为行业通病是回流水污染净水，我司彻底隔离。
C04不锈钢饮水机为水泵噪音；第2列为30-35dB；第3列为≤26dB；第4列为联合开发水泵。
C04不锈钢饮水机为滤芯依赖；第2列为依赖滤芯耗材，2-4周更换，月均成本50-100元；第3列为0滤芯设计，物理结构过滤；第4列为消除滤芯寿命不可控痛点。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
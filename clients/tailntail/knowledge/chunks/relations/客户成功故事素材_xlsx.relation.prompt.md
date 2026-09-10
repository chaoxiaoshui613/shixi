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

Document: 客户成功故事素材.xlsx

Known glossary terms (extract relations ONLY between these):
  - 净污分离 — [concept] 将净水和污水进行物理隔离的设计概念
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 水泵 — [concept] 用于输送液体的机械设备
  - 包销 — [concept] 一种销售模式，由一方承担全部销售责任
  - 分销 — [concept] 将产品通过多个渠道进行销售的方式
  - 滤芯 — [product] 饮水机中用于过滤的耗材部件
  - 水路结构 — [concept] 饮水机内部水流通道的设计结构
  - 真空负压 — [concept] 容器内气压低于外界气压的状态
  - 一键泄压开盖设计 — [concept] 通过按钮一键释放压力并打开盖子的设计
  - 抽真空 — [concept] 将容器内空气抽出形成真空的过程
  - 物理隔离 — [concept] 通过物理方式将不同物质分隔开
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104

---BEGIN DOCUMENT---
（文档开头）
表格：序号 
客户痛点 
解决方案 
量化成果 
客户1 
1、渠道管控混乱，多个分销，价格不可控
2、水泵不良率高和水泵寿命虚标
1、支持包销，一个品最多提供给三家进行分销
2、结合痛点和经验，与泵厂联合开发水泵 
1、价格可控，0市场恶意竞争行为
2、水泵良率95%，寿命100000h以上 
客户2 
1、循环式饮水机，固定耗材滤芯，滤芯寿命和可靠性不可控
2、净污分离外观臃肿，净污分离不切合实际 
1、取消滤芯耗材，使用物理结构达到过滤作用
2、重新设计水路结构，实现净污物理隔离，同时优化外观 
1、0滤芯设计
2、净水和污水完全分离
3、外观受到市场认可（国内平台总榜第1，单品前5） 
客户3 
1、真空负压导致开盖困难，需用力撬开
2、操作不便捷，从放到开始抽真空，需要3个动作 
1、一键泄压开盖设计，按按钮自动破真空
2、合盖即自动触发抽真空，零额外操作 
1、一键开盖
2、合盖自动抽真空
表格1：
列包括：序号、客户痛点、解决方案、量化成果。
序号为客户1；客户痛点为1、渠道管控混乱，多个分销，价格不可控
2、水泵不良率高和水泵寿命虚标；解决方案为1、支持包销，一个品最多提供给三家进行分销
2、结合痛点和经验，与泵厂联合开发水泵；量化成果为1、价格可控，0市场恶意竞争行为
2、水泵良率95%，寿命100000h以上。
序号为客户2；客户痛点为1、循环式饮水机，固定耗材滤芯，滤芯寿命和可靠性不可控
2、净污分离外观臃肿，净污分离不切合实际；解决方案为1、取消滤芯耗材，使用物理结构达到过滤作用
2、重新设计水路结构，实现净污物理隔离，同时优化外观；量化成果为1、0滤芯设计
2、净水和污水完全分离
3、外观受到市场认可（国内平台总榜第1，单品前5）。
序号为客户3；客户痛点为1、真空负压导致开盖困难，需用力撬开
2、操作不便捷，从放到开始抽真空，需要3个动作；解决方案为1、一键泄压开盖设计，按按钮自动破真空
2、合盖即自动触发抽真空，零额外操作；量化成果为1、一键开盖
2、合盖自动抽真空。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
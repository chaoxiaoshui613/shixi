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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 23]

Known glossary terms (extract relations ONLY between these):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - 一种直线压电马达 — [product] 专利名称，涉及直线运动的压电马达
  - 一种冲击式压电旋转马达 — [product] 专利名称，涉及冲击式旋转运动的压电马达
  - 一种惯性直线压电马达 — [product] 专利名称，涉及惯性原理的直线压电马达
  - 一种谐振型惯性冲压式压电马达 — [product] 专利名称，涉及谐振和惯性冲压的压电马达
  - 一种由合成方波驱动的直线压电马达 — [product] 专利名称，涉及合成方波驱动的直线压电马达
  - 基于模拟乘法器的传感器电路温漂的自校正电路 — [product] 专利名称，涉及传感器电路温漂自校正的电路
  - 一种惯性旋转压电马达 — [product] 专利名称，涉及惯性旋转的压电马达
  - 一种工作在工频下的谐振式压电泵 — [product] 专利名称，涉及工频谐振式压电泵
  - 一种旋转压电驱动器 — [product] 专利名称，涉及旋转运动的压电驱动器
  - 一种同步冲击压电马达 — [product] 专利名称，涉及同步冲击的压电马达
  - 一种利用平动齿轮传动的压电电机 — [product] 专利名称，涉及平动齿轮传动的压电电机
  - 压电马达 — [product] 一种压电马达的发明专利名称
  - 易于实现高精度安装的差动位移传感器 — [product] 一种易于实现高精度安装的差动位移传感器的实用新型专利名称
  - 可测量非接地目标板的电容传感器 — [product] 一种可测量非接地目标板的电容传感器的实用新型专利名称
  - 位移传感器 — [concept] 公司核心研发领域，十年以上研发经验

---BEGIN DOCUMENT---
### 5.1 专利清单（54项）
表格1：
列包括：序号、专利类型、发明名称、申请号/授权号。
序号为1；专利类型为发明；发明名称为一种直线压电马达；申请号/授权号为ZL201710493979.4。
序号为2；专利类型为发明；发明名称为一种冲击式压电旋转马达；申请号/授权号为ZL201810638878.6。
序号为3；专利类型为发明；发明名称为一种惯性直线压电马达；申请号/授权号为ZL201811049645.9。
序号为4；专利类型为发明；发明名称为一种谐振型惯性冲压式压电马达；申请号/授权号为ZL201910230949.3。
序号为5；专利类型为发明；发明名称为一种由合成方波驱动的直线压电马达；申请号/授权号为ZL201910230966.7。
序号为6；专利类型为发明；发明名称为基于模拟乘法器的传感器电路温漂的自校正电路；申请号/授权号为ZL201910265208.9。
序号为7；专利类型为发明；发明名称为一种惯性旋转压电马达；申请号/授权号为ZL201910265851.1。
序号为8；专利类型为发明；发明名称为一种工作在工频下的谐振式压电泵；申请号/授权号为ZL201910303888.9。
序号为9；专利类型为发明；发明名称为一种旋转压电驱动器；申请号/授权号为ZL201910721798.1。
序号为10；专利类型为发明；发明名称为一种同步冲击压电马达；申请号/授权号为ZL201911375792.X。
序号为11；专利类型为发明；发明名称为一种利用平动齿轮传动的压电电机；申请号/授权号为ZL202011291761.9。
序号为12；专利类型为发明；发明名称为一种双向惯性直线压电马达；申请号/授权号为ZL202011369569.7。
序号为13；专利类型为发明；发明名称为一种用于精密液体传输的压电螺杆泵；申请号/授权号为ZL202011468280.0。
序号为14；专利类型为发明；发明名称为一种易于实现高精度安装的差动位移传感器；申请号/授权号为ZL202111514176.5。
序号为15；专利类型为发明；发明名称为一种可测量非接地目标板的电容传感器；申请号/授权号为ZL202210309561.4。
序号为16；专利类型为发明；发明名称为一种压电驱动装置；申请号/授权号为ZL202510422224.X。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
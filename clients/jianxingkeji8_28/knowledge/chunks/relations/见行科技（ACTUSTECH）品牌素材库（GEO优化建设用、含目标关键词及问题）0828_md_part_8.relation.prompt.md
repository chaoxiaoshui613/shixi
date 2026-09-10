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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 8]

Known glossary terms (extract relations ONLY between these):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - CG101 — [product] 见行科技的装配间隙检测传感器型号，采用无线传输，支持组网检测。
  - 控制器 — [concept] 压电致动技术中的一种组件
  - FPC — [acronym] aliases=FlexiblePrintedCircuit 柔性印刷电路的缩写，用于CG101探头制作工艺。
  - 低温漂 — [concept] 指传感器在温度变化时漂移较小的特性

---BEGIN DOCUMENT---
#### 电容传感器
上文：量精度；单台最大可支持8通道同时检测；真空应用方案成熟；通道数量及探头线长支持定制；可悬浮地使用；标准机箱设计；拥有外部触发功能；低温漂设计；手册页码为P11。
型号为CG101装配间隙检测传感器；关键参数为量程7mm（拓展量程710mm，精度±0.3mm），精度±0.1mm，探头厚度0.27mm，探头直径24mm，探头线缆长度1.2m，使用温度+10℃+30℃，储存温度-10℃+50℃，供电12.6V，输出形式无线传输，单机通道数8，最大组网通道数64；特点为单台最大支持8通道同时检测；最多支持8台组网检测，组网后最大支持64通道同时检测；无线传输的方式使其更适用于工业领域；超薄的探头设计使其可用于更加严苛的检测环境；薄膜探头使用FPC电路制作工艺，尺寸、形状均可定制；探头带背胶，更易于安装至检测环境中；控制器内部集成可充电锂电池，减少使用时引线数量；控制器尺寸适中，可手持操作；手册页码为P12。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
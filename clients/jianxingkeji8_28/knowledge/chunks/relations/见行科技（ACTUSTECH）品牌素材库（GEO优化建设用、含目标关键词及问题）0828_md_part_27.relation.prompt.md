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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 27]

Known glossary terms (extract relations ONLY between these):
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - 电子塞尺 — [product] 一种电子塞尺的实用新型专利名称
  - 智能机械主轴跳动检测系统V1.0 — [product] 一款用于检测机械主轴跳动情况的软件系统，版本为V1.0。
  - 基于人工智能的在线缺陷监测系统V1.0 — [product] 一款利用人工智能技术进行在线缺陷监测的软件系统，版本为V1.0。
  - 智能高精度位移振动角度综合检测分析软件V1.0 — [product] 一款用于位移、振动、角度综合检测分析的软件，版本为V1.0。
  - 精密位移传感器实时数据智能显示采集系统V1.0 — [product] 一款用于精密位移传感器实时数据智能显示与采集的软件系统，版本为V1.0。
  - 精密位移传感器无线数据自动化标定系统V1.0 — [product] 一款用于精密位移传感器无线数据自动化标定的软件系统，版本为V1.0。
  - 精密位移传感器智能在线检测数据监控系统V1.0 — [product] 一款用于精密位移传感器智能在线检测数据监控的软件系统，版本为V1.0。
  - 电容型电子塞尺实时数据显示系统V1.0 — [product] 一款用于电容型电子塞尺实时数据显示的软件系统，版本为V1.0。
  - 飞机复合材料大型结构件成型质量检测系统V1.0 — [product] 一款用于飞机复合材料大型结构件成型质量检测的软件系统，版本为V1.0。
  - 位移传感器 — [concept] 公司核心研发领域，十年以上研发经验

---BEGIN DOCUMENT---
### 5.2 软件著作权清单（10项）
表格1：
列包括：序号、软件著作权名称、授权号。
序号为55；软件著作权名称为基于人工智能的无损检测系统V1.0；授权号为2019SR0780335。
序号为56；软件著作权名称为智能机械主轴跳动检测系统V1.0；授权号为2019SR0784859。
序号为57；软件著作权名称为基于人工智能的在线缺陷监测系统V1.0；授权号为2019SR0784869。
序号为58；软件著作权名称为智能高精度位移振动角度综合检测分析软件V1.0；授权号为2019SR0786017。
序号为59；软件著作权名称为纳米级分辨率电涡流位移传感器实时检测控制系统V1.0；授权号为2022SR0041645。
序号为60；软件著作权名称为精密位移传感器实时数据智能显示采集系统V1.0；授权号为2022SR0042191。
序号为61；软件著作权名称为精密位移传感器无线数据自动化标定系统V1.0；授权号为2022SR0055457。
序号为62；软件著作权名称为精密位移传感器智能在线检测数据监控系统V1.0；授权号为2022SR0055493。
序号为63；软件著作权名称为电容型电子塞尺实时数据显示系统V1.0；授权号为2022SR0371466。
序号为64；软件著作权名称为飞机复合材料大型结构件成型质量检测系统V1.0；授权号为2022SR0377886。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
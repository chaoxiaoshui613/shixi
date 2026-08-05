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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 13]

Known glossary terms (extract relations ONLY between these):
  - 电涡流位移传感 — [concept] 利用电涡流效应测量导体位移的技术，用于精密定位。
  - 分辨率 — [concept] 在测量或定位系统中，系统能够最小可检测或可控制的变化量，此处指标为0.02nm。
  - 电子塞尺 — [product] 数字显示或电子化处理的间隙/厚度测量工具，比传统机械塞尺读数更精确、方便。
  - 软件著作权 — [concept] 即计算机软件著作权，指软件开发者对其软件作品享有的知识产权权利，通常需登记并获得授权号。
  - 无损检测 — [concept] 在不破坏被测对象的前提下，通过物理方法检测其内部缺陷或性能的技术。
  - 主轴跳动 — [concept] 主旋转轴旋转时轴心线的径向偏移量，是评价机床主轴精度的重要指标。
  - 在线缺陷监测 — [concept] 在生产线或设备运行过程中实时监测并识别产品/装置缺陷的技术，通常结合机器视觉与AI。
  - 电涡流位移传感器 — [concept] 利用电涡流效应测量导体目标位移的非接触式传感器，常用于高精度位置和振动检测。
  - 纳米级分辨率 — [concept] 指传感器能够分辨的最小位移达到纳米量级（1纳米=10^-9米），用于描述极高精度的测量能力。
  - 电容型电子塞尺 — [concept] 基于电容原理的电子间隙测量工具，可精确测量薄间隙或厚度尺寸。
  - 飞机复合材料大型结构件成型质量检测 — [concept] 针对飞机大型复合材料结构件在成型过程中的质量检测技术，用于保证航空部件的安全可靠。
  - 位移传感器 — [concept] 用于测量物体位置变化或位移量的传感器，是精密定位系统的核心反馈元件。
  - 纳米级 — [concept] 尺寸或分辨率在纳米（10⁻⁹米）量级，代表超高精度水平。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 实时数据显示系统 — [term] 自动从事实抽取创建（作为目标）: 电容型电子塞尺 → supports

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
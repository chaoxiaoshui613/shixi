You are a security domain fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples).

Use these predicate types:
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎

Rules:
1. subject MUST exactly match a term from the provided list — do not modify, combine, or invent terms
2. object can be a glossary term OR a short free-text description (max 30 chars)
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. Only extract facts with clear supporting text — don't invent
6. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive"}
]}

---

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 13]

Known glossary terms (reference these as subjects):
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

Extract fact cards. Return ONLY valid JSON per the schema.
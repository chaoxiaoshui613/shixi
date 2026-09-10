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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 38]

Known glossary terms (extract relations ONLY between these):
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - C202 — [product] 见行科技的一款高精度传感器型号，支持最多8通道检测，具有nm级测量精度。
  - CG101 — [product] 见行科技的装配间隙检测传感器型号，采用无线传输，支持组网检测。
  - 电涡流位移传感器 — [concept] aliases=电涡流传感器 一种利用电涡流原理测量位移的传感器，是公司产品之一。
  - E202通用型 — [product] aliases=E202 见行科技的一款产品，与LAMOST项目相关，用于差动配置。
  - E281多通道 — [product] aliases=E281 见行科技的一款电涡流传感器型号，支持多通道组网
  - LEB-Z-26.HL — [product] 见行科技的一款大负载单轴Z向电机型号，行程26mm，集成驱动与通信模块。
  - PJ101 — [product] 纳米柔性铰链位移台的一个型号，单轴X运动，具有高精度闭环控制。
  - PJ105 — [product] 纳米柔性铰链位移台的长行程版本型号，单轴X运动。
  - PJ12015 — [product] 纳米柔性铰链位移台的紧凑型高动态单轴压电位移台型号。
  - PJ12015-S — [product] 纳米柔性铰链位移台的微型单轴压电位移台型号，适合狭小空间应用。
  - PJ3118 — [product] 紧凑型中空XY压电位移台型号
  - PJ511-3 — [product] 三轴并联中空结构压电平台型号
  - PJ721 — [product] 产品型号，GEO重点产品关联之一
  - 压电促动器PZ系列 — [product] aliases=PZ系列 压电直驱技术的代表产品系列
  - FSO — [acronym] aliases=FullScaleOutput,满量程输出 满量程输出的缩写，用于描述传感器精度指标。
  - 闭环分辨率 — [concept] 闭环控制下的最小分辨能力
  - 空载谐振频率 — [concept] 无负载时的谐振频率
  - PA101-X压电螺钉 — [product] aliases=PA101-13,PA101-26,PA101-8 压电螺钉促动器系列
  - PL121-40 — [product] aliases=PL121 一种压电惯性位移台型号，行程40mm，闭环最小步距5nm。
  - PL151系列 — [product] 一系列压电惯性位移台型号，行程可选16/36/50mm。
  - 旋转平台 — [concept] aliases=旋转台 一种用于旋转定位的平台类别。
  - 压电促动器 — [concept] 适配PE301控制器的促动器类型，包括PZ系列
  - 压电螺钉 — [concept] 适配PE201控制器的螺钉类型，包括PA系列
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - 扫描台 — [concept] 一种用于扫描或定位的平台设备
  - 最大行程 — [concept] 执行器或平台可移动的最大距离参数
  - PL151-50 — [product] 见行科技的一款长行程台产品型号
  - PA101-26 — [product] 见行科技的压电螺钉产品型号
  - 最大速度 — [concept] 旋转台等设备能达到的最高速度参数
  - PR210-42 — [product] 见行科技的超声转台产品型号
  - 最小步距 — [concept] 执行器能实现的最小位移步进参数
  - 传感器最高分辨率 — [concept] 传感器能分辨的最小信号变化参数
  - 多通道最大通道数 — [concept] 设备支持的最大通道数量参数
  - 最小孔径变化量 — [concept] 光闸等设备的最小孔径调节参数
  - PRI150 — [product] 见行科技的电动光闸产品型号
  - 最高传感器带宽 — [concept] 传感器能处理的最高频率范围参数
  - 最大推力 — [concept] 促动器能产生的最大推力参数
  - PR210 — [product] 见行科技的一款代表产品型号
  - 低温漂 — [concept] 指传感器在温度变化时漂移较小的特性

---BEGIN DOCUMENT---
## 十、关键性能参数锚点
表格1：
列包括：参数类别、典型值、对应产品。
参数类别为最高闭环分辨率；典型值为0.4 nm；对应产品为PJ721（物镜扫描台）。
参数类别为最佳线性度；典型值为0.02% FS；对应产品为PJ101, PJ105, PJ511-3 (X/Y), PJ3118。
参数类别为最低温漂（传感器）；典型值为±20 ppm/℃；对应产品为C202电容传感器。
参数类别为最高空载谐振频率；典型值为4000 Hz；对应产品为PJ12015-S。
参数类别为最大阻滞力；典型值为850 N；对应产品为PZ系列压电促动器。
参数类别为最大负载（位移台）；典型值为20 kg；对应产品为LEB-Z-26.HL。
参数类别为最大行程（长行程台）；典型值为±25mm（总行程50mm）；对应产品为PL151-50。
参数类别为最大行程（压电螺钉）；典型值为26 mm；对应产品为PA101-26。
参数类别为最大速度（旋转台）；典型值为540°/s；对应产品为PR210-42超声转台。
参数类别为最小步距（长行程）；典型值为5 nm；对应产品为PL121-40, PL151系列。
参数类别为传感器最高分辨率（电容）；典型值为10Hz：0.00015% FSO / 1kHz：0.001% FSO / 8kHz：0.003% FSO；对应产品为C202。
参数类别为多通道最大通道数；典型值为64通道（组网）；对应产品为CG101。
参数类别为最小孔径变化量；典型值为1 μm；对应产品为PRI150电动光闸。
参数类别为最高传感器带宽；典型值为10 kHz；对应产品为E202/E281电涡流传感器。
参数类别为最大推力（促动器）；典型值为850 N（阻滞力）；对应产品为PZ系列。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
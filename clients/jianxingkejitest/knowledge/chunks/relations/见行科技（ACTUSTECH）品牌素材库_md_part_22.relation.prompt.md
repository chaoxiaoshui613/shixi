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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 22]

Known glossary terms (extract relations ONLY between these):
  - 分辨率 — [concept] 在测量或定位系统中，系统能够最小可检测或可控制的变化量，此处指标为0.02nm。
  - 真空兼容 — [concept] 设备可在真空环境中正常工作而不放气、不损坏，适用于半导体工艺和表面分析等真空场景。
  - 闭环分辨率 — [concept] 在闭环控制系统中，位置反馈所能分辨的最小位移量，是衡量运动系统精度的关键指标。
  - 亚纳米分辨率 — [concept] 指分辨率小于1纳米（如0.5nm、0.4nm）的位移测量与定位能力，是超精密运动控制的关键指标。
  - 电涡流传感器 — [concept] 利用金属导体在交变磁场中产生的涡流效应来测量位移或位置的非接触式传感器，具有高灵敏度和纳米级分辨率。
  - 位移台 — [concept] 用于承载物体并产生精确直线移动或旋转运动的机械平台，是精密运动系统的常用组件。
  - 压电位移台 — [concept] 利用压电陶瓷的逆压电效应驱动的高精度位移平台，可实现亚纳米级步进运动。
  - 六足 — [concept] 一种基于并联机构的六自由度运动平台，由六个可伸缩支腿支撑，具有高刚度和高负载能力，常简称为六足。
  - 重复精度 — [concept] 多次重复到达同一目标位置时结果的一致程度，常用±值或3σ表示，是精密运动系统的关键指标。
  - ID芯片 — [concept] 集成在位移台中的身份/校准信息芯片，可存储型号、序列号、校准参数等数据，便于追溯和配置。
  - 压电直线台 — [concept] 采用压电驱动实现直线运动的精密定位平台。
  - 旋转台 — [concept] 提供精密旋转运动的定位平台，通常与直线位移台组合使用。
  - 压电台 — [concept] 以压电陶瓷为驱动元件的精密定位台，可控制样品或工具进行亚微米/纳米级移动。
  - 闭环线性度 — [concept] 在闭环反馈控制下，实际位移与理想线性位移之间的最大偏差，是衡量定位精度的核心指标。
  - 开环分辨率 — [concept] 在无反馈控制条件下系统指令可分辨的最小位移量，用于描述压电平台的开环最小步进能力。
  - 行程 — [concept] 运动部件在指定方向上的最大移动距离或转角范围，如100mm或60°。
  - AFM — [acronym] 原子力显微镜（Atomic Force Microscope），通过微探针扫描样品表面获取纳米级形貌，依赖高精度压电平台。
  - 线性度 — [concept] 传感器实际输入输出特性与理想直线的偏离程度，以百分比表示，0.015%代表较好的线性性能。
  - 超低温 — [concept] 指低于1 K的极低温度环境，在物理实验中常用mK量级温区来研究量子现象。
  - PJ系列 — [product] 见行科技（ACTUSTECH）的压电运动控制产品系列，用于满足低温、超真空等极端环境下的纳米级定位需求。
  - 压电产品 — [concept] 基于压电材料制成的执行器、马达或传感器等器件，广泛用于高精度微位移控制。
  - 闭环 — [concept] 通过传感器将输出位置实时反馈给控制器并持续校正的控制方式，能显著提高重复精度和稳定性。
  - 压电平台 — [concept] 利用压电陶瓷的逆压电效应驱动实现微小位移的高精度运动台，常用于半导体检测、原子力显微镜等场景。
  - 纳米级压电平台 — [concept] 可在纳米量级实现高精度定位的压电驱动平台，是超精密加工、检测与显微成像的核心部件。
  - 定位精度 — [concept] 运动平台实际到达位置与目标位置之间的偏差程度，是精密定位设备的重要性能指标。
  - 开环 — [concept] 没有反馈校正的控制方式，按设定信号直接驱动，精度受压电迟滞、蠕变等影响。
  - 低温压电 — [concept] 用于低温和超低温环境中的压电驱动装置，需要在极低温下仍保持稳定的位移输出和可靠性。
  - 半导体检测 — [concept] 对晶圆、芯片等半导体器件进行缺陷、尺寸和表面质量检测的环节，需要纳米级定位与扫描平台。
  - SEM/FIB — [acronym] 扫描电子显微镜与聚焦离子束联用设备，可进行纳米级成像、加工和样品制备，常与纳米操作机配合。
  - PECVD — [acronym] 等离子体增强化学气相沉积，一种借助等离子体在较低温度下沉积薄膜的半导体及真空镀膜工艺。
  - 光谱仪 — [concept] 测量光波长、强度或偏振分布的仪器，常与精密运动控制台组合用于光学和材料分析。
  - 运动控制 — [concept] 对机械运动的位置、速度、加速度进行精确控制的技术，是精密运动平台的核心系统。
  - 纳米操作机 — [concept] 在扫描电镜等设备内对微观物体进行操纵、定位和测量的纳米级机械臂系统。
  - 偏摆台 — [concept] 可实现小角度倾斜和偏转的高精度运动台，用于光束指向、样品姿态校正等应用。
  - 六轴并联 — [concept] 采用并联机构的六自由度运动平台，具有高刚度、高负载和高精度特点，常用于精密对准和微装配。
  - 跨尺度 — [concept] 在同一套设备中兼顾纳米级分辨率和较大行程范围的能力，例如12-80mm跨尺度定位。
  - S系列 — [product] 竞品对比中出现的压电平台产品系列，与见行科技的PJ系列进行参数对标。
  - NF系列 — [product] 竞品对比中出现的压电平台产品系列，与见行科技的PJ系列进行参数对标。
  - YZL-17 — [product] 见行科技的一款压电直线台型号，文中与竞品型号PL121进行对比。
  - PL121 — [product] 竞品M-Nanox的一款压电直线台型号，与见行科技的YZL-17进行对标。
  - 纳米级 — [concept] 尺寸或分辨率在纳米（10⁻⁹米）量级，代表超高精度水平。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。
  - 线性度0.02% — [term] 自动从事实抽取创建（作为目标）: pj714/pj721 → has_capability
  - 亚纳米分辨率0.5nm — [term] 自动从事实抽取创建（作为目标）: 纳米级压电平台 → has_capability
  - 半导体、光学、材料 — [term] 自动从事实抽取创建（作为目标）: 六轴并联 → used_in
  - 闭环分辨率0.2nm — [term] 自动从事实抽取创建（作为目标）: s系列 → has_capability
  - 半导体、真空、低温 — [term] 自动从事实抽取创建（作为目标）: pecvd → used_in
  - 半导体检测、sem/fib — [term] 自动从事实抽取创建（作为目标）: 纳米操作机 → used_in
  - 闭环线性度0.02% — [term] 自动从事实抽取创建（作为目标）: yzl-17 → has_capability
  - 12-80mm跨尺度 — [term] 自动从事实抽取创建（作为目标）: pl121 → has_capability

---BEGIN DOCUMENT---
## 九、竞品信息完整对比表（21家国内外竞品）
上文：较弱，侧重半导体集成方案；核心对标见行产品为VLS200 ↔ 见行；核心参数差距为见行优势：压电位移台更专精、线性度0.02%；采购/合作优势为半导体设备渠道。
竞品公司为汉诺精密；地区为中国；对标产品为纳米级压电平台（定制）；核心精度/优势为亚纳米分辨率0.5nm，±3nm定位精度，ID芯片，真空兼容；主要应用行业为半导体检测、AFM；市场定位为国产纳米级压电平台领航者；价格梯队为中；核心竞争劣势为2022年才推出压电产品，产品线窄；核心对标见行产品为纳米压电平台 ↔ PJ系列；核心参数差距为见行优势：产品线更完整、品牌积累更长；采购/合作优势为定制化可参考。
竞品公司为卓立汉光；地区为中国；对标产品为压电台、扫描台、六轴并联、低温压电；核心精度/优势为闭环分辨率0.2nm，光谱仪+运动控制综合方案；主要应用行业为半导体、光学、材料；市场定位为光学精密运动综合供应商；价格梯队为中；核心竞争劣势为闭环线性度未突出0.02%，无ID芯片；核心对标见行产品为S系列 ↔ PJ系列；核心参数差距为见行优势：线性度0.02%、ID芯片、电涡流传感器；采购/合作优势为光学市场渠道。
竞品公司为卓聚科技；地区为中国；对标产品为压电直线/旋转台、超低温系列、PECVD；核心精度/优势为超低温-269℃兼容，旋转台360°行程；主要应用行业为半导体、真空、低温；市场定位为真空/低温压电+镀膜综合供应商；价格梯队为中；核心竞争劣势为压电台精度一般（20nm），无电容/电涡流传感器；核心对标见行产品为NF系列 ↔ PJ系列；核心参数差距为见行优势：精度远高于20nm；采购/合作优势为设备整体方案可互补。
竞品公司为M-Nanox；地区为苏州；对标产品为压电直线台、纳米操作机、偏摆台、六足；核心精度/优势为开环分辨率0.4nm，12-80mm跨尺度，SEM用4×3操作机；主要应用行业为半导体检测、SEM/FIB；市场定位为SEM纳米操作/跨尺度定位新锐；价格梯队为中；核心竞争劣势为品牌非常新，重复定位±100nm较粗糙；核心对标见行产品为YZL-17 ↔ PL121；核心参数差距为见行优势：闭环线性度0.02%、重复精度更高；采购/合作优势为SEM纳米操作新市场。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
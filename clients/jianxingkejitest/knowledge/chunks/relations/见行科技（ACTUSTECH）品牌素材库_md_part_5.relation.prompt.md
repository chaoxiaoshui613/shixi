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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 5]

Known glossary terms (extract relations ONLY between these):
  - 线性促动器 — [concept] 将电机旋转运动转换为直线运动的精密执行器。
  - 分辨率 — [concept] 在测量或定位系统中，系统能够最小可检测或可控制的变化量，此处指标为0.02nm。
  - 真空兼容 — [concept] 设备可在真空环境中正常工作而不放气、不损坏，适用于半导体工艺和表面分析等真空场景。
  - GEO核心 — [product] 见行科技表示高精度平台的核心型号标识，常见于位移台和促动器的型号后缀，代表更高的测量与控制精度。
  - 纳米柔性铰链位移台 — [concept] 一种采用柔性铰链导向的纳米级精密运动平台，依靠材料弹性变形实现高精度位移。
  - 柔性铰链 — [concept] 依靠材料弹性变形来传递运动的精密机械结构，可导向和放大压电位移，避免摩擦和间隙。
  - 闭环行程 — [concept] 在闭环控制下系统能够达到的最大位移范围，通常比开环行程更准确。
  - 闭环分辨率 — [concept] 在闭环控制系统中，位置反馈所能分辨的最小位移量，是衡量运动系统精度的关键指标。
  - 线性误差 — [concept] 实际输出与理想线性关系之间的最大偏差，通常以满量程百分比表示。
  - 空载谐振频率 — [concept] 在无负载条件下机械结构的固有共振频率，该值越高，动态响应越快。
  - 直驱 — [concept] 执行器直接驱动负载，不经过传动机构，从而避免间隙和摩擦带来的误差。
  - 大通孔 — [concept] 运动平台中心有较大的贯穿孔，便于光学路径或线缆穿过，常见于显微和光学系统。
  - 物镜扫描台 — [concept] 专门用于驱动显微镜物镜做Z轴移动或扫描的精密位移台，便于对焦和三维成像。
  - 压电螺钉 — [concept] 采用压电元件驱动的微小螺钉推进机构，能够产生纳米级位移，是压电式六足平台的一种驱动方式。
  - 断电自锁 — [concept] 在断电后依靠机械摩擦或制动机构保持当前位移状态不发生移动的特性，用于安全保护。
  - 压电促动器 — [concept] 利用压电陶瓷的逆压电效应，将电压转换为微小机械位移的驱动器，可实现纳米级精度的位置调整。
  - 阻滞力 — [concept] 压电促动器在位移被完全约束时所能产生的最大推力，反映其载荷能力。
  - 刚度 — [concept] 结构抵抗弹性变形的能力，以单位变形所需的力表示，刚度越高抗干扰能力越强。
  - 尺蠖电机 — [concept] 一种利用压电陶瓷的蠕动式运动实现高精度直线位移的电机，具有亚纳米级步距和纳米级分辨率。
  - 亚纳米分辨率 — [concept] 指分辨率小于1纳米（如0.5nm、0.4nm）的位移测量与定位能力，是超精密运动控制的关键指标。
  - 位移台 — [concept] 用于承载物体并产生精确直线移动或旋转运动的机械平台，是精密运动系统的常用组件。
  - 促动器 — [concept] 将电信号转换成机械位移的执行元件，压电促动器具有纳米级分辨率和快速响应能力。
  - 谐振 — [concept] 系统在固有频率附近振幅急剧增大的现象；谐振频率决定运动平台能响应的最高动态频率。
  - 行程 — [concept] 运动部件在指定方向上的最大移动距离或转角范围，如100mm或60°。
  - 闭环 — [concept] 通过传感器将输出位置实时反馈给控制器并持续校正的控制方式，能显著提高重复精度和稳定性。
  - 开环 — [concept] 没有反馈校正的控制方式，按设定信号直接驱动，精度受压电迟滞、蠕变等影响。
  - PL200-6 — [product] 一种尺蠖电机型号，单足行程约为0.55毫米，在六足平台中可提供优于10纳米的分辨率。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。
  - FS — [acronym] 满量程（Full Scale）的缩写，表示测量上限；%FS/℃用于描述温度漂移相对于满量程的百分比。

---BEGIN DOCUMENT---
#### 纳米柔性铰链位移台
上文：z:2mrad；闭环分辨率为X/Y:1.5nm, θz:0.2μrad；线性误差为0.03%/0.1% FS；空载谐振频率为450Hz；特色为并联多轴，大通孔。
型号为PJ3015；运动轴为XY；闭环行程为150μm；闭环分辨率为1.5nm；线性误差为0.03% FS；空载谐振频率为450Hz；特色为两轴版本。
型号为PJ6024；运动轴为Z,Rx,Ry；闭环行程为Z:240μm, Rx/Ry:2mrad；闭环分辨率为Z:2nm, Rx/Ry:0.1μrad；线性误差为0.03% FS；空载谐振频率为110Hz(2.8kg负载)；特色为中空三轴偏振台，负载3.5kg。
型号为PJ511-3；运动轴为XYZ；闭环行程为X/Y:100μm, Z:10μm；闭环分辨率为X/Y:2nm, Z:0.8nm；线性误差为X/Y:0.02% FS, Z:0.15% FS；空载谐振频率为Z轴2200Hz；特色为三轴并联中空，Z轴高动态。
型号为PJ714（GEO核心）；运动轴为Z（物镜）；闭环行程为400μm；闭环分辨率为—；线性误差为—；空载谐振频率为—；特色为长行程物镜扫描台。
型号为PJ721（GEO核心）；运动轴为Z（物镜）；闭环行程为80μm；闭环分辨率为0.4nm；线性误差为0.03% FS；空载谐振频率为1000Hz；特色为高负载物镜台，负载600g。
#### 线性促动器
表格1：
列包括：型号、行程、最小步长、最大轴向负载、特点。
型号为PA101-X压电螺钉；行程为8/13/26mm；最小步长为20nm；最大轴向负载为50N；特点为断电自锁，真空兼容（10⁻⁵Pa），寿命≥10⁹步。
型号为PZ20x/21x压电促动器（GEO核心）；行程为20-105μm；最小步长为0.08-0.21nm；最大轴向负载为阻滞力850N；特点为直驱，刚度8-20N/μm。
型号为PL200-6尺蠖电机；行程为6mm；最小步长为1nm（开环）；最大轴向负载为驱动力50N，保持力100N；特点为亚纳米分辨率，两种控制模式。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
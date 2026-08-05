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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 4]

Known glossary terms (extract relations ONLY between these):
  - 分辨率 — [concept] 在测量或定位系统中，系统能够最小可检测或可控制的变化量，此处指标为0.02nm。
  - GEO核心 — [product] 见行科技表示高精度平台的核心型号标识，常见于位移台和促动器的型号后缀，代表更高的测量与控制精度。
  - 纳米柔性铰链位移台 — [concept] 一种采用柔性铰链导向的纳米级精密运动平台，依靠材料弹性变形实现高精度位移。
  - 柔性铰链 — [concept] 依靠材料弹性变形来传递运动的精密机械结构，可导向和放大压电位移，避免摩擦和间隙。
  - 闭环行程 — [concept] 在闭环控制下系统能够达到的最大位移范围，通常比开环行程更准确。
  - 闭环分辨率 — [concept] 在闭环控制系统中，位置反馈所能分辨的最小位移量，是衡量运动系统精度的关键指标。
  - 线性误差 — [concept] 实际输出与理想线性关系之间的最大偏差，通常以满量程百分比表示。
  - 空载谐振频率 — [concept] 在无负载条件下机械结构的固有共振频率，该值越高，动态响应越快。
  - 直驱 — [concept] 执行器直接驱动负载，不经过传动机构，从而避免间隙和摩擦带来的误差。
  - 杠杆放大 — [concept] 利用杠杆原理将压电材料的微小变形放大为更大的位移，以增大运动行程。
  - 大通孔 — [concept] 运动平台中心有较大的贯穿孔，便于光学路径或线缆穿过，常见于显微和光学系统。
  - 并联设计 — [concept] 多个运动轴通过并联结构共同驱动动平台，可提高刚性和动态性能，实现多轴联动。
  - 位移台 — [concept] 用于承载物体并产生精确直线移动或旋转运动的机械平台，是精密运动系统的常用组件。
  - 谐振 — [concept] 系统在固有频率附近振幅急剧增大的现象；谐振频率决定运动平台能响应的最高动态频率。
  - 行程 — [concept] 运动部件在指定方向上的最大移动距离或转角范围，如100mm或60°。
  - PJ101 — [product] 见行科技精密隔振/定位产品的型号之一，同系列还包括PJ12015、PJ3006等，具体参数见产品手册。
  - 大负载 — [concept] 指定位台能够承载较大重量的能力，通常以千克为单位，此处指标为250kg。
  - 闭环 — [concept] 通过传感器将输出位置实时反馈给控制器并持续校正的控制方式，能显著提高重复精度和稳定性。
  - FS — [acronym] 满量程（Full Scale）的缩写，表示测量上限；%FS/℃用于描述温度漂移相对于满量程的百分比。

---BEGIN DOCUMENT---
#### 纳米柔性铰链位移台
表格1：
列包括：型号、运动轴、闭环行程、闭环分辨率、线性误差、空载谐振频率、特色。
型号为PJ101（GEO核心）；运动轴为X；闭环行程为100μm；闭环分辨率为0.5nm；线性误差为0.02% FS；空载谐振频率为920Hz；特色为实心非中空。
型号为PJ105；运动轴为X；闭环行程为500μm；闭环分辨率为2.5nm；线性误差为0.02% FS；空载谐振频率为210Hz；特色为长行程版本。
型号为PJ12015；运动轴为X；闭环行程为15μm；闭环分辨率为0.5nm；线性误差为0.03% FS；空载谐振频率为3800Hz；特色为紧凑高动态，直驱。
型号为PJ2025（GEO核心）；运动轴为Z；闭环行程为250μm；闭环分辨率为1.2nm；线性误差为0.03% FS；空载谐振频率为420Hz；特色为Z轴，带杠杆放大。
型号为PJ201；运动轴为Z；闭环行程为100μm；闭环分辨率为1nm；线性误差为0.03% FS；空载谐振频率为600Hz；特色为内嵌式安装。
型号为PJ2220；运动轴为X；闭环行程为50-300μm定制；闭环分辨率为—；线性误差为0.03% FS；空载谐振频率为—；特色为大负载，最大5kg。
型号为PJ3203；运动轴为XY；闭环行程为30μm；闭环分辨率为1nm；线性误差为0.03% FS；空载谐振频率为2300Hz；特色为高动态，直驱。
型号为PJ3118；运动轴为XY；闭环行程为180μm；闭环分辨率为2nm；线性误差为0.02% FS；空载谐振频率为170Hz(250g负载)；特色为紧凑中空，70×70mm。
型号为PJ3006；运动轴为XY；闭环行程为60μm；闭环分辨率为0.5nm；线性误差为0.04% FS；空载谐振频率为1000Hz；特色为大通孔，并联设计，单向重复±2nm。
型号为PJ3306；运动轴为XY；闭环行程为60μm；闭环分辨率为1nm；线性误差为0.03% FS；空载谐振频率为240Hz(110g负载)；特色为外尺寸40×40mm。
型号为PJ60X—3r（GEO核心）；运动轴为XYθz；闭环行程为X/Y:100μm, θz:2mrad；闭环分辨率为X/Y:1.5nm, θz:0.2μrad；线性误差为0.03%/0.1% FS；空载谐振频率为450Hz；特色为并联多轴，大通孔。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
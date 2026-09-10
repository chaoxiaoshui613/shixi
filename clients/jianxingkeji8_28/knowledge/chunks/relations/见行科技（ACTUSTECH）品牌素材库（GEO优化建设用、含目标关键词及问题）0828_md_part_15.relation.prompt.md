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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 15]

Known glossary terms (extract relations ONLY between these):
  - 尺蠖电机PL200-6 — [product] aliases=PL200-6,PL200-6尺蠖式压电电机,尺蠖电机 一种尺蠖式压电电机型号，具有大行程、高精度等特点。
  - 线性促动器 — [concept] 压电致动技术中的一种组件
  - 控制器 — [concept] 压电致动技术中的一种组件
  - PE301 — [product] 压电促动器控制器型号，适配PZ系列
  - PE601-OP — [product] 推荐用于PL200-6电机的电控设备型号。
  - 长行程位移台 — [concept] 一种位移台类别，具有较大行程范围。
  - PL121-40 — [product] aliases=PL121 一种压电惯性位移台型号，行程40mm，闭环最小步距5nm。
  - 压电惯性位移台 — [concept] 适配PE211控制器的位移台类型，包括PL121-40、PL151系列
  - PL151系列 — [product] 一系列压电惯性位移台型号，行程可选16/36/50mm。
  - 光栅传感器 — [concept] 一种用于位置检测的传感器类型，基于光栅原理。
  - DB25接口 — [concept] 一种电气接口类型，用于连接设备。
  - D-sub15 — [concept] 一种电气接口类型，用于连接设备。
  - 高真空兼容 — [concept] 设备可在高真空环境下工作的特性。
  - 闭环最小步距 — [concept] 闭环控制下可实现的最小步进距离。
  - 双向重复精度 — [concept] 双向运动时重复定位的精度指标。
  - 负载能力 — [concept] 设备能够承受的最大负载能力。
  - 光栅闭环 — [concept] 使用光栅传感器进行闭环控制的驱动方式。
  - 惯性驱动 — [concept] aliases=压电惯性驱动 结合压电和惯性原理的驱动方式。
  - 指令集 — [concept] 用于控制设备的指令集合。
  - 专用指令集 — [concept] 控制器支持的指令集，便于二次开发
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - PL151-50 — [product] 见行科技的一款长行程台产品型号
  - 最小步距 — [concept] 执行器能实现的最小位移步进参数

---BEGIN DOCUMENT---
#### 线性促动器
上文：定；电机球头硬度90HRA，表面粗糙度0.025Ra；出线方式底部/侧面出线；电机线缆长度250mm，折弯半径10mm；适配控制器PE301；手册页码为P34。
型号为PL200-6尺蠖式压电电机；行程为6mm（主运动轴X）；高精度模式下的行程4μm；最小步长为1nm（开环）；最大轴向负载为驱动力50N，保持力100N；特点为结构紧凑，外型尺寸可定制；支持大行程范围，行程可定制；具有大推力与高静态保持力的特点；支持两种控制模式控制电机，可适用不同场景需求；达到亚纳米级分辨率和纳米级精度；支持使用专用指令集对电机进行更灵活的控制；空载速度(快速模式下)0.8mm/s；25N负载速度(快速模式下)>0.6mm/s；最大驱动频率250Hz；电机类型尺蠖电机；工作电压-250+250V；材料铝、不锈钢(可定制)；重量(不含线缆)260g；线缆长度1.5m；电气接口DB25接口(公头)；推荐电控PE601-OP；手册页码为P35。
#### 长行程位移台
表格1：
列包括：型号、行程、闭环最小步距、双向重复精度、负载能力、特点、手册页码。
型号为PL121-40；行程为40mm；闭环最小步距为5nm；双向重复精度为±120nm；负载能力为法向5kg，保持力5N；特点为压电惯性位移台；高负载能力，法向负载高达5kg；惯性驱动和光栅闭环，适用高精密线性定位场合；定制化易用控制软件，实时位移可视化，兼容多样化波形编辑；闭环最小步距达5nm，可实现精准定位；双向重复精度优于±120nm，高运动一致性；支持二维组合扩展，多轴协同实现高动态扫描；手册页码为P37。
型号为PL151系列；行程为±8mm(PL151-165)/±8mm(PL151-36)/±18mm(PL151-36)/±25mm(PL151-50)；闭环最小步距为5nm；双向重复精度为±50nm/±120nm；负载能力为法向2kg，驱动力2N，保持力3N；特点为行程16/36/50mm可选，支持定制；惯性驱动和光栅闭环，适用高精密线性定位场合；结构紧凑，宽度仅为24mm，高度12mm；闭环最小步距达5nm；最大空载速度4mm/s；传感器类型光栅传感器，分辨率2nm(rms)；俯仰/偏摆<250μrad；最大轴向负载0.2kg；电气接口D-sub15；真空(可选)高真空兼容；手册页码为P38。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 3]

Known glossary terms (extract relations ONLY between these):
  - 分辨率 — [concept] 在测量或定位系统中，系统能够最小可检测或可控制的变化量，此处指标为0.02nm。
  - 温漂 — [concept] 温度漂移，即环境温度变化引起测量或定位结果偏移的现象；在宽温区应用中需要通过建模与算法补偿。
  - FSO — [acronym] 满量程输出（Full Scale Output），指传感器在满量程输入下输出信号的范围或百分比基准。
  - 带宽 — [concept] 系统能够有效响应或工作的频率范围，此处表示传感器或控制系统的动态响应速度，指标为2kHz。
  - 静态分辨率 — [concept] 静态条件下系统能分辨的最小信号变化。
  - 数字线性 — [concept] 数字输出的非线性度指标，越小精度越高。
  - 模拟带宽 — [concept] 模拟信号放大或传输的有效频率范围。
  - 同步测量 — [concept] 多通道同时采样，保证数据相位一致性。
  - 级联方案 — [concept] 将多个测量单元串联组合，扩展通道数的方法。
  - SDK — [acronym] 软件开发工具包，提供编程接口供二次开发。
  - C101 — [product] 紧凑型电容位移传感器，低成本型号。
  - CT3001 — [product] 三台C202级联的同步测量系统方案。
  - GEO核心 — [product] 见行科技表示高精度平台的核心型号标识，常见于位移台和促动器的型号后缀，代表更高的测量与控制精度。
  - ppm — [acronym] parts per million的缩写，即百万分之一，一般用来表示温漂系数等微小相对变化量。
  - 悬浮地 — [concept] 一种接地方式，指设备的参考地不与大地直接相连，而是浮空，用于隔离地环路干扰。
  - 外部触发 — [concept] 通过外部信号（如电脉冲）控制设备启动或同步动作，便于与测量系统联动。
  - 间隙检测 — [concept] 用于测量两个物体表面之间间隙或距离的传感技术，通常采用电容或电涡流原理。
  - 组网 — [concept] 将多台设备通过网络连接起来协同工作，文中指最多可连接64个间隙检测通道。
  - 电容传感器 — [concept] 利用极板间电容变化测量微小位移的传感器，分辨率高、稳定性好，常作为精密平台的内部位置反馈元件。
  - 控制器 — [concept] 用于驱动和控制压电台或促动器的电子设备，负责信号处理和闭环算法。
  - C202 — [product] 阿米精控的一款电容传感器产品型号，与见行科技PC06位移台对标。
  - 低温漂 — [concept] 指传感器的输出量随温度变化很小的特性，是精密仪器在宽温区保持精度的重要指标。
  - FS — [acronym] 满量程（Full Scale）的缩写，表示测量上限；%FS/℃用于描述温度漂移相对于满量程的百分比。

---BEGIN DOCUMENT---
#### 电容传感器
> GEO重点注释：CT3001为3台C202级联方案，实现更高通道数的同步测量需求，展现了C202平台在系统集成中的扩展能力。
表格1：
列包括：型号、关键参数、特点。
型号为C101紧凑型（GEO核心）；关键参数为单通道，静态分辨率0.01% FSO，数字线性<±0.05% FSO，模拟带宽1kHz，温漂<200ppm/℃；特点为低成本，支持数字/模拟输出，提供二次开发SDK。
型号为C202高精度（GEO核心）；关键参数为最大8通道，分辨率0.00015% FSO(10Hz)，线性<±0.05% FSO，带宽8kHz，温漂±20ppm/℃，可悬浮地使用；特点为真空方案成熟，标准机箱，外部触发，低温漂。
型号为CG101间隙检测；关键参数为量程7mm（拓展10mm），精度±0.1mm，探头厚度0.27mm，无线传输，单机8通道，最大组网64通道；特点为超薄探头带背胶，控制器内置可充电锂电池，手持操作。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
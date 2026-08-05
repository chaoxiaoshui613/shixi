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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 2]

Known glossary terms (extract relations ONLY between these):
  - 控制精度 — [concept] 系统输出与目标值的偏差范围，如±0.2nm。
  - 分辨率 — [concept] 在测量或定位系统中，系统能够最小可检测或可控制的变化量，此处指标为0.02nm。
  - 温漂 — [concept] 温度漂移，即环境温度变化引起测量或定位结果偏移的现象；在宽温区应用中需要通过建模与算法补偿。
  - FSO — [acronym] 满量程输出（Full Scale Output），指传感器在满量程输入下输出信号的范围或百分比基准。
  - RMS — [acronym] 均方根值，常用来表征噪声或信号有效值。
  - 带宽 — [concept] 系统能够有效响应或工作的频率范围，此处表示传感器或控制系统的动态响应速度，指标为2kHz。
  - 差动测量 — [concept] 用多探头差分信号抵消共模干扰的测量方式。
  - 温度补偿模块 — [concept] 内置于传感器中，自动校正温度影响的模块。
  - ID芯片即插即用 — [concept] 传感器通过ID芯片自动识别参数，无需手动配置。
  - 真空兼容 — [concept] 设备可在真空环境中正常工作而不放气、不损坏，适用于半导体工艺和表面分析等真空场景。
  - 低噪声电路 — [concept] 采用特殊设计降低电子噪声的电路。
  - 模拟带宽 — [concept] 模拟信号放大或传输的有效频率范围。
  - 数字输出速率 — [concept] 数字信号的采样/输出速度，单位Sa/s。
  - E101 — [product] 一体式电涡流传感器型号，量程4mm。
  - E202 — [product] 通用型电涡流传感器，支持差分测量。
  - GEO核心 — [product] 见行科技表示高精度平台的核心型号标识，常见于位移台和促动器的型号后缀，代表更高的测量与控制精度。
  - 电涡流传感器 — [concept] 利用金属导体在交变磁场中产生的涡流效应来测量位移或位置的非接触式传感器，具有高灵敏度和纳米级分辨率。
  - 高真空兼容 — [concept] 指设备的材料、润滑和结构设计能够满足高真空环境的使用要求，避免放气或污染真空腔体。
  - ID芯片 — [concept] 集成在位移台中的身份/校准信息芯片，可存储型号、序列号、校准参数等数据，便于追溯和配置。
  - 超低温 — [concept] 指低于1 K的极低温度环境，在物理实验中常用mK量级温区来研究量子现象。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 低温漂 — [concept] 指传感器的输出量随温度变化很小的特性，是精密仪器在宽温区保持精度的重要指标。
  - FS — [acronym] 满量程（Full Scale）的缩写，表示测量上限；%FS/℃用于描述温度漂移相对于满量程的百分比。

---BEGIN DOCUMENT---
### 3.2 技术特色
- 超高分辨率、超低温漂、低噪声电路 - 内置温度补偿模块 - 支持ID芯片即插即用功能 - 支持真空/高真空兼容、极端环境定制
### 3.3 控制精度
- 可达±0.2 nm
#### 电涡流传感器
表格1：
列包括：型号、关键参数、特点。
型号为E101一体式；关键参数为量程4mm，起始距离0.4mm，分辨率<2μm RMS，线性<±0.5%，带宽5kHz，温漂<1μm/℃；特点为电路集成在探头内部，内置温度补偿模块，导线尺寸Φ3.9mm，标准长度3m;可选1m/5m。
型号为E202通用型（GEO核心）；关键参数为量程±0.2mm，分辨率<0.003% FSO，线性<±1% FSO，带宽10kHz，温漂<±0.005% FSO/℃(@NULL)；特点为双通道四探头差动测量，功耗0.4W。
型号为E302差动型（GEO核心）；关键参数为量程 ±0.2mm，分辨率 <0.003% FSO (@NULL)/<0.004% FSO (FSO)，线性 <±1% FSO，带宽 10kHz，温漂 <±0.005% FSO/℃(@NULL)/<0.02% FSO/℃(FSO)，双通道总功耗 < 0.4W；特点为双通道四探头差动测量结构，搭载低噪声高稳定解调电路，独特安装调零方式可达 μm 级精度，适用于铁磁性与非铁磁性导体检测。
型号为E281多通道（GEO核心）；关键参数为分辨率 0.002% FSO (20Hz)/0.005% FSO (10kHz)，线性 <±0.1% FSO，模拟带宽 5kHz，数字输出速率 5kSa/s，温漂 < 0.02% FSO/℃(@FSO)，供电 9V...24V，功耗 < 3.2W，单台最大 8 通道，模拟差分输出 - 4V+4V，数字输出 RS485；特点为集成式设计节省空间，通道数量及探头线长支持定制，测量探头低膨胀系数、高稳定性，适用于铁磁性与非铁磁性导体检测。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
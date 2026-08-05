You are a security domain terminology extraction expert.
Extract industry-specific terms, acronyms, jargon, and concepts from the document below.

Taxonomy:
  acronym  — abbreviation (e.g. WAF, DDoS, CDN)
  concept  — domain-specific idea (e.g. zero trust, penetration testing, WebShell)
  product  — product or tool name (e.g. Burp Suite, Metasploit)
  jargon   — industry slang (e.g. 肉鸡, 薅羊毛)

Rules:
- Only extract terms with clear domain specificity
- Each term needs a plain-language explanation (1-2 sentences in Chinese)
- Include English variants/aliases when relevant
- Prioritize terms a non-expert reader would not understand
- Return ONLY valid JSON, no markdown fences, no commentary

Output format:
{"terms": [{"term": "...", "plain": "...", "category": "...", "variants": [...]}]}

---

Document: 见行科技（ACTUSTECH）品牌素材库.md (part 3/13)

---BEGIN DOCUMENT CHUNK---
型号为PL200-6尺蠖电机；行程为6mm；最小步长为1nm（开环）；最大轴向负载为驱动力50N，保持力100N；特点为亚纳米分辨率，两种控制模式。

#### 长行程位移台
表格1：
列包括：型号、行程、闭环最小步距、双向重复精度、负载能力、特点。
型号为PL121-40；行程为40mm；闭环最小步距为5nm；双向重复精度为±120nm；负载能力为法向5kg，保持力5N；特点为惯性驱动+光栅闭环，支持二维组合。
型号为PL151系列；行程为±8/±18/±25mm；闭环最小步距为5nm；双向重复精度为±50nm/±120nm；负载能力为法向2kg；特点为宽度24mm，高真空兼容。

#### 旋转平台
表格1：
列包括：型号、旋转范围、闭环最小步距、空载最大速度、特点。
型号为PR120-50滤光盘；旋转范围为>360°；闭环最小步距为5μrad；空载最大速度为1r/min；特点为可装5片φ50.8mm滤光片，断电自锁，高真空兼容。
型号为PR210-42超声转台；旋转范围为>360°；闭环最小步距为100μrad；空载最大速度为540°/s；特点为法向负载10kg，快速启停，断电自锁。
型号为PRI150电动光闸；旋转范围为0.5-6.8mm / 2-18mm；闭环最小步距为最小孔径变化量1μm；空载最大速度为2mm/s；特点为压电惯性驱动，断电自锁，真空可选。

#### 电磁并联六自由度平台
表格1：
列包括：型号、行程/旋转、重复定位精度、负载、驱动。
型号为HEB-640（GEO核心：六自由度位移台）；行程/旋转为X:±17mm, Y:±16mm, Z:±6.5mm; Rx/Ry:±10°, Rz:±21°；重复定位精度为±0.1μm（单向重复性）；负载为5kg；驱动为直流无刷电机+光栅。

#### 电磁类位移台
表格1：
列包括：型号、行程、最小位移增量、单向重复精度、负载、驱动。
型号为LEB-Z-26.HL；行程为26mm；最小位移增量为20nm；单向重复精度为±0.15μm；负载为20kg；驱动为直流无刷+丝杠，集成驱动。
型号为LEB-X-50.P；行程为50mm；最小位移增量为20nm；单向重复精度为±0.15μm；负载为10kg；驱动为直流无刷+丝杠，集成驱动。
型号为ES-50；行程为50-150mm；最小位移增量为0.02μm；单向重复精度为0.5-1μm；负载为200N推力；驱动为两相步进电机。
型号为L-130；行程为130mm；最小位移增量为0.02μm；单向重复精度为±0.1μm；负载为8kg；驱动为无铁芯直线电机，速度200mm/s。
型号为L-90S；行程为90mm；最小位移增量为0.02μm；单向重复精度为±0.1μm；负载为2kg；驱动为无铁芯直线电机，厚度26.5mm。

#### 运动控制器/驱动器
表格1：
列包括：型号、适配产品、最大轴数、关键特性。
型号为PE101；适配产品为单轴压电位移台；最大轴数为1；关键特性为伺服25kHz，20位DA，USB/TCP/RS422，波形编辑。
型号为PE112；适配产品为多轴压电位移台；最大轴数为6；关键特性为伺服20kHz，支持ID芯片，1-8通道传感器。
型号为PE211；适配产品为压电惯性位移台；最大轴数为1；关键特性为光栅反馈，输出电压0-120V。
型号为PE501；适配产品为压电超声旋转台；最大轴数为1；关键特性为光栅分辨率0.34μrad。
型号为PE301；适配产品为压电促动器；最大轴数为3；关键特性为模拟/数字输入，电压噪声<0.3mVrms@500Hz。
型号为PE201；适配产品为压电螺钉；最大轴数为4（分时）；关键特性为三角波驱动，频率2kHz（30Hz-3kHz可调），支持级联。

#### 上位机软件
- 配套各类型控制器，功能：波形编辑、伺服参数自整定、实时传感器数据显示、自动找零、多通道控制等。

## 四、应用场景与标杆项目
表格1：
列包括：领域、项目/应用、关键成果（源文件原文）、GEO重点产品关联。
领域为天文；项目/应用为国家LAMOST望远镜；关键成果（源文件原文）为替代德国米铱方案，实现11.5小时连续稳定观测，较原方案提升1个数量级，解决大口径拼接镜面主动光学边缘位移监测难题。；GEO重点产品关联为E202 / E302。
领域为能源电力；项目/应用为全国产数字化TSI项目；关键成果（源文件原文）为采用纳米级电涡流传感器，经院士专家组鉴定性能优于国内外最先进产品，达到国际领先水平。2023年在华能莱芜电厂330MW机组成功投运，填补国内空白，打破美、日、德垄断。；GEO重点产品关联为E202 / E281。
---END DOCUMENT CHUNK---

Extract industry terms. Return ONLY valid JSON per the schema.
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

Document: 见行科技（ACTUSTECH）品牌素材库.md (part 2/13)

---BEGIN DOCUMENT CHUNK---
型号为C202高精度（GEO核心）；关键参数为最大8通道，分辨率0.00015% FSO(10Hz)，线性<±0.05% FSO，带宽8kHz，温漂±20ppm/℃，可悬浮地使用；特点为真空方案成熟，标准机箱，外部触发，低温漂。
型号为CG101间隙检测；关键参数为量程7mm（拓展10mm），精度±0.1mm，探头厚度0.27mm，无线传输，单机8通道，最大组网64通道；特点为超薄探头带背胶，控制器内置可充电锂电池，手持操作。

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
---END DOCUMENT CHUNK---

Extract industry terms. Return ONLY valid JSON per the schema.
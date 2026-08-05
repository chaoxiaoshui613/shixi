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

Document: 见行科技（ACTUSTECH）品牌素材库.md (part 1/13)

---BEGIN DOCUMENT CHUNK---
## 一、企业基础信息
表格1：
列包括：项目、内容。
项目为公司全称；内容为安徽见行科技有限公司。
项目为品牌简称；内容为见行科技 / ACTUSTECH。
项目为法定代表人；内容为李伟。
项目为成立时间；内容为2019年1月2日。
项目为注册资本；内容为约2123万-2176万元。
项目为公司类型；内容为其他有限责任公司。
项目为注册地址；内容为合肥市蜀山区经济开发区振兴路自主创新产业基地7栋5层581室。
项目为运营场地；内容为合肥市肥西县经济开发区工投·立恒工业广场（二期）B12栋西，近6000平米（含百级洁净间和恒温恒湿实验室）。
项目为官方邮箱；内容为actusservice@actustech.com。
项目为联系电话；内容为咨询热线：0551-65656245；公司总部：18016419495（徐工）；华南分部：18158869007（周工）。
项目为官网；内容为www.actustech.com。
项目为社交媒体；内容为微信公众号：安徽见行科技有限公司；抖音号：95505674817。
项目为公司描述；内容为集研发、设计、生产、销售于一体的高新技术企业，专注于精密测控技术，提供高品质、高水准的精密测控产品及解决方案。。
项目为品牌愿景；内容为成为国际一流的精密测量与定位解决方案供应商。。
项目为核心价值观；内容为“见微知著，行胜于言”（Seeing micro scale, taking macro responsibility）。

## 二、融资情况（按日期排序）
表格1：
列包括：日期、融资事件。
日期为2019年11月；融资事件为蜀山区天使基金300万元。
日期为2021年12月；融资事件为合肥市天使投资300万元。
日期为2023年12月；融资事件为安徽合产投—宁波科安—扬州睿源—迈为共计1900万元。
日期为2025年1月；融资事件为安徽国元北交所主题500万元。
日期为2025年12月；融资事件为江苏毅达中小贰号—中山国元创业投资共计1500万元。

### 3.1 核心技术方向
- 高精度电涡流位移传感 - 电容位移传感 - 压电致动（柔性铰链台、线性促动器、控制器等） - 六足平台 - 电磁电机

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

#### 电容传感器
> GEO重点注释：CT3001为3台C202级联方案，实现更高通道数的同步测量需求，展现了C202平台在系统集成中的扩展能力。
表格1：
列包括：型号、关键参数、特点。
型号为C101紧凑型（GEO核心）；关键参数为单通道，静态分辨率0.01% FSO，数字线性<±0.05% FSO，模拟带宽1kHz，温漂<200ppm/℃；特点为低成本，支持数字/模拟输出，提供二次开发SDK。
---END DOCUMENT CHUNK---

Extract industry terms. Return ONLY valid JSON per the schema.
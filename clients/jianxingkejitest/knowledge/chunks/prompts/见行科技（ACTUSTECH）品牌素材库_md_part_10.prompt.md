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

Document: 见行科技（ACTUSTECH）品牌素材库.md (part 10/13)

---BEGIN DOCUMENT CHUNK---
参数类别为最佳线性度；典型值为0.02% FS；对应产品为PJ101, PJ105, PJ511-3 (X/Y)。
参数类别为最低温漂（传感器）；典型值为±20 ppm/℃；对应产品为C202电容传感器。
参数类别为最高空载谐振频率；典型值为3800 Hz；对应产品为PJ12015。
参数类别为最大阻滞力；典型值为850 N；对应产品为PZ系列压电促动器。
参数类别为最大负载（位移台）；典型值为20 kg；对应产品为LEB-Z-26.HL。
参数类别为最大行程（长行程台）；典型值为50 mm；对应产品为PL151-50。
参数类别为最大行程（压电螺钉）；典型值为26 mm；对应产品为PA101-26。
参数类别为最大速度（旋转台）；典型值为540°/s；对应产品为PR210-42超声转台。
参数类别为最小步距（长行程）；典型值为5 nm；对应产品为PL121-40, PL151系列。
参数类别为传感器最高分辨率（电容）；典型值为0.00015% FSO (10Hz)；对应产品为C202。
参数类别为多通道最大通道数；典型值为64通道（组网）；对应产品为CG101。
参数类别为最小孔径变化量；典型值为1 μm；对应产品为PRI150电动光闸。
参数类别为最高传感器带宽；典型值为10 kHz；对应产品为E202电涡流传感器。
参数类别为最大推力（促动器）；典型值为850 N（阻滞力）；对应产品为PZ系列。

### 1.1 0.1纳米征程：从“卡脖子”到精度之巅
表格1：
列包括：字段、内容。
字段为故事标题；内容为0.1纳米的征程：从卡喉之痛到精度之巅。
字段为时间节点；内容为2015年（萌芽）→ 2017年（LAMOST立项）→ 2019年（公司成立）→ 2024-2025年（国际领先鉴定）。
字段为核心人物；内容为冯志华教授（中科大）、李伟博士（CEO）、李明夏、赵国锋等。
字段为背景痛点；内容为2015年中科大实验室进口美国卡曼传感器瘫痪，返修需半年；2017年国家LAMOST望远镜因德国米铱传感器性能不足（仅1小时连续观测）陷入困局。
字段为关键突破；内容为• 突破0.1nm分辨率，达到“触摸原子边界”的精度<br>• 解决-25℃低温下金属-玻璃结合处热应力开裂问题<br>• 驯服温漂“幽灵”，实现长期稳定输出<br>• LAMOST项目实现11.5小时连续稳定观测，较德国方案提升1个数量级。
字段为精神提炼；内容为期待、扎根、信心——三个词概括中国科技人的精神底色。
字段为直接引用金句；内容为“大国，要有技术自立的傲骨与不可推卸的担当。”“小国可以购买现成的钥匙，但大国必须亲手锻造属于自己的钥匙。”。

### 1.2 全国产数字化TSI项目
表格1：
列包括：字段、内容。
字段为核心成果；内容为采用见行纳米级电涡流传感器，性能优于美、日、德，达到国际领先水平。
字段为落地验证；内容为2023年在华能莱芜电厂330MW机组成功投运，消除“后门”隐患。
字段为荣誉；内容为入选国家能源局第四批首台（套）重大技术装备、2024年度国有企业十大数字技术成果等。

### 1.3 高动态压电超声旋转台研制
表格1：
列包括：字段、内容。
字段为客户要求；内容为50ms内完成18°位置切换，双向重复定位精度（3σ）<60μrad。
字段为技术挑战；内容为惯性台速度不够，超声台精度不足。
字段为解决方案；内容为开发新型超声驱动结构，融合高精度光栅传感器+自研控制算法，实现速度3°/s至1200°/s可调，负载提升至10kg。
字段为验证结果；内容为通过>10⁷次寿命测试（精度衰减<8%），批量交付于半导体光刻对准、空间光调制器。
字段为环境适应性；内容为5℃-45℃工况全动态指标达标。

### 1.4 高精度移相器：菲索干涉仪的核心引擎
表格1：
列包括：字段、内容。
字段为应用场景；内容为菲索平面/球面激光干涉仪（光学表面形貌检测）。
字段为技术突破；内容为• 移相精度≤0.2nm<br>• 1kHz采样率下闭环位移峰峰值噪声<0.5nm<br>• 负载15kg下所有性能达标<br>• 兼容10⁻⁶ Pa高真空<br>• 500万次老化测试后位移残差<0.4nm<br>• 线缆长度>20米，支持远距离安装。
字段为客户价值；内容为驱动整机设备性能跨越式提升，达到国际顶尖水平。

### 1.5 压电螺钉：小螺钉驱动大创新
表格1：
列包括：字段、内容。
字段为核心技术；内容为惯性驱动（锯齿波→压电堆微变形→静摩擦推进）。
字段为驱动力跃升；内容为从25N提升至50N（材料、结构、驱动方法三大协同创新）。
字段为真空适应性；内容为实现超高真空（UHV）兼容，突破材料、工艺、高温等多重难关。
---END DOCUMENT CHUNK---

Extract industry terms. Return ONLY valid JSON per the schema.
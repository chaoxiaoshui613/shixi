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

Document: 见行科技（ACTUSTECH）品牌素材库.md (part 13/13)

---BEGIN DOCUMENT CHUNK---
人物为徐超；岗位为上位机软件开发；感悟金句为“我既能在0和1的世界里享受逻辑构建的乐趣，也能在柴米油盐里找到生活的慰藉。”。
人物为袁宏进；岗位为技术销售；感悟金句为“纳米之外，皆是人生。台球训练判断力，钓鱼培养耐心。”。
人物为都爽；岗位为压电螺钉生产与产品负责人；感悟金句为“在精密的物理世界与奔放的诗意世界之间，我找到了属于自己的‘谐振’频率。”。
人物为彭佳琪；岗位为人力（撰稿）；感悟金句为“从‘小家庭’到‘大家庭’，变的是数字，不变的是对梦想的追求。”。
人物为何俊杰；岗位为产品中心研发；感悟金句为“实验室里的深夜灯光，见证着我们的成长与蜕变。”。
人物为李浩宇；岗位为电涡流实习生；感悟金句为“薪火相传不是口号，是导师手把手的教学；守正创新是青年员工在传承中的初心。”。
人物为胡翀豪；岗位为战略支撑中心；感悟金句为“敏捷协作实验：73小时的审批马拉松成为历史标本。”。
人物为张棋瑞；岗位为战略支撑中心主任；感悟金句为“从棋手到园丁的领导力转型，信任不再是一句口号。”。
人物为王伟；岗位为一线销售；感悟金句为“一线员工的价值，不仅在于执行，更在于基于实战的真知灼见。”。
人物为高阿雪；岗位为HR；感悟金句为“偷懒的本质是高效的智慧：在混乱中梳理逻辑，在繁冗中优化流程。”。
人物为程小芳；岗位为HR（新员工）；感悟金句为“于细微处与组织同频：招聘的本质是寻找愿意与组织长期同行的伙伴。”。
人物为余洁敏；岗位为市场商务；感悟金句为“传感时代脉搏，用心链接价值。”。
人物为江玮；岗位为信息化；感悟金句为“信息化不是IT项目，而是管理革命的加速器。”。
人物为洪锦；岗位为董事会办公室（专利）；感悟金句为“高价值专利：高质量发展的隐形刻度。”。

### 6.1 压电驱动三种技术路径对比
表格1：
列包括：技术路径、原理、分辨率、行程、速度、代表产品。
技术路径为压电直驱；原理为压电叠堆直接或经柔性铰链推动；分辨率为纳米级；行程为十至百微米；速度为毫秒级响应；代表产品为PJ系列、PZ系列。
技术路径为准静态驱动；原理为尺蠖/惯性，摩擦耦合积累；分辨率为亚纳米至纳米；行程为毫米至厘米级；速度为数mm/s；代表产品为PL200-6、PL121。
技术路径为谐振式驱动；原理为高频正弦波激发定子振动；分辨率为微弧度级；行程为连续旋转；速度为数百°/s；代表产品为PR210。

### 6.2 电涡流传感器“低温漂”技术原理
- 核心原理：利用探头线圈电阻值（R）与温度（T）的强相关性，实时监测R值反演温度变化，对原始测量信号（基于电感L）进行动态补偿。 - 电路优化：精选低温漂运放、温补晶振，优化滤波与信号处理。 - 制造保障：精密绕线、特殊封装、环境控制。 - 液氧泵极端案例：20℃至-190℃全温区误差±4%以内，平均温度系数≤±0.02%FS/℃。

---END DOCUMENT CHUNK---

Extract industry terms. Return ONLY valid JSON per the schema.
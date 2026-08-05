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

Document: 见行科技（ACTUSTECH）品牌素材库.md (part 8/13)

---BEGIN DOCUMENT CHUNK---
竞品公司为Aerotech；地区为美国；对标产品为压电台、无铁芯电机、激光振镜；核心精度/优势为闭环线性度0.007%，0.05nm分辨率；主要应用行业为半导体、激光加工；市场定位为精密运动全方案；价格梯队为高；核心竞争劣势为压电产品不如PI专精，本地化弱；核心对标见行产品为QNP系列 ↔ PJ系列；核心参数差距为见行优势：价格30-50%、交付快；采购/合作优势为线性度标杆0.007%。
竞品公司为Newport；地区为美国(MKS)；对标产品为压电台、XPS控制器、光学平台；核心精度/优势为光学平台全球领先，0.2nm分辨率；主要应用行业为光学、激光、科研；市场定位为光学综合供应商；价格梯队为高；核心竞争劣势为压电产品不够专精，交期长；核心对标见行产品为NP系列 ↔ PJ系列；核心参数差距为见行优势：闭环线性度更优、ID芯片；采购/合作优势为光学市场渠道。
竞品公司为piezosystem jena；地区为德国；对标产品为单/三轴台、物镜定位器、促动器；核心精度/优势为0.2nm开环分辨率，行程至1500μm，大负载20kg；主要应用行业为半导体、光刻；市场定位为中高端OEM定制；价格梯队为中高；核心竞争劣势为产品线不如PI全，无长行程惯性产品；核心对标见行产品为PX系列 ↔ PJ系列；核心参数差距为见行优势：线性度0.02%更优、ID芯片；采购/合作优势为30年品牌积淀。
竞品公司为nPoint；地区为美国；对标产品为单/双/三轴纳米台、控制器；核心精度/优势为线性度0.01%，位置噪声0.2nm，谐振1.4kHz；主要应用行业为AFM、纳米光刻；市场定位为高端纳米定位专家；价格梯队为高端；核心竞争劣势为产品线窄，无促动器/惯性产品；核心对标见行产品为NPX60 ↔ PJ101；核心参数差距为见行优势：ID芯片、价格30-50%；采购/合作优势为AFM市场参考。
竞品公司为Queensgate；地区为英国(Prior)；对标产品为Z轴台、XY台、晶圆台、控制器；核心精度/优势为首创电容闭环，24位数字控制，SP超薄13.7mm；主要应用行业为显微镜、AFM；市场定位为显微镜纳米定位领导者；价格梯队为中高端；核心竞争劣势为线性度0.2%一般，偏重显微镜；核心对标见行产品为SP系列 ↔ PJ714/PJ721；核心参数差距为见行优势：线性度0.02%远优于0.2%；采购/合作优势为Nikon/Olympus适配。
竞品公司为哈尔滨芯明天；地区为中国；对标产品为单/多轴压电台、促动器、控制器；核心精度/优势为国产先行者，闭环线性度0.05%FS，可定制低温/真空；主要应用行业为半导体、显微镜；市场定位为国产压电纳米定位龙头；价格梯队为中；核心竞争劣势为线性度0.05%不如见行，无电容/电涡流传感器；核心对标见行产品为XP-630 ↔ PJ101；核心参数差距为见行优势：线性度0.02%更优、电容传感器、ID芯片；采购/合作优势为国产先行者品牌。
竞品公司为无锡厚德；地区为中国；对标产品为振动/位移变送器、TSI仪表；核心精度/优势为工业级可靠性，4-20mA输出；主要应用行业为电力、石化、汽轮机；市场定位为旋转机械监测；价格梯队为低；核心竞争劣势为非压电纳米定位领域，精度为工业级；核心对标见行产品为无直接对标；核心参数差距为产品方向不同，非直接竞品；采购/合作优势为可互补合作。
竞品公司为天津善测；地区为中国；对标产品为电容/电涡流传感器、叶尖间隙系统；核心精度/优势为亚纳米级，高温电容，与天大实验室合作；主要应用行业为航空航天、电力；市场定位为高端装备在线监测；价格梯队为中；核心竞争劣势为不做压电位移台，未形成闭环控制；核心对标见行产品为nanoCDMS ↔ C202；核心参数差距为见行优势：位移台+传感器一体化；采购/合作优势为航空航天客户资源。
竞品公司为多场低温科技；地区为中国；对标产品为低温压电旋转/扫描/线性台；核心精度/优势为30mK超低温，UHV兼容，35T强磁场；主要应用行业为量子计算、低温物理；市场定位为极端环境纳米运动控制唯一国产方案；价格梯队为中高；核心竞争劣势为常温产品弱，产量小，交付不稳定；核心对标见行产品为Scanner ↔ PJ系列；核心参数差距为见行优势：常温性能更优、交付稳定；采购/合作优势为极端环境技术互补。
---END DOCUMENT CHUNK---

Extract industry terms. Return ONLY valid JSON per the schema.
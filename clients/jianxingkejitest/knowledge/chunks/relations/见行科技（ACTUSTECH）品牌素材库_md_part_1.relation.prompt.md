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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 1]

Known glossary terms (extract relations ONLY between these):
  - 电涡流位移传感 — [concept] 利用电涡流效应测量导体位移的技术，用于精密定位。
  - 电容位移传感 — [concept] 基于电容变化测量位移，具有高分辨率和稳定性。
  - 压电致动 — [concept] 用压电材料变形产生微米级精密位移的驱动技术。
  - 柔性铰链台 — [concept] 通过柔性铰链结构实现无摩擦、无间隙的精密导向与定位平台，常用于纳米级位移。
  - 线性促动器 — [concept] 将电机旋转运动转换为直线运动的精密执行器。
  - 六足平台 — [concept] 基于并联机构、由六条可伸缩支腿驱动的精密运动平台，可实现X/Y/Z平移和旋转方向的多自由度运动，常用于光学对准和重载定位。
  - 电磁电机 — [concept] 利用电磁力驱动转子运动的电机类型。
  - 高新技术企业 — [concept] 国家认定研发投入和科技人员比例高的企业资格。
  - 柔性铰链 — [concept] 依靠材料弹性变形来传递运动的精密机械结构，可导向和放大压电位移，避免摩擦和间隙。
  - 促动器 — [concept] 将电信号转换成机械位移的执行元件，压电促动器具有纳米级分辨率和快速响应能力。
  - 六足 — [concept] 一种基于并联机构的六自由度运动平台，由六个可伸缩支腿支撑，具有高刚度和高负载能力，常简称为六足。
  - 控制器 — [concept] 用于驱动和控制压电台或促动器的电子设备，负责信号处理和闭环算法。
  - ACTUSTECH — [product] 见行科技的英文品牌名，用于标识其精密隔振与定位相关产品系列。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。
  - 精密测控产品及解决方案 — [term] 自动从事实抽取创建（作为目标）: actustech → provides

---BEGIN DOCUMENT---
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 3]

Known glossary terms (extract relations ONLY between these):
  - 见行科技 — [product] aliases=ACTUSTECH 公司名称，即ACTUSTECH，文档中作为品牌素材库的主体
  - 安徽见行科技有限公司 — [product] 公司全称
  - 电容位移传感器 — [concept] aliases=电容传感器,电容位移传感 一种利用电容变化测量位移的传感器，是公司产品之一。
  - 压电致动 — [concept] 一种精密驱动技术类别
  - 高精度电涡流位移传感 — [concept] 核心技术方向之一
  - 压电致动柔性铰链台、线性促动器、控制器 — [concept] 核心技术方向之一，包含柔性铰链台、线性促动器、控制器等
  - 六足平台 — [concept] 核心技术方向之一
  - 电磁电机 — [concept] 核心技术方向之一
  - 百级洁净间 — [concept] 洁净等级为百级的洁净室
  - 恒温恒湿实验室 — [concept] 保持恒定温度和湿度的实验室
  - 精密测控技术 — [concept] 公司专注的技术领域
  - 柔性铰链台 — [concept] 压电致动技术中的一种组件
  - 线性促动器 — [concept] 压电致动技术中的一种组件
  - 控制器 — [concept] 压电致动技术中的一种组件
  - 促动器 — [product] 产生位移的驱动器件，压电促动器。
  - 六足 — [product] PI公司的对标产品之一，也指六自由度位移台
  - 官方邮箱:actusservice@actustech.com — [contact] aliases=官方邮箱 公开联系方式：官方邮箱=actusservice@actustech.com
  - 咨询热线:0551-65656245 — [contact] aliases=咨询热线 公开联系方式：咨询热线=0551-65656245
  - 官网:www.actustech.com — [contact] aliases=官网 公开联系方式：官网=www.actustech.com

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
项目为公司描述；内容为集研发、设计、生产、销售于一体的高新技术企业，专注于精密测控技术，提供高品质、高水准的精密测控产品及解决方案。
项目为品牌愿景；内容为成为国际一流的精密测量与定位解决方案供应商。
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
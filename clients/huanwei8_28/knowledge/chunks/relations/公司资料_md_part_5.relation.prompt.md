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

Document: 公司资料.md [part 5]

Known glossary terms (extract relations ONLY between these):
  - 人工智能 — [concept] aliases=AI 技术领域，指模拟人类智能的技术
  - 城市管家 — [product] 产品/服务，指城市综合管理解决方案
  - 道路保洁 — [concept] 业务领域，指道路清洁维护
  - 垃圾收转运 — [concept] 业务领域，指垃圾收集和转运
  - 环卫超脑 — [product] aliases=环卫超脑V1.4,环卫超脑智慧平台,超脑平台 智慧环卫综合管理系统的品牌名称，用于道路清扫、收运等监管
  - 视觉识别算法 — [concept] aliases=AI巡查员 用于识别道路清扫、垃圾桶满溢等情况的AI算法，也称AI巡查员
  - 智能作业工牌 — [product] aliases=智能工牌 支持GPS/北斗定位、一键求救、跌倒报警、语音对讲等功能的工牌
  - 城市管家综合解决方案 — [product] aliases=一网统管大物业 将道路保洁、垃圾收转运、绿化养护、公厕管护等业务统一管理的综合解决方案
  - 智能调度与路径优化算法 — [concept] aliases=AI调度员 用于智能调度和路径优化的AI算法，也称AI调度员
  - 高精度液位油感 — [product] 毫秒级捕捉油箱动态、自动记录加油并报警漏油偷油的高精度传感器
  - 运营数据预测算法 — [concept] aliases=AI精算师 用于运营数据预测的AI算法，也称AI精算师
  - 车载AI车载摄像头 — [product] 自动抓拍道路漏扫、垃圾满溢、违规驾驶行为并通过边缘计算上传异常的摄像头
  - 边缘计算 — [concept] 技术概念，指在靠近数据源处进行计算
  - GPS — [acronym] aliases=全球定位系统 全球定位系统缩写
  - 北斗定位 — [concept] 中国北斗卫星导航系统定位技术
  - AIAgent — [concept] 人工智能代理，指能自主行动的AI系统
  - 大模型 — [concept] 大型人工智能模型
  - 环卫全作业精细化管理 — [concept] 将人员排班、车辆维保、日常油耗等作业环节进行精细化管理的系统方案
  - 环卫数字化 — [concept] 环卫管理从人工巡查和纸质报表向数字化管理转变的阶段
  - 摄像头 — [concept] 安装在车辆上用于采集图像数据的设备。
  - 智慧环卫 — [concept] 智慧环卫是指利用信息技术提升环卫管理效率与质量的理念或系统。
  - 抓拍 — [concept] 实时视频功能的特点之一，用于视频抓拍了解情况
  - 对讲 — [concept] 实时视频功能的特点之一，用于与驾驶员实时沟通
  - 环卫工人 — [concept] aliases=城市的美容师 从事城市清洁工作的工人，本片主要关注对象

---BEGIN DOCUMENT---
### 智慧环卫产品
上文：率。 电 - 环卫全作业精细化管理 — 环卫全作业精细化管理：将人员排班、车辆维保、日常油耗深度绑定。每天加了多少油、耗了多少油、车辆故障率如何，系统自动生成日
智能硬件中心（3 项）： - 智能作业工牌 — 智能作业工牌：支持GPS/北斗定位，具备一键求救、跌倒报警、语音对讲功能，轻便防水，专为一线环卫工人设计。 返回上一 - 高精度液位油感 — 高精度液位油感：毫秒级捕捉油箱动态，加油自动记录，漏油/偷漏油瞬间报警，误差率极低。 返回上一步 打印此页 上 - 车载AI车载摄像头 — 车载AI车载摄像头：自动抓拍道路漏扫、垃圾满溢、违规驾驶行为，通过边缘计算直接将异常上传至系统后台。 返回上一步
AI算法服务（3 项）： - 视觉识别算法 (AI巡查员) — 让环卫拥有“思考”的能力，从人工堆砌走向智能驱动 引言： 在传统的环卫管理中，想要知道路扫没扫干净、垃圾桶有没有满， - 智能调度与路径优化算法 (AI调度员) — 让环卫拥有“思考”的能力，从人工堆砌走向智能驱动 引言： 在传统的环卫管理中，想要知道路扫没扫干净、垃圾桶有没有满， - 运营数据预测算法 (AI精算师) — 让环卫拥有“思考”的能力，从人工堆砌走向智能驱动 引言： 在传统的环卫管理中，想要知道路扫没扫干净、垃圾桶有没有满
综合解决方案（6 项）： - 城市管家综合解决方案: 一网统管大物业 — 城市管家综合解决方案 一网统管大物业 将道路保洁、垃圾收转运、绿化养护、公厕管护——四个原本分散割裂的业务，统一接 - 环卫超脑的爆发————从监控到“协同” — 环卫超脑的爆发————从监控到“协同” 大模型正让环卫数字化从“看板”进化为“大脑”。AI Agent可以根据实时路 - 降本增效  让运营由虚入实 — 我们不再满足于“他在那”，而是关心“他省了多少”。精细化运营的核心在于对成本因子的毫秒级捕捉。 通过路径优化与异常油耗监 - 开启环卫数字化新阶段 — 告别“盲盒式”管理，开启环卫数字化新阶段 引言 过去，环卫管理往往依赖人工巡查和纸质报表，“车去哪了、人干没干 - 全域城乡一体化收转运与考核方案 — 下沉市场/县域合作方案：针对农村及县域项目“点位分散、转运距离远”的特点，量身打造全域城乡一体化收转运与考核方案。
- 零投资“效益分享”降本增效合作方案 — 零投资“效益分享”降本路径：企业不出资，我们垫资建系统，用实打实省下来的油费、人工费和考核扣款共创利润。 返回上一步
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
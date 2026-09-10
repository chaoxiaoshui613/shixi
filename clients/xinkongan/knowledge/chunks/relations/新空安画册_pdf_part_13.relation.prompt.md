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

Document: 新空安画册.pdf [part 13]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 一网统飞 — [product] aliases=一网统飞平台,一网统飞数字监管服务平台,低空政务一网统飞平台,合肥一网统飞平台,合肥市一网统飞,合肥市低空政务一网统飞平台 政务低空治理领域概念，指政府主导的统一化、智能化无人机管理体系，实现跨部门政务飞行统一建设、统一调度。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 森林防火 — [concept] 用于森林防火的算法或功能。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 红外热成像无人机 — [product] 搭载红外热成像设备的无人机，用于火源定位等。
  - 气体传感器 — [concept] 用于检测大气污染物的传感器。
  - 河道三维数字档案 — [concept] 通过无人机采集建立的河道三维数字化档案。
  - 防汛巡查 — [concept] 汛期对水位、堤坝等风险点进行巡查的作业场景
  - 非法采砂监管 — [concept] 对非法采砂行为进行监管的作业场景
  - 红外巡查 — [concept] 使用红外设备进行的巡查方式
  - 矿山管道 — [concept] 矿山中的管道设施，作为巡检对象
  - 工矿安全 — [concept] 工矿领域的安全保障概念
  - 固定机库 — [product] 固定部署的无人机机库
  - 高频巡飞 — [concept] 高频次自动飞行巡检方式
  - 管道基础墩沉降 — [concept] 管道基础墩沉降这一巡检场景
  - 支架倾斜 — [concept] 支架倾斜这一巡检场景
  - 异常识别派单 — [concept] 识别异常并派发工单的流程环节
  - 处置回溯 — [concept] 对处置过程进行回溯的流程环节
  - 伊春森工 — [concept] 伊春森工集团，森林防火应用案例中的主体
  - 带岭林业局公司 — [concept] 伊春森工下属的林业局公司
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 新空安智能巡检平台 — [product] aliases=新空安智能巡检系统 新空安公司提供的智能巡检平台，用于无人机巡检任务
  - 森林防火数字化巡护 — [concept] 数字化的森林防火巡护模式
  - 宁波市海曙区基层治理 — [concept] 宁波市海曙区的基层治理案例。
  - 鄞江镇 — [concept] 宁波市海曙区下辖的镇
  - 镇域基层治理 — [concept] 乡镇层面的基层治理概念
  - 国际先进技术应用推进中心合肥 — [concept] 合肥的国际先进技术应用推进中心，作为合作单位参与一网统飞平台项目。
  - 政务飞行 — [concept] aliases=低空政务飞行 政府利用无人机进行政务相关飞行的活动
  - 城市级智能体 — [concept] 城市级别的智能化系统概念
  - 水利水务 — [concept] 行业应用场景，涵盖河道巡查、水利监测、堤坝监测。
  - 生态环保 — [concept] 行业应用场景，涵盖排污监测和空气质量检测。
  - 红外热成像 — [concept] 用于穿透烟雾定位火源的技术。
  - 水体富营养化 — [concept] 水体中营养物质过多导致的现象，作为AI识别的问题之一。
  - 蓝藻水华 — [concept] 水体中蓝藻大量繁殖的现象，作为AI识别的问题之一。
  - 排污口异常 — [concept] 排污口出现的异常情况，作为AI识别的问题之一。
  - 基层治理 — [concept] 乡镇或社区层面的治理，作为无人机应用场景。
  - 森林火灾智能巡检 — [concept] 利用无人机和AI进行森林火灾巡检。
  - 林地变化监测 — [concept] 监测林地变化情况，作为无人机应用场景。
  - 应急救援 — [concept] 应急情况下的救援业务
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询:19155120970 — [contact] aliases=一网统飞官方电话技术咨询,共筑公共安全核心理念智能·共享·安全核心架构警政融合,技术咨询,技术咨询:19155120970,科技 公开联系方式：科技,共筑公共安全核心理念智能·共享·安全核心架构警政融合,一网统飞官方电话技术咨询=19155120970

---BEGIN DOCUMENT---
## 生态环保·绿水青山守护者
新空安以无人机+AI技术赋能生态文明建设，为环保部门提供覆盖大气、水体、森林等多要素的立体化监测能力。
在大气监测方面，无人机搭载气体传感器，可对PM2.5、SO2、NOx等污染物进行空间分布监测，精准定位污染源。在水体监测方面，通过多光谱成像技术，可识别水体富营养化、蓝藻水华、排污口异常等问题。在森林防火方面，红外热成像无人机可实现大范围、高频次的火情监测，实现"打早、打小、打了"。
## 山林草原·生态火情巡护尖兵
解决森林火灾频发、非法砍伐盗猎、林地变化监测难等问题，应用于森林火灾智能巡检、自然灾害应急救援、林地变化监测、违法行为监查、林区管理宣传警示，提升林草管理效率与安全性。
## 水利水务·江河安澜空中眼
新空安为水利部门提供覆盖河道巡检、排污口识别、非法采砂监测、防汛巡查等场景的无人机解决方案。通过定期自动飞行和高清影像采集，系统可建立河道三维数字档案，实现从"平面管理"到"立体管控"的升级。
在防汛巡查方面，汛期高频次自动飞行可实时监测水位变化、堤坝渗漏、滑坡隐患等风险点，AI算法自动分析影像并推送预警信息。在非法采砂监管方面，无人机可夜间执行红外巡查，有效打击非法采砂行为，保护河道生态。
## 矿山管道·工矿安全空中卫士
聚焦矿山管道人工巡检效率低、数据信息化不足等问题，通过固定机库部署，实现全天候高频巡飞，覆盖管道基础墩沉降、支架倾斜等重点巡检场景。应用流程涵盖选址、航线规划、任务执行、异常识别派单及处置回溯全链条，提升巡检效能与数据治理能力。
## 更多行业应用方案
关注新空安微信公众号
## 伊春森工筑起森林防火长城
伊春森工带岭林业局公司使用大疆机场和新空安智能巡检系统，实现了“人机协同，空地互补”的森林防火数字化巡护模式，有效保护野生动物和森林资源。
## 宁波市海曙区基层治理
鄞江镇将无人机项目与镇域基层治理进行了创新结合，以科技力量赋能乡村治理模式，向智能化、精细化转型升级。用于巡查水域安全，山区状况以及主干道通行等情况。
## 合肥市一网统飞
合肥市依托国际先进技术应用推进中心（合肥），全国率先落地政务融合“一网统飞”平台，实行统一建设、统一调度，“化零为整、一网管控”，畅通政务飞行“堵点”，实现低空经济与城市治理的有效结合。从“单机作战”到“城市级智能体”，合肥正以“一网统飞”重构空域管理新模式。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
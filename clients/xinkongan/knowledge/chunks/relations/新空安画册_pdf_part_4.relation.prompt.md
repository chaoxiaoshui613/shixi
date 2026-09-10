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

Document: 新空安画册.pdf [part 4]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - AI低空智能算法仓库 — [concept] aliases=AI智能算法仓库 新空安自研的算法集合，包含30多种AI识别算法，覆盖多个领域。
  - 一机多用 — [concept] 同一机场在不同时间段执行多种任务，提高设备使用效能。
  - 多模态大模型算法接入 — [concept] 平台接入大模型算法，支持自定义识别目标和实时调整识别规则。
  - 车流量检测 — [concept] aliases=车流量监测 监测车流量的算法或功能。
  - 应急车道占用 — [concept] 检测应急车道被占用的算法或功能。
  - 人员聚集检测 — [concept] 检测人员聚集的算法或功能。
  - 多模态大模型 — [concept] 用于二次复核警情，精准过滤误报的大模型
  - 大模型 — [concept] 平台核心能力之一
  - 交通管理 — [concept] 行业应用场景，涵盖违法巡查、事故勘查、拥堵监测、高速公路巡检。
  - 人流量算法 — [concept] 新空安新增的算法，用于检测人流量。
  - 车辆检测 — [concept] 检测车辆的低空AI算法
  - 红外车辆检测 — [concept] 基于红外技术的车辆检测算法。
  - 工程车辆检测 — [concept] 用于检测工程车辆的算法。
  - 高速应急车道占用检测 — [concept] 用于检测高速应急车道被占用的算法。
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 高速应急车道 — [concept] 高速公路应急车道
  - 抛洒物 — [concept] 道路上抛洒的物体
  - 水体异常 — [concept] 水体异常情况
  - 烟火 — [concept] 烟火检测
  - 流动摊位检测 — [concept] 用于检测流动摊位的算法。

---BEGIN DOCUMENT---
## 一机多用
7:00 - 9:00
车流量检测 事故检测与处置
9:00 - 12:00
12:00 - 17:00
漂浮物检测 安全帽佩戴检测
17:00 - 22:00
违停算法违建算法
22:00 - 3:00
使用场景
人流量算法事故检测
烟火算法、工程车辆算法、高速安全算法
同一机场
河道环保巡检、违建巡检、工地施工巡检
车辆违停巡逻、消防通道巡检、数字城市建模
夜晚高速巡检、夜晚渣土车巡检、夜晚防火巡逻
交警部门
环保、城管、水利部门
交警、资源、消防部门
交警、特警部门
城管、林业、消防部门
## 一机多用
公安部门
交管部门
计划任务下发
环保部门
任务列表/设备状态
水利部门
临时调用设备
任务重新安排/跳过/告警
各部门设备多样化接入，任务计划与设备状态公开，各部门统筹分配设备，避免资源浪费和资源不足。
设备接入部门拥有设备的运维控制权，其他部门在设备空闲时间可按需申请使用。
应急飞行任务可临时调用空闲设备，系统自动计算并重新安排/直接跳过冲突任务，同时通知到任务单位。
## AI 智能算法仓库
新空安自研30+AI识别算法，覆盖交通、安防、环保等多领域，支持机载端实时识别和云端深度分析，并在不断持续扩展中……
## 公共安全类
人员检测
红外人员检测
船舶检测
红外车辆检测
车辆检测
烟火检测
钓鱼人员检测
水面人员检测
人流量计数
人员聚集检测
交通管理类
……
工地安全监测
佩戴头盔检测
非机动车检测
车速检测
高速应急车道占用检测
抛洒物检测
路面缺陷检测
红外事故检测
红外车速检测
车流量计数
道路事故检测
综合治理类
流动摊位检测
垃圾检测
工程车辆检测
牲畜检测
红外码流算法
大模型算法
可见光码流算法
水体异常检测
请简单描述想要搜索目标的特征，多个目标用“；”隔开
……
目标搜索
推荐
漂浮物检测
……
## 多模态大模型算法接入
平台深度接入大模型算法，在直播监控与远程控制界面支持自定义算法识别目标，无需提前固化配置；
可依托实时直播画面，根据现场实战需求灵活调整识别规则，实现边看边调、边调边识别，快速适配临时警情、突发巡检等个性化研判场景，让算法识别精准匹配一线实战需求。
依托大模型对算法自动识别的异常结果进行二次复核与智能研判，精准过滤误报、核验真实隐患，大幅提升异常识别准确率，避免无效告警。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
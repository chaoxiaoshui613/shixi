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

Document: 新空安画册.pdf [part 11]

Known glossary terms (extract relations ONLY between these):
  - 空地协同 — [concept] 空地协同是指空中和地面力量协同行动。
  - 空地态势一张图 — [concept] 空地态势一张图是指将所有设备实时信息汇聚到一张图上进行可视化。
  - 设备联动互补 — [concept] 设备联动互补是指多种设备协同工作，互补效能。
  - 飞行作业+反制监测一体化解决方案 — [product] 飞行作业+反制监测一体化解决方案是结合飞行作业和反制监测的完整方案。
  - 警情一键创建 — [concept] 警情一键创建是指侦测到飞手后一键创建警情。
  - 全流程证据固化 — [concept] 全流程证据固化是指对证据进行全流程的固定和保存。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 反制设备 — [concept] 反制设备是用于反制无人机等目标的设备。
  - 机器狗 — [product] 机器狗是一种四足机器人，用于地面侦察等任务。
  - 无人车 — [product] 无人车是一种无人驾驶的车辆。
  - 低空安全能力底座 — [concept] aliases=低空安全底座 低空安全能力底座是提供低空安全能力的底层支撑。
  - SN — [concept] 无人机的序列号，用于唯一标识设备。
  - GNSS诱骗 — [concept] aliases=GNSS欺骗 一种通过伪造卫星信号干扰无人机导航的反制技术。
  - 定向打击 — [concept] 针对特定目标进行精确反制的处置模式。
  - 宽频打击 — [concept] 在指定频段范围内进行干扰的反制模式。
  - 态势大屏 — [product] 用于集中展示反制设备、目标等信息的可视化大屏。
  - 联合行动 — [concept] 一种协同处置模式，可关联反制设备并支持一键反制。
  - 双网双平台 — [concept] 公安网与移动警务网双网络双平台的架构，实现安全合规与业务协同。
  - 公安网 — [concept] 公安系统内部使用的专用网络。
  - 移动警务网 — [concept] 面向移动警务应用的网络。
  - 安全网闸 — [concept] 用于实现物理隔离、数据同步与指令转发的安全设备。
  - 移动作业平台 — [product] 对接无人机与智能机场，提供前端作业能力的平台。
  - 智能机场 — [product] 用于无人机自动起降和管理的智能化设施。
  - 电子围栏 — [concept] 用于限制无人机飞行区域的技术。
  - 算法中台 — [product] 支撑前端AI识别和数据处理的算法平台。
  - 数据平台 — [product] 用于数据采集、回传和支撑的平台。

---BEGIN DOCUMENT---
## 空地态势一张图指挥可视化
所有设备的实时画面、位置、状态统一汇聚至指挥大屏，叠加 AI 分析结果，实现 “一屏统管、一键指挥”，辅助快速研判与决策。
## 设备联动互补处置效能倍增
无人机负责高空大范围侦察，无人车、机器狗负责近距离抵近取证，反制设备按需启动处置，形成“发现-研判-处置”的完整作战链条。
## 飞行作业+反制监测一体化解决方案
构建探测 - 识别 - 评估 - 处置 - 存证全链路可视化防控体系，实现从目标发现到闭环处置的全流程管控，形成可追溯、可审计的低空安全能力底座。不只是反制设备，而是嵌入指挥体系的低空安全闭环能力。
## 设备列表与地图可视化
态势大屏中展示反制设备列表、覆盖范围，实时呈现区域内侦测到的无人机、飞手位置与飞行轨迹，实现目标态势一张图管控。
## 警情一键创建
侦测到飞手即可一键创建警情，快速联动处置流程，实现从发现到响应的无缝衔接。
## 全流程证据固化
实时展示无人机 SN、飞行高度、位置等关键信息，支持定向打击、宽频打击（指定频段范围）与GNSS 诱骗等多种处置模式，按需启动反制措施。
态势大屏中展示反制设备列表、覆盖范围，实时呈现区域内侦测到的无人机、飞手位置与飞行轨迹，实现目标态势一张图管控。
## 黑、白名单智能管理
支持将合规无人机、单位/个人登记信息纳入白名单，系统自动放行，保障正常作业不受影响。将违规高风险目标纳入黑名单，触发自动告警，目标出现即启动分级响应，实现精准防控。
## 联合行动协同处置
联合行动可直接关联反制设备，在行动指挥页面中展示设备状态、覆盖范围与目标信息，并支持现场一键发起反制，实现空地协同作战。
## 警务合规 - 双网双平台
为满足公安体系严格的网络安全与数据合规要求，平台创新构建 “公安网 + 移动警务网” 双网双平台架构 ，通过安全网闸实现物理隔离、数据同步与指令转发，在保障安全合规的前提下，实现 “一套体系、两网运行、业务协同”，彻底解决传统方案 “两套系统、数据割裂、无法联动”的痛点。
## 移动作业平台
对接无人机与智能机场，实现设备管理、实时图传、航线下发、AI 识别、直播推流、电子围栏等前端作业能力。
## 算法中台与数据平台
支撑前端 AI 识别、数据采集与回传，为公安网侧提供现场数据支撑。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
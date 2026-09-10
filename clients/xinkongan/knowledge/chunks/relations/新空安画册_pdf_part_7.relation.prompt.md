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

Document: 新空安画册.pdf [part 7]

Known glossary terms (extract relations ONLY between these):
  - AIAgent低空智能助手 — [product] aliases=AIAgent,AIAgentAssistant,低空智能Agent助手,智能Agent 基于大模型的智能对话助手，支持自然语言交互、航线任务调度、算法匹配分析、远程飞行操控、统计报表自动生成。
  - 统计报表自动生成 — [concept] 系统自动生成可视化统计报表的功能模块
  - 人工标注驱动 — [concept] 第一阶段，通过人工标注数据来驱动模型训练
  - 自动采集驱动 — [concept] 第二阶段，通过自动采集数据来驱动模型训练
  - AI辅助自动标注 — [concept] 利用AI辅助进行自动标注的功能
  - 公安网 — [concept] 公安系统内部使用的专用网络。
  - 大模型 — [concept] 平台核心能力之一

---BEGIN DOCUMENT---
## 统计报表自动生成
只需用对话方式提出查询需求，AI Agent 自动汇总飞行记录、识别告警、设备状态、任务台账等全维度数据；
自主做多维度汇总、智能分析，自动生成可视化统计报表，支持按部门、时段、业务场景快速筛选导出；
省去人工整理、Excel 制表流程，按需一问一得，直接为业务复盘、工作汇报提供标准数据支撑。
## 飞行操控及多模态识别
通过自然语言下发远控指令，AI Agent 联动实现飞行姿态控
制、航线微调、应急接管、一键返航等飞行操作；
同时智能操控云台角度、变焦追踪，大模型实时解析现场画面，自动锁定重点目标、抓拍留存；
全程语音 / 文字交互即可完成专业级远程操控，不用手动逐键
操作，应急处置更快速、更智能、更省心。
解决通用模型在特定场景准确率不足的问题
实现算法迭代自动化 无需依赖厂商更新
## 第一阶段：人工标注驱动
飞行任务采集现场数据 → 用户在公安网等内网环境内使用专用标注工具手动标注 → 系统自动化训练与模型优化 → 模型精度自动评测与验证 → 一键灰度发布至各算法节点
## 用户价值
基于本地真实场景数据，快速打造专属定制化识别模型，彻底解决通用算法在本地环境不准、不稳、不适用的问题，大幅提升实战识别效果。
## 第二阶段：自动采集驱动
飞行任务自动采集海量真实数据 → 系统智能筛选有效样本 →AI 辅助自动标注与纠错 → 自动化增量训练与模型优化 → 自动评测与对比验证 → 全自动发布上线
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
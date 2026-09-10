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

Document: 见行科技（ACTUSTECH）品牌素材库（GEO优化建设用、含目标关键词及问题）0828.md [part 44]

Known glossary terms (extract relations ONLY between these):
  - 质量管理七大原则 — [concept] 质量管理体系中的七项基本原则
  - 以顾客为关注焦点 — [concept] 质量管理原则之一，强调以顾客需求为中心
  - 领导作用 — [concept] 质量管理原则之一，强调领导者的作用
  - 过程方法 — [concept] 质量管理原则之一，强调以过程为导向的管理
  - 持续改进 — [concept] 质量管理原则之一，强调不断改进
  - 循证决策 — [concept] 质量管理原则之一，强调基于数据和证据进行决策
  - 关系管理 — [concept] 质量管理原则之一，强调与相关方的关系管理
  - SIPOC模型 — [concept] 一种流程分析模型，包括供方、输入、过程、输出、顾客
  - Kaizen — [concept] 一种持续改进的管理方法
  - 精益管理 — [concept] 一种追求消除浪费、提高效率的管理理念
  - ERP — [acronym] aliases=企业资源计划 企业资源计划系统
  - PLM — [acronym] aliases=产品生命周期管理 产品生命周期管理
  - MES — [acronym] aliases=制造执行系统 制造执行系统
  - WMS — [acronym] aliases=仓库管理系统 仓库管理系统
  - 鼎捷数智 — [product] 一家提供信息化解决方案的合作伙伴公司
  - 四层防护 — [concept] 一种安全防护体系，包括权限、日志、加密、接口
  - 行政服务数字化 — [concept] 将行政服务进行数字化改造

---BEGIN DOCUMENT---
### 4.1 质量管理七大原则的落地实践
表格1：
列包括：原则、见行实践。
原则为以顾客为关注焦点；见行实践为从满足需求到创造惊喜，常态化满意度监测，主动技术协同。
原则为领导作用；见行实践为管理者“躬身入局”，质量文化靠“做”出来。
原则为全员积极参与；见行实践为跨部门协作平台，激励机制，每位员工都是质量守护者。
原则为过程方法；见行实践为SIPOC模型梳理全流程，实现从“职能管理”到“流程贯通”。
原则为持续改进；见行实践为周改善、Kaizen、精益管理，螺旋式上升。
原则为循证决策；见行实践为KPI指标体系，数据分析替代“感觉”。
原则为关系管理；见行实践为与供方技术协同，与客户长期合作，履行社会责任。
### 4.2 ERP入库管理精细化变革
表格1：
列包括：字段、内容。
字段为问题；内容为三大产品线共用“生产一科”归口，数据混同，成本核算模糊。
字段为破局；内容为拆分为三个专业科室：生产一科（电容）、二科（电涡流）、三科（压电）。
字段为系统赋能；内容为新增专属字段、细化产品标签、分级权限管理。
字段为价值；内容为向政府/投资方/客户提供更透明的数据链，展现管理匠心。
### 4.3 信息化建设（PLM+ERP+MES+WMS）
表格1：
列包括：字段、内容。
字段为一期工程（PLM+ERP）；内容为覆盖92个核心场景，2026年8月1日上线。
字段为二期工程（MES+WMS）；内容为2026年10月全厂区部署。
字段为预期价值；内容为审批时效压缩68%，流程异常率下降92%；OEE提升15%，不良品追溯秒级。
字段为合作伙伴；内容为鼎捷数智。
字段为安全体系；内容为四层防护（权限、日志、加密、接口），确保数据“拿不走、看不懂、改不了”。
### 4.4 行政服务数字化升级：从“面对面”到“键对键”
表格1：
列包括：字段、内容。
字段为变革前；内容为纸质单据、手工台账、耗时耗力。
字段为变革后；内容为钉钉线上申请+采购流程，固定资产粘贴专属标识，全流程线上化、透明化、可追溯。
字段为效果；内容为行政服务从“被动响应”转向“主动服务”，办公体验顺畅高效。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
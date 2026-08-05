You are a security domain fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples).

Use these predicate types:
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎

Rules:
1. subject MUST exactly match a term from the provided list — do not modify, combine, or invent terms
2. object can be a glossary term OR a short free-text description (max 30 chars)
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. Only extract facts with clear supporting text — don't invent
6. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive"}
]}

---

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 29]

Known glossary terms (reference these as subjects):
  - MES — [acronym] 制造执行系统，用于实时监控、追踪和管理生产过程的数字化管理系统，可提供生产追溯和流程数字化支撑。
  - KPI — [acronym] 关键绩效指标，用于量化衡量业务目标达成情况，常构成企业管理的指标体系。
  - ERP — [acronym] 企业资源计划系统，将财务、采购、生产、库存等业务集成到一个信息平台，支撑企业资源统一管理。
  - PLM — [acronym] 产品生命周期管理，覆盖产品从需求、设计、制造到退市的全部过程，用于管理产品数据和流程。
  - WMS — [acronym] 仓库管理系统，用于管理仓库内的入库、出库、库存和盘点等作业，提升仓储效率与准确率。
  - OEE — [acronym] 设备综合效率，是衡量设备可用率、性能和生产质量的综合指标，用于评估制造设备效能。
  - SIPOC — [acronym] 一种流程分析模型，从供应商、输入、过程、输出、顾客五个要素梳理业务全流程，常用于识别流程改进机会。
  - 质量管理七大原则 — [concept] ISO 9000系列提出的质量管理基础原则，包括以顾客为关注焦点、领导作用、全员参与、过程方法、改进、循证决策和关系管理。
  - 精益管理 — [concept] 源自丰田生产方式的管理哲学，以消除浪费、持续改善为核心，追求以最少资源创造最大价值。
  - Kaizen — [concept] 源自日语的“改善”理念，强调通过小步快跑、全员参与的方式持续优化流程和管理。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。
  - 不良品追溯 — [concept] 通过记录产品批次、工序和物料信息，在质量异常时快速定位不合格品范围并处理的质量管理机制。
  - 分级权限管理 — [concept] 按用户角色或数据密级设置不同访问权限的管理方式，用于防止越权访问和保障数据安全。
  - 四层防护 — [concept] 一种信息安全架构说法，指从权限、日志、加密、接口四个层面设置防护措施，确保数据不可窃取、不可破解、不可篡改。
  - 归口 — [jargon] 中国企业管理中的常见说法，指将某一类业务或职能划归到某个部门统一管理。
  - 台账 — [jargon] 企业日常管理中用于记录业务明细的原始账簿或登记表，在数字化前常以手工方式维护。
  - 钉钉 — [product] 阿里巴巴推出的企业协同办公平台，集即时通讯、审批和流程管理等功能于一体。
  - 鼎捷数智 — [product] 一家提供ERP、MES等数字化管理软件与解决方案的厂商，在文档中是信息化建设合作伙伴。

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

Extract fact cards. Return ONLY valid JSON per the schema.
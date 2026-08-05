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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 14]

Known glossary terms (reference these as subjects):
  - 电涡流位移传感 — [concept] 利用电涡流效应测量导体位移的技术，用于精密定位。
  - 电容位移传感 — [concept] 基于电容变化测量位移，具有高分辨率和稳定性。
  - 电涡流传感器 — [concept] 利用金属导体在交变磁场中产生的涡流效应来测量位移或位置的非接触式传感器，具有高灵敏度和纳米级分辨率。
  - 电容位移传感器 — [concept] 通过电容变化测量位移的高精度非接触传感器，适用于纳米级测量。
  - 电涡流位移传感器 — [concept] 利用电涡流效应测量导体目标位移的非接触式传感器，常用于高精度位置和振动检测。
  - 校准规范 — [concept] 对测量设备进行校准时应遵循的标准或技术文件，确保量值准确和可溯源。
  - 企业标准 — [concept] 由企业自行制定并发布的标准，用于规范其产品或生产流程，通常要求严于或等同于国家或行业标准。
  - 团体标准 — [concept] 由行业协会、学会等社会团体制定并发布的标准，供团体成员或社会自愿采用。
  - 国家标准 — [concept] 由国家标准化主管机构批准发布，在全国范围内统一实施的标准。
  - 电涡流转速、位移复合式传感器 — [concept] 能够同时测量转速和位移的复合型电涡流传感器，用于旋转机械的状态监测。
  - 位移传感器 — [concept] 用于测量物体位置变化或位移量的传感器，是精密定位系统的核心反馈元件。
  - 纳米级 — [concept] 尺寸或分辨率在纳米（10⁻⁹米）量级，代表超高精度水平。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。

---BEGIN DOCUMENT---
## 六、标准制定完整清单
表格1：
列包括：序号、标准名称、标准类别、标准号、发布日期、实施日期。
序号为1；标准名称为电涡流位移传感器；标准类别为企业标准；标准号为Q/JX12311-2022；发布日期为2022-12-31；实施日期为2022-12-31。
序号为2；标准名称为电容位移传感器；标准类别为企业标准；标准号为Q/JX12312-2022；发布日期为2022-12-31；实施日期为2022-12-31。
序号为3；标准名称为电涡流传感器状态校验仪校准规范；标准类别为国家标准；标准号为/；发布日期为2021-12-10；实施日期为2022-12-31。
序号为4；标准名称为电涡流转速、位移复合式传感器校准规范；标准类别为国家标准；标准号为MTC6-2023-03；发布日期为2023-06-13；实施日期为2025-06-30。
序号为5；标准名称为纳米技术-微纳米位移测量电涡流法；标准类别为国家标准；标准号为/；发布日期为初评审通过；实施日期为/。
序号为6；标准名称为纳米级电涡流位移传感器；标准类别为团体标准；标准号为T/AHMT 1-2025；发布日期为2025-09-19；实施日期为2025-09-19。
序号为7；标准名称为高精度传感器标定和测试技术规范 电涡流位移传感器；标准类别为团体标准；标准号为T/JQR 22-2026；发布日期为2026-04-27；实施日期为2026-05-04。
## 七、荣誉奖项完整清单
> 注：颁发日期中“1905-”为源文件原始数据，按原文保留。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
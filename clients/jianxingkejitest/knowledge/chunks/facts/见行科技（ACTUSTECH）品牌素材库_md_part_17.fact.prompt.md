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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 17]

Known glossary terms (reference these as subjects):
  - 位移传感器 — [concept] 用于测量物体位置变化或位移量的传感器，是精密定位系统的核心反馈元件。
  - 产学研 — [jargon] 产业界、高校和科研机构之间的科研合作机制，用于促进技术转化。

---BEGIN DOCUMENT---
## 八、研发团队
表格1：
列包括：项目、内容。
项目为团队背景；内容为核心研发团队均毕业中国科学技术大学，与中国科学技术大学、合肥工业大学、安徽大学相关技术领域实验室保持高度一致的产学研关系。。
项目为团队构成；内容为全职博士5人、兼职博士（高级职称）5人、硕士5人；平均年龄26岁。。
项目为团队经验；内容为十年以上位移传感器领域研发经验。。
项目为首席专家；内容为保密。
项目为技术指导；内容为保密。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
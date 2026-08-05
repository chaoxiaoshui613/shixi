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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 30]

Known glossary terms (reference these as subjects):
  - 压电螺钉 — [concept] 采用压电元件驱动的微小螺钉推进机构，能够产生纳米级位移，是压电式六足平台的一种驱动方式。
  - 谐振 — [concept] 系统在固有频率附近振幅急剧增大的现象；谐振频率决定运动平台能响应的最高动态频率。
  - 敏捷协作 — [concept] 借鉴敏捷方法论的组织协作方式，强调小步快跑、频繁反馈和跨团队同步。
  - 电涡流 — [concept] 导体在变化磁场中感应出的涡旋状电流；电涡流传感器利用该效应进行非接触式位移和距离测量。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。

---BEGIN DOCUMENT---
## 五、员工故事：双面人生系列（团队文化）
表格1：
列包括：人物、岗位、感悟金句。
人物为徐超；岗位为上位机软件开发；感悟金句为“我既能在0和1的世界里享受逻辑构建的乐趣，也能在柴米油盐里找到生活的慰藉。”。
人物为袁宏进；岗位为技术销售；感悟金句为“纳米之外，皆是人生。台球训练判断力，钓鱼培养耐心。”。
人物为都爽；岗位为压电螺钉生产与产品负责人；感悟金句为“在精密的物理世界与奔放的诗意世界之间，我找到了属于自己的‘谐振’频率。”。
人物为彭佳琪；岗位为人力（撰稿）；感悟金句为“从‘小家庭’到‘大家庭’，变的是数字，不变的是对梦想的追求。”。
人物为何俊杰；岗位为产品中心研发；感悟金句为“实验室里的深夜灯光，见证着我们的成长与蜕变。”。
人物为李浩宇；岗位为电涡流实习生；感悟金句为“薪火相传不是口号，是导师手把手的教学；守正创新是青年员工在传承中的初心。”。
人物为胡翀豪；岗位为战略支撑中心；感悟金句为“敏捷协作实验：73小时的审批马拉松成为历史标本。”。
人物为张棋瑞；岗位为战略支撑中心主任；感悟金句为“从棋手到园丁的领导力转型，信任不再是一句口号。”。
人物为王伟；岗位为一线销售；感悟金句为“一线员工的价值，不仅在于执行，更在于基于实战的真知灼见。”。
人物为高阿雪；岗位为HR；感悟金句为“偷懒的本质是高效的智慧：在混乱中梳理逻辑，在繁冗中优化流程。”。
人物为程小芳；岗位为HR（新员工）；感悟金句为“于细微处与组织同频：招聘的本质是寻找愿意与组织长期同行的伙伴。”。
人物为余洁敏；岗位为市场商务；感悟金句为“传感时代脉搏，用心链接价值。”。
人物为江玮；岗位为信息化；感悟金句为“信息化不是IT项目，而是管理革命的加速器。”。
人物为洪锦；岗位为董事会办公室（专利）；感悟金句为“高价值专利：高质量发展的隐形刻度。”。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
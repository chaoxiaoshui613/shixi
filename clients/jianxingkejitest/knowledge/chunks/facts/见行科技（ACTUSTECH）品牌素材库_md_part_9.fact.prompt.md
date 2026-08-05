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

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 9]

Known glossary terms (reference these as subjects):
  - 温漂 — [concept] 温度漂移，即环境温度变化引起测量或定位结果偏移的现象；在宽温区应用中需要通过建模与算法补偿。
  - 压电马达 — [concept] 利用压电元件逆压电效应产生微幅振动并转化为宏观运动的电机，具有结构简单、精度高、无电磁干扰等特点。
  - 差动位移传感器 — [concept] 采用差分结构测量位移的传感器，可抑制共模干扰和环境漂移，提高测量分辨率与稳定性。
  - 电容传感器 — [concept] 利用极板间电容变化测量微小位移的传感器，分辨率高、稳定性好，常作为精密平台的内部位置反馈元件。
  - 压电泵 — [concept] 利用压电元件振动改变泵腔容积，从而驱动液体定向流动的微型泵，结构紧凑且易于精密控制。
  - 压电螺杆泵 — [concept] 由压电驱动旋转螺杆实现精密液体输送的泵，适合微量、高精度液体传输场景。
  - 压电驱动器 — [concept] 以压电材料为核心、能输出位移或力的执行器，包括压电马达、促动器等多种形式。
  - 模拟乘法器 — [concept] 输出与两个模拟输入信号乘积成正比的电子电路，常用于信号调制、解调和传感器信号调理。
  - 冲击式压电旋转马达 — [concept] 通过压电元件产生冲击力驱动转子间歇旋转的压电马达，适合小步距角度精密驱动。
  - 惯性直线压电马达 — [concept] 依靠压电元件的快速变形和惯性冲击产生直线步进运动的马达，常用于直线微位移平台。
  - 同步冲击压电马达 — [concept] 多个压电元件同步施加冲击力，使动子产生步进或连续运动的马达，输出力和工作稳定性较单冲击方式更高。
  - 平动齿轮传动 — [concept] 通过平动而非旋转的齿轮啮合实现运动和力传递的机构，可减小背隙、降低磨损并提高传动精度。
  - 非接地目标板 — [concept] 指电容传感器中未连接大地的目标电极，需要采用浮动或特殊电路进行测量。
  - 位移传感器 — [concept] 用于测量物体位置变化或位移量的传感器，是精密定位系统的核心反馈元件。
  - 谐振 — [concept] 系统在固有频率附近振幅急剧增大的现象；谐振频率决定运动平台能响应的最高动态频率。
  - 压电 — [concept] 某些材料受机械应力时产生电荷、或受电场作用时产生形变的特性，压电传感器利用此效应实现测量或能量转换。

---BEGIN DOCUMENT---
### 5.1 专利清单（54项）
表格1：
列包括：序号、专利类型、发明名称、申请号/授权号。
序号为1；专利类型为发明；发明名称为一种直线压电马达；申请号/授权号为ZL201710493979.4。
序号为2；专利类型为发明；发明名称为一种冲击式压电旋转马达；申请号/授权号为ZL201810638878.6。
序号为3；专利类型为发明；发明名称为一种惯性直线压电马达；申请号/授权号为ZL201811049645.9。
序号为4；专利类型为发明；发明名称为一种谐振型惯性冲压式压电马达；申请号/授权号为ZL201910230949.3。
序号为5；专利类型为发明；发明名称为一种由合成方波驱动的直线压电马达；申请号/授权号为ZL201910230966.7。
序号为6；专利类型为发明；发明名称为基于模拟乘法器的传感器电路温漂的自校正电路；申请号/授权号为ZL201910265208.9。
序号为7；专利类型为发明；发明名称为一种惯性旋转压电马达；申请号/授权号为ZL201910265851.1。
序号为8；专利类型为发明；发明名称为一种工作在工频下的谐振式压电泵；申请号/授权号为ZL201910303888.9。
序号为9；专利类型为发明；发明名称为一种旋转压电驱动器；申请号/授权号为ZL201910721798.1。
序号为10；专利类型为发明；发明名称为一种同步冲击压电马达；申请号/授权号为ZL201911375792.X。
序号为11；专利类型为发明；发明名称为一种利用平动齿轮传动的压电电机；申请号/授权号为ZL202011291761.9。
序号为12；专利类型为发明；发明名称为一种双向惯性直线压电马达；申请号/授权号为ZL202011369569.7。
序号为13；专利类型为发明；发明名称为一种用于精密液体传输的压电螺杆泵；申请号/授权号为ZL202011468280.0。
序号为14；专利类型为发明；发明名称为一种易于实现高精度安装的差动位移传感器；申请号/授权号为ZL202111514176.5。
序号为15；专利类型为发明；发明名称为一种可测量非接地目标板的电容传感器；申请号/授权号为ZL202210309561.4。
序号为16；专利类型为发明；发明名称为一种压电驱动装置；申请号/授权号为ZL202510422224.X。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
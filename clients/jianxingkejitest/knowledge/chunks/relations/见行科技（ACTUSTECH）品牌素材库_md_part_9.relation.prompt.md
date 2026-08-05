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
6. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 见行科技（ACTUSTECH）品牌素材库.md [part 9]

Known glossary terms (extract relations ONLY between these):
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
  - 精密液体传输 — [term] 自动从事实抽取创建（作为目标）: 压电螺杆泵 → used_in
  - 高精度安装 — [term] 自动从事实抽取创建（作为目标）: 差动位移传感器 → has_capability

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

Extract concept relations. Return ONLY valid JSON per the schema.
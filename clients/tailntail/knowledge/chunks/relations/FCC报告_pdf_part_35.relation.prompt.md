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

Document: FCC报告.pdf [part 35]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - PASS — [concept] 通过，测试结果判定
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Quasi-peak — [concept] aliases=QP,Quasi-Peak,准峰值 准峰值检波器，用于电磁兼容测试中的峰值检测模式
  - Correct — [concept] 测试中用于修正测量值的校正因子，单位为dB
  - RH — [concept] aliases=RelativeHumidity,相对湿度 相对湿度，指空气中水蒸气含量的百分比
  - Pol — [concept] 极性字段，表示测试极性
  - PEAK — [concept] 峰值，测量参数之一
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - Detector — [concept] 检波器类型字段，表示使用的检波方式
  - Level — [concept] 电平字段，表示测量电平值
  - Horizontal — [concept] 水平极化方向，天线极化方式之一
  - Distance — [concept] 测试距离，通常为3米
  - 3m — [concept] 3米，测试距离
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - 19.06:43.50-24.44 — [contact] aliases=19.06 公开联系方式：19.06=43.50-24.44

---BEGIN DOCUMENT---
## PASS.
上文：ng Level为1.00；Correct Factor为18.06；Measure- ment为19.06；Limit为43.50-24.44；第8列为QP。
表格3：
列包括：Test Model、P9-K-1、Test Mode、Mode 1。
Test Model为Environmental Conditions；P9-K-1为21.5℃, 67.5% RH；Test Mode为Detector Function；Mode 1为Quasi-peak。
Test Model为Pol；P9-K-1为Horizontal；Test Mode为Distance；Mode 1为3m。
Test Model为Test Engineer；P9-K-1为kelly chen。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
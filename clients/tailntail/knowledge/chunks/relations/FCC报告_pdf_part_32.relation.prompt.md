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

Document: FCC报告.pdf [part 32]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - PASS — [concept] 通过，测试结果判定
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Quasi-peak — [concept] aliases=QP,Quasi-Peak,准峰值 准峰值检波器，用于电磁兼容测试中的峰值检测模式
  - MHz — [concept] 兆赫兹，频率单位
  - Reading — [concept] 测试中读取的原始测量值，单位为dBuV
  - Correct — [concept] 测试中用于修正测量值的校正因子，单位为dB
  - RH — [concept] aliases=RelativeHumidity,相对湿度 相对湿度，指空气中水蒸气含量的百分比
  - Pol — [concept] 极性字段，表示测试极性
  - PEAK — [concept] 峰值，测量参数之一
  - dB — [acronym] 分贝，增益或衰减单位
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - Detector — [concept] 检波器类型字段，表示使用的检波方式
  - Comment — [concept] 备注，指测试记录中的注释字段
  - Level — [concept] 电平字段，表示测量电平值
  - dBuV — [acronym] 微伏分贝，电压电平单位
  - Vertical — [concept] 垂直极化方向，天线极化方式之一
  - Horizontal — [concept] 水平极化方向，天线极化方式之一
  - Distance — [concept] 测试距离，通常为3米
  - Over — [concept] 超限值，指测量值与限值的差值
  - 3m — [concept] 3米，测试距离
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 11:23.5681 — [contact] aliases=11 公开联系方式：11=23.5681
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 11:24.5716 — [contact] aliases=11 公开联系方式：11=24.5716
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 11:221.3400 — [contact] aliases=11 公开联系方式：11=221.3400
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 11:2021-06-10 — [contact] aliases=11 公开联系方式：11=2021-06-10
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 21.73:40.00-18.27 — [contact] aliases=21.73 公开联系方式：21.73=40.00-18.27
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 22.15:43.50-21.35 — [contact] aliases=22.15 公开联系方式：22.15=43.50 -21.35
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 24.01:43.50-19.49 — [contact] aliases=24.01 公开联系方式：24.01=43.50-19.49
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - 19.06:43.50-24.44 — [contact] aliases=19.06 公开联系方式：19.06=43.50-24.44

---BEGIN DOCUMENT---
## PASS.
表格：Test Model P9-K-1 Test Mode Mode 1 Environmental Conditions 21.5℃, 67.5% RH Detector Function Quasi-peak Pol Vertical Distance 3m Test Engineer kelly chen
表格：No. Mk. Freq. Reading Level Correct Factor Measure- ment Limit Over MHz dBuV dB dBuV/m dB/m dB Detector Comment 1 32.2940 19.48 12.77 32.25 40.00 -7.75 QP 2 * 40.5621 20.45 12.91 33.36 40.00 -6.64 QP 3 63.4047 9.97 11.76 21.73 40.00-18.27 QP 4 139.9978 7.51 14.64 22.15 43.50 -21.35 QP 5 150.0104 9.00 15.01 24.01 43.50-19.49 QP 6 203.7611 1.00 18.06 19.06 43.50-24.44 QP
表格：Test Model P9-K-1 Test Mode Mode 1 Environmental Conditions 21.5℃, 67.5% RH Detector Function Quasi-peak Pol Horizontal Distance 3m Test Engineer kelly chen
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
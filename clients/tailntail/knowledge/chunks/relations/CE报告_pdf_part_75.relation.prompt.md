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

Document: CE报告.pdf [part 75]

Known glossary terms (extract relations ONLY between these):
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Immunity — [concept] 抗扰度（EMC测试中的抗扰项目）
  - Applicant — [concept] 申请方，表格中记录申请方信息的标签
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - SurgeInputa.c.powerports — [concept] aliases=Surge 浪涌（交流电源端口）抗扰度测试项目
  - PASS — [concept] 通过，测试结果判定
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - Pol — [concept] 极性字段，表示测试极性
  - NA — [acronym] 不适用标记
  - Polarity — [concept] 极性，测试记录中的字段标签
  - PhaseAngle — [concept] 相位角，测试记录中的字段标签
  - Temperature — [concept] 温度，测试环境参数之一
  - Humidity — [concept] 湿度，测试环境参数之一
  - Criterion — [concept] 判定准则，静电放电测试中记录合格判据的标签
  - Note — [concept] 备注，用于补充说明测试细节
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - L-PE — [concept] 火线与保护接地线之间的测试
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - Phase — [concept] 相位测试模式，表示在相线上进行测量
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - Unit — [concept] 测试项目的单位标识
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
## A.4 Voltage Fluctuation And Flicker Measurement
上文：Results为Note: HUT HUT HUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTHUTIUTHUTHUTHUT。
表格4：
列包括：Surge Immunity Test Result HU。
Surge Immunity Test Result HU为Standard；第2列为IEC 61000-4-5 EN 61000-4-5。
Surge Immunity Test Result HU为Applicant；第2列为Dongguan Eursin Pet Electionic Technology Co.,Ltd. M。
Surge Immunity Test Result HU为EUT；第2列为Msmart pet feeder；第3列为Temperature；第4列为I24.5℃。
Surge Immunity Test Result HU为M/N；第2列为三P9-K-1；第3列为Humidity；第4列为53.6%。
Surge Immunity Test Result HU为Test Mode；第2列为Mode 1 HUT；第3列为Criterion；第4列为B。
Surge Immunity Test Result HU为Test Engineer；第2列为kelly chen；第3列为Test Voltage；第4列为DC。
Surge Immunity Test Result HU为Location；第2列为Polarity；第3列为PhaseAngle；第4列为Numberof Pulse；第5列为Pulse Voltage(KV)；第6列为Result。
Surge Immunity Test Result HU为HUHUTHUT；第2列为+；第3列为90°；第4列为5；第5列为1.0；第6列为PASS；第7列为」。
Surge Immunity Test Result HU为A；第2列为270°；第3列为5；第4列为1.0；第5列为PASS。
Surge Immunity Test Result HU为HUTL-PEHUT。
第3列为Y。
Surge Immunity Test Result HU为三HUT。
第2列为V；第5列为T。
第3列为会。
Surge Immunity Test Result HU为Signal Line。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
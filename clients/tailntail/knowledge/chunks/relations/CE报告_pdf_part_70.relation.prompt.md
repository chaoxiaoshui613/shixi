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

Document: CE报告.pdf [part 70]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - ElectricalfasttransientEFT — [concept] aliases=EFT 电快速瞬变脉冲群抗扰度测试项目
  - PASS — [concept] 通过，测试结果判定
  - PerformanceCriteria — [concept] aliases=Performancecriterion 性能判据，用于评估设备在电磁兼容测试中的性能等级
  - Criterion — [concept] 判定准则，静电放电测试中记录合格判据的标签
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - Levels — [concept] 等级，指测试中施加的电压等级。
  - Passed — [concept] 通过，表示测试结果符合要求。
  - Fail — [concept] 失败，表示测试结果不符合要求。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - Level — [concept] 电平字段，表示测量电平值
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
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
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
## A.4 Voltage Fluctuation And Flicker Measurement
上文：ectrostatic Discharge Test Results为Front；第3列为č；第6列为ė；第9列为ć；第12列为ė；第18列为A；第19列为B。
Electrostatic Discharge Test Results为Back；第3列为ć；第6列为č；第9列为ć；第12列为X；第15列为□；第18列为A；第19列为B。
Electrostatic Discharge Test Results为Left；第3列为ć；第6列为ė；第9列为ė；第12列为ė；第18列为A；第19列为B。
Electrostatic Discharge Test Results为Right；第3列为X；第6列为ć；第8列为ć；第10列为ć；第13列为□；第16列为A；第17列为B。
Electrostatic Discharge Test Results为Top；第3列为ė；第6列为ć；第8列为ć；第9列为ė；第12列为□；第14列为A；第15列为B。
Electrostatic Discharge Test Results为Bottom；第2列为č；第4列为ė；第5列为ė；第6列为ć；第8列为□；第9列为A；第10列为B。
Electrostatic Discharge Test Results为Contact Discharge。
Electrostatic Discharge Test Results为Test Points；第2列为Test；第3列为Levels；第4列为Results。
Electrostatic Discharge Test Results为± 2 kV；第2列为±4 kV；第3列为Passed；第4列为Fail；第5列为PerformanceCriterion。
Electrostatic Discharge Test Results为Front；第4列为ć；第7列为ė；第10列为ė；第16列为A；第17列为B。
Electrostatic Discharge Test Results为Back；第4列为ć；第7列为ė；第10列为č；第16列为A；第17列为B。
Electrostatic Discharge Test Results为Left；第4列为ć；第7列为č；第10列为č；第13列为□；第15列为A；第16列为B。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
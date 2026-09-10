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

Document: CE报告.pdf [part 78]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - PASS — [concept] 通过，测试结果判定
  - Simulator — [product] 模拟器，用于产生特定干扰信号的测试设备
  - CDN — [acronym] aliases=couplinganddecouplingdevice 耦合去耦网络（Coupling and Decoupling Network）的缩写
  - EMTEST — [product] 电磁兼容测试的缩写形式，指电磁兼容性测试
  - FRANKONIA — [product] 弗兰科尼亚，测试设备制造商名称
  - Remark — [concept] 测试记录中的备注列，用于标注检测器类型
  - NA — [acronym] 不适用标记
  - CIT-10 — [product] 模拟器型号，由FRANKONIA制造
  - CDN-M2 — [product] 耦合去耦网络型号，由EMTEST制造
  - CDN-M3 — [product] 耦合去耦网络型号，由EMTEST制造
  - Note — [concept] 备注，用于补充说明测试细节
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - CadmiumCd — [concept] aliases=Cd 镉，一种重金属元素，RoHS限制物质之一
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
## A.4 Voltage Fluctuation And Flicker Measurement
上文：urrents Susceptibility Test Results为0.15~230；第2列为AC Mains；第3列为3V；第4列为A；第5列为PASS。
Injected Currents Susceptibility Test Results为Remark: HUT HUHUT H HUT HU1. Modulation Signal:1kHz 80% AM2. Measurement Equipment :Simulator: CIT-10 (FRANKONIA)CDN : CDN-M2 (SWITZERLAND EMTEST)CDN-M3 (SWITZERLAND EMTEST)。
Injected Currents Susceptibility Test Results为Note:HUT HUT HUT HUT HUT HUTHUT HUTHUTHUTHUT HUT HUTHUT HUT HUT HUTHUTHUTHUT HUT HHUT HUT HUT HUTHUTHUT HUT HUT 1HUTHUT HUT HUT HHUT HUTHUT HUT HUT HUT HUT HHUT HUT HUT FHUT HUT HHUT。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: FCC报告.pdf [part 18]

Known glossary terms (extract relations ONLY between these):
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Quasi-peak — [concept] aliases=QP,Quasi-Peak,准峰值 准峰值检波器，用于电磁兼容测试中的峰值检测模式
  - Average — [concept] aliases=AVG,平均值 平均值检测器，用于电磁兼容测量中的平均值检测模式
  - MHz — [concept] 兆赫兹，频率单位
  - Line — [concept] 电源线测试模式，表示在电源线上进行测量
  - PEAK — [concept] 峰值，测量参数之一
  - dB — [acronym] 分贝，增益或衰减单位
  - Note — [concept] 备注，用于补充说明测试细节
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - Level — [concept] 电平字段，表示测量电平值
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
## 3.1.3.Test Standard
表格：H Frequency(MHz) Limit (dBμV) Quasi-peak Level Average Level 0.15 ～ 0.50 66.0~56.0* 56.0~46.0* 0.50 ～ 5.00 56.0 46.0 5.00 ～ 30.00 60.0 50.0 NOTE1-The lower limit shall apply at the transition frequencies. HUTNOTE2-The limit decreases linearly with the logarithm of thefrequency in the range 0.15MHz to 0.50MHz.
表格1：
列包括：H Frequency(MHz)、Limit (dBμV)。
H Frequency(MHz)为Quasi-peak Level；Limit (dBμV)为Average Level。
H Frequency(MHz)为0.15；Limit (dBμV)为～；第3列为0.50；第4列为66.0~56.0*；第5列为56.0~46.0*。
H Frequency(MHz)为0.50；Limit (dBμV)为～；第3列为5.00；第4列为56.0；第5列为46.0。
H Frequency(MHz)为5.00；Limit (dBμV)为～；第3列为30.00；第4列为60.0；第5列为50.0。
H Frequency(MHz)为NOTE1-The lower limit shall apply at the transition frequencies. HUTNOTE2-The limit decreases linearly with the logarithm of thefrequency in the range 0.15MHz to 0.50MHz.。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
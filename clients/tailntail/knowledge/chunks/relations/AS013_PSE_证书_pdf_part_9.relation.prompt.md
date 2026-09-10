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

Document: AS013 PSE 证书.pdf [part 9]

Known glossary terms (extract relations ONLY between these):
  - DENAN — [acronym] aliases=DENANLaw,ElectricalApplianceandMaterialSafetyLaw,電気用品安全法 日本《电气用品安全法》的英文缩写，规范电气产品的安全标准。
  - StatementofConformityAssessment — [concept] aliases=適合性同等検查合格書 符合性评估声明，用于证明产品符合特定安全法规的正式文件。
  - 定格入力电压 — [concept] aliases=Ratedinputvoltage 额定输入电压，指设备设计时规定的输入电压范围。
  - 入力侧の定格容量 — [concept] aliases=RatedInputCapacityVA 输入侧的额定容量，以伏安（VA）为单位表示。
  - 定格周波数 — [concept] aliases=RatedFrequency 额定频率，指设备设计时规定的电源频率。
  - 交流用端子 — [concept] aliases=ACTerminal 交流端子，用于连接交流电源的端子。
  - 直流定格电压 — [concept] aliases=RatedDCVoltage 额定直流电压，指设备设计时规定的直流电压值。
  - 变压器 — [concept] aliases=Transformer 变压器，用于改变电压的电气设备。
  - 変圧器の巻線の絶縁の種類 — [concept] aliases=InsulationclassofTransformerwinding 变压器绕组的绝缘等级分类。
  - 直流電圧の調整装置 — [concept] aliases=D.C.voltageadjustingmechanism 直流电压调节装置，用于调整直流输出电压。
  - 回路の保護機構 — [concept] aliases=Circuitprotectiondevice 电路保护装置，用于保护电路免受异常电流或电压的损害
  - 二重絶縁 — [concept] aliases=Doubleinsulation 双重绝缘，一种安全防护措施，提供两层绝缘保护
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - NA — [acronym] 不适用标记
  - L — [concept] 火线
  - N — [concept] 零线
  - 50Hz — [concept] 50赫兹，电源频率
  - 60Hz — [concept] 60赫兹，电源频率
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
# DENAN STATEMENT OF CONFORMITY ASSESSMENT電気用品安全法適合性同等検查合格書
上文：器利用のもの(Coupling device) 二重絶縁 (Double insulation) 施してあるもの(With double insulation)
表格1：
列包括：Factor 要素、Classification 区分。
Factor 要素为定格入力电压(Rated input voltage)；Classification 区分为125V以下のもの (125V or less)125Vを超えるもの (Exceeding 125V)。
Factor 要素为入力侧の定格容量(Rated Input Capacity(VA))；Classification 区分为20VAを超え30VA以下のもの(Exceeding 20VA, and less thanor equal to 30VA)。
Factor 要素为定格周波数（変圧器を有するものの場合に限る）(Rated Frequency (Limited to those with transformer))；Classification 区分为50Hzのもの(50Hz)60Hzのもの(60Hz)。
Factor 要素为交流用端子(AC Terminal)；Classification 区分为ないもの(Without A.C. terminal)。
Factor 要素为直流定格电压(Rated DC Voltage)；Classification 区分为15V以下のもの(15V or less)。
Factor 要素为变压器(Transformer)；Classification 区分为あるもの(With transformer)。
Factor 要素为変圧器の巻線の絶縁の種類(Insulation class of Transformerwinding)；Classification 区分为B種のもの(Class B)。
Factor 要素为直流電圧の調整装置(D.C. voltage adjusting mechanism)；Classification 区分为ないもの(Without adjusting mechanism)。
Factor 要素为回路の保護機構(Circuit protection device)；Classification 区分为あるもの(With circuit protection device)。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
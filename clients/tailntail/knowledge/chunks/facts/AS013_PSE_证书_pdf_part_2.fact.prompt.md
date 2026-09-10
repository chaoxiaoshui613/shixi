You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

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
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like.
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. For an explicit public contact endpoint written as 'label: value', emit a has_contact fact. Keep the label and exact value together as the object; contact endpoints may become entities.
   Only an explicit public contact endpoint written as 'label: value' may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
6. Only extract facts with clear supporting text — don't invent
7. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: AS013 PSE 证书.pdf [part 2]

Known glossary terms (reference these as subjects):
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
  - 器体スイッチ — [concept] aliases=Bodyswitch 设备本体上的开关，用于控制电路通断
  - 器体スイッチの操作の方式 — [concept] aliases=Switchingoperationofbodyswitch 设备本体开关的操作方式，如手动或自动等
  - 器体スイッチの接点の材料 — [concept] aliases=Bodyswitchcontactmaterials 设备本体开关接点所使用的材料
  - 外郭の材料 — [concept] aliases=Outercasematerials 外壳材料，指设备外壳所用的材质。
  - 用途 — [concept] aliases=Application 设备的用途分类，如电池充电用或其他用途
  - 電源電線と器体との接続の方式 — [concept] aliases=Methodofattachingpowersupplycord 电源线与设备本体之间的连接方式
  - 二重絶縁 — [concept] aliases=Doubleinsulation 双重绝缘，一种安全防护措施，提供两层绝缘保护
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - NA — [acronym] 不适用标记
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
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
Factor 要素为器体スイッチ(Body switch)；Classification 区分为ないもの(Without body switch)。
Factor 要素为器体スイッチの操作の方式(Switching operation of bodyswitch)；Classification 区分为非該当(N/A)。
Factor 要素为器体スイッチの接点の材料(Body switch contact materials)；Classification 区分为非該当(N/A)。
Factor 要素为外郭の材料(Outer case materials)；Classification 区分为合成樹脂のもの(Plastic)。
Factor 要素为用途(Application)；Classification 区分为電池充電用のもの(For battery chargers)その他のもの(Others)。
Factor 要素为電源電線と器体との接続の方式 (Method of attaching powersupply cord)；Classification 区分为接続器利用のもの(Coupling device)。
Factor 要素为二重絶縁 (Double insulation)；Classification 区分为施してあるもの(With double insulation)。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
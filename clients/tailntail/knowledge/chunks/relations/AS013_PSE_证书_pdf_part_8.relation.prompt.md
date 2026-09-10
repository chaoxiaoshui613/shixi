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

Document: AS013 PSE 证书.pdf [part 8]

Known glossary terms (extract relations ONLY between these):
  - DENAN — [acronym] aliases=DENANLaw,ElectricalApplianceandMaterialSafetyLaw,電気用品安全法 日本《电气用品安全法》的英文缩写，规范电气产品的安全标准。
  - StatementofConformityAssessment — [concept] aliases=適合性同等検查合格書 符合性评估声明，用于证明产品符合特定安全法规的正式文件。
  - 变压器 — [concept] aliases=Transformer 变压器，用于改变电压的电气设备。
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
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - NA — [acronym] 不适用标记
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称

---BEGIN DOCUMENT---
# DENAN STATEMENT OF CONFORMITY ASSESSMENT電気用品安全法適合性同等検查合格書
上文：の巻線の絶縁の種類(Insulation class of Transformerwinding) B種のもの(Class B) 直流電圧の調整装置(D.
C.
voltage adjusting mechanism) ないもの(Without adjusting mechanism) 回路の保護機構(Circuit protection device) あるもの(With circuit protection device) 器体スイッチ(Body switch) ないもの(Without body switch) 器体スイッチの操作の方式(Switching operation of bodyswitch) 非該当(N/A) 器体スイッチの接点の材料(Body switch contact materials) 非該当(N/A) 外郭の材料(Outer case materials) 合成樹脂のもの(Plastic) 用途(Application) 電池充電用のもの(For battery chargers)その他のもの(Others) 電源電線と器体との接続の方式 (Method of attaching powersupply cord) 接続器利用のもの(Coupling device) 二重絶縁 (Double insulation) 施してあるもの(With double insulation)
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
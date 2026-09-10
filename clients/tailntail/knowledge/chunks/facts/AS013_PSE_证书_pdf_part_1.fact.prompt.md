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

Document: AS013 PSE 证书.pdf [part 1]

Known glossary terms (reference these as subjects):
  - PSE证书 — [product] aliases=DENANStatementofConformityAssessment,PSEMark,PSEマーク,適合性同等検査合格書 日本电气用品安全法（DENAN）下的符合性评估证书，证明产品符合日本电气用品安全要求。
  - DENAN — [acronym] aliases=DENANLaw,ElectricalApplianceandMaterialSafetyLaw,電気用品安全法 日本《电气用品安全法》的英文缩写，规范电气产品的安全标准。
  - StatementofConformityAssessment — [concept] aliases=適合性同等検查合格書 符合性评估声明，用于证明产品符合特定安全法规的正式文件。
  - DENANTechnicalRequirements — [concept] aliases=電気用品の技術基準 日本电气用品安全法下的技术基准，规定产品必须满足的安全和性能要求。
  - EnforcementRegulationsAppendix4 — [concept] aliases=電気用品安全法施行規則別表第四 日本电气用品安全法施行规则附录四，列出具体的技术要求。
  - ConformityAssessmentBody — [concept] aliases=検查機関,検査機関,適合性評価機関 负责执行产品符合性评估的机构，如UL Japan。
  - Guangdong — [concept] 广东省，中国的一个省份，包含深圳市。
  - China — [concept] 中国，相关公司所在的国家。
  - 特定電気用品 — [concept] aliases=SpecifiedProducts 日本经济产业省指定的特定电气用品类别
  - 技術基準 — [concept] aliases=TechnicalRequirements 电气用品安全法规定的技术标准
  - 型式の区分 — [concept] aliases=TypeClassification 电气产品的型式分类，用于认证范围界定
  - 製品認証課 — [concept] 负责产品认证的部门
  - 合格書番号 — [concept] aliases=StatementNo 证书编号
  - 発行年月日 — [concept] aliases=IssueDate 证书发行日期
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
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Applicant — [concept] 申请方，表格中记录申请方信息的标签
  - Factory — [concept] 工厂字段标签。
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - NA — [acronym] 不适用标记
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - 50Hz — [concept] 50赫兹，电源频率
  - 60Hz — [concept] 60赫兹，电源频率
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - Unit — [concept] 测试项目的单位标识
  - PSE — [acronym] 日本电气用品安全认证，一种国际产品认证类型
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
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
# DENAN STATEMENT OF CONFORMITY ASSESSMENT電気用品安全法適合性同等検查合格書
合格書番号/Statement No.発行年月日/ssue Date有効年月日/Expiration Date改版年月日/Revise date
試験報告書番号/Test Report No.客先/Representative
申請者/Applicant
製造工場/Factory
電気用品名/Product Name型式の区分/Type classification適用試験規格/Standards Used
適合性検查の方法/ConformityAssessment Methods
PSEマークIPSE Mark
UL Japan
検查機関/Conformity Assessment
Body 発行者/lssued by
TKY061119-AC 19 11 006 2019/11/06(年/月/日) 2024/10/05(年/月/日) 非該当/N/A
4789195273.1 issued on 2019/10/30 
Shenzhen Xin YiJia Electronics Co Ltd 
201, No. 18, Minfu Road, Sha Tou Industrial Park, Sha Tou Community, Sha Jing Street, Baoan District, Shenzhen City, Guangdong, China. Shenzhen Andsmps Electronic Technology Co., Ltd. 
201, No. 18, Minfu Road, Sha Tou Industrial Park, Sha Tou Community, Sha Jing Street, Baoan District, Shenzhen City, Guangdong, China. Shenzhen Andsmps Electronic Technology Co., Ltd. 
201, No. 18, Minfu Road, Sha Tou Industrial Park, Sha Tou Community, Sha Jing Street, Baoan District, Shenzhen City, Guangdong, China. 
DC Power Supply Unit / 直流電源装置
添付1参照/ Refer to Attachment 1
Interpretation of DENAN Technical Requirements Ministerial Ordinance Appendix 12 / 「電気用品 
の技術上の基準を定める省令の解釈」別表第十二: J62368-1(H30), Interpretation of DENAN 
Technical Requirements Ministerial Ordinance Appendix 12 /「電気用品の技術上の基準を定める 
省令の解釈」別表第十二:J55032(H29) 
DENAN Technical Requirements & Enforcement Regulations Appendix 4 
電気用品の技術基準及び電気用品安全法施行規則別表第四
Representative sample(s) of the Specified Product(s) (as defined by the Japan's Ministry of Economy, Trade andIndustry) and the factory have been found to comply with Technical Requirements stipulated in Paragraph 1 ofArticle 8 of the Electrical Appliance and Material Safety Law and the requirerents stipulated by the MinisterialOrdinance in Paragraph 2 of Article 9 of the Law (limited to inspections relating to Item 2 of Paragraph 1 ofArticle 9 of the Law) by the Conformity Assessment Body as listed below: 特定電気用品(経済産業省の定めたもの）の供試品及び工場が電気用品安全法第8条第1項に規定する技術基準及び同法第9条第2項の経済産業省令で定める基準(法第9条第1項第2号に係る検査に係るものに限る)に適合していることを下記の検査機関が確認しました。
This DENAN Staternent of Conformity Assessment does not indicate acceptability of the product(s) for Listing, Classification or Recognition by UL LLC or any other certifications or marks authorized by UL LLC or its affiliates, Products marked with a PSE Mark and the CAB ID must comply with the DENAN Law / Standards.
この適合性同等検査合格書は製品のUレリスティング、クラシフィケーション、レコグニション、又はUL及び関連会社が承認する他の如何なる認証やマークを認定するものではありません。PSEマーク及び検査機関の略称を表示する製品は電気用品安全法及び技術基準に適合しなければなりません。
This DENAN Statement of Conformity Assessment has been issued based on the evaluation of submitted test samples of the Electrical Products, and does not indicate the fulfillment of the responsibility to confirm the conformnity to the Technical Requirements stipulated in Paragraph 1 of Article 8 of the Electrical Appliance and Material Safety Law for the Electrical Products in the sare Type Classification by the Applicant.
この適合性同等検査合格書は、提出された試験用の電気用品に関して評価を行った上で交付したものであり、同一の型式の区分にある電気用品について電気用品安全法第8条第1項に規定する技術基準適合確認の義務を履行したことを示すものではありません。
This DENAN Statement of Conformity Assessmnent is valid only for the attached scope of Type Classification or for combinations of the Type Classification.
この適合性同等検査合格書は、別紙に記載されている型式の区分の範囲内及び区分の組み合わせについてのみ有効です。
株式会社UL Japan
516-0021 三重県伊勢市朝熊町4383番326
製品認証課與野滋S10Shigeru Yono合格書番号/Statement No.
TKY061119-AC 19 11 006
発行年月日/Issue Date
2019/11/06(年/月/日)
添付1/Attachment 1
型式の区分/Type Classification
表格：Factor 要素 Classification 区分 定格入力电压(Rated input voltage) 125V以下のもの (125V or less)125Vを超えるもの (Exceeding 125V) 入力侧の定格容量(Rated Input Capacity(VA)) 20VAを超え30VA以下のもの(Exceeding 20VA, and less thanor equal to 30VA) 定格周波数（変圧器を有するものの場合に限る）(Rated Frequency (Limited to those with transformer)) 50Hzのもの(50Hz)60Hzのもの(60Hz) 交流用端子(AC Terminal) ないもの(Without A.C. terminal) 直流定格电压(Rated DC Voltage) 15V以下のもの(15V or less) 变压器(Transformer) あるもの(With transformer) 変圧器の巻線の絶縁の種類(Insulation class of Transformerwinding) B種のもの(Class B) 直流電圧の調整装置(D.C. voltage adjusting mechanism) ないもの(Without adjusting mechanism) 回路の保護機構(Circuit protection device) あるもの(With circuit protection device) 器体スイッチ(Body switch) ないもの(Without body switch) 器体スイッチの操作の方式(Switching operation of bodyswitch) 非該当(N/A) 器体スイッチの接点の材料(Body switch contact materials) 非該当(N/A) 外郭の材料(Outer case materials) 合成樹脂のもの(Plastic) 用途(Application) 電池充電用のもの(For battery chargers)その他のもの(Others) 電源電線と器体との接続の方式 (Method of attaching powersupply cord) 接続器利用のもの(Coupling device) 二重絶縁 (Double insulation) 施してあるもの(With double insulation)
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
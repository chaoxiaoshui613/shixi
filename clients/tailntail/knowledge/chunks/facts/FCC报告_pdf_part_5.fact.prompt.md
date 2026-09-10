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

Document: FCC报告.pdf [part 5]

Known glossary terms (reference these as subjects):
  - 用途 — [concept] aliases=Application 设备的用途分类，如电池充电用或其他用途
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - R&S — [acronym] aliases=Rohde&Schwarz 罗德与施瓦茨公司，测试设备制造商
  - SCHWARZBECK — [product] 施瓦茨贝克公司，测试设备制造商
  - FRANKONIA — [product] 弗兰科尼亚，测试设备制造商名称
  - Freq — [concept] aliases=Frequency 频率，指测试中测量的电磁信号频率
  - Limit — [concept] 标准规定的骚扰限值，单位为dBuV
  - Average — [concept] aliases=AVG,平均值 平均值检测器，用于电磁兼容测量中的平均值检测模式
  - MHz — [concept] 兆赫兹，频率单位
  - Remark — [concept] 测试记录中的备注列，用于标注检测器类型
  - PEAK — [concept] 峰值，测量参数之一
  - dB — [acronym] 分贝，增益或衰减单位
  - NA — [acronym] 不适用标记
  - WN — [concept] 测试配置标识
  - Note — [concept] 备注，用于补充说明测试细节
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - AUDIX — [product] EMI测试软件制造商
  - E3 — [product] AUDIX公司EMI测试软件的型号
  - HFrequencyMHz — [concept] aliases=FREQUENCYMHz 测试报告中的频率列标签，单位为MHz
  - Level — [concept] 电平字段，表示测量电平值
  - SIDTFRANKONIA — [product] 半电波暗室制造商
  - SAC-3M — [product] 3米半电波暗室型号
  - MF — [product] 定位控制器制造商
  - MF-7082 — [product] 定位控制器型号
  - VULB9163 — [product] 双锥对数周期天线型号
  - FSP40 — [product] 频谱分析仪的型号
  - BP-01M18G — [product] 宽带前置放大器的型号
  - RG142 — [product] 射频电缆的型号
  - SUHNER — [product] 高频射频电缆制造商
  - DISTANCEMeters — [concept] 距离（米），测量中仪器与设备之间的距离
  - Distance — [concept] 测试距离，通常为3米
  - 3m — [concept] 3米，测试距离
  - Measure-ment — [concept] aliases=Measurement 测量值，经过校正后的测量结果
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
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - VULB9163:9163-470 — [contact] aliases=VULB9163 公开联系方式：VULB9163=9163-470
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
  - 1925:2020-07-02 — [contact] aliases=1925 公开联系方式：1925=2020-07-02
  - FSP40:100503 — [contact] aliases=FSP40 公开联系方式：FSP40=100503
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - P190501:2020-07-01 — [contact] aliases=P190501 公开联系方式：P190501=2020-07-01
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
## 3.2.1. Test Equipment
表格：Item Equipment Manufacturer Model No. Serial No. Cal Date Due Date 1 EMI Test Software AUDIX E3 1 N/A N/A 2 3m Semi Anechoic Chamber SIDTFRANKONIA SAC-3M 03CH03-HY 2020-06-12 2021-06-11 3 Positioning Controller MF MF-7082 1 2020-06-12 2021-06-11 4 By-log Antenna SCHWARZBECK VULB9163 9163-470 2020-07-26 2021-07-25 5 Horn Antenna SCHWARZBECK BBHA 9120D 9120D-1925 2020-07-02 2021-07-01 6 EMI Test Receiver R&S ESR 7 101181 2020-06-12 2021-06-11 7 RS SPECTRUM ANALYZER R&S FSP40 100503 2020-11-22 2021-11-21 8 Broadband Preamplifier 1 BP-01M18G P190501 2020-07-01 2021-06-30 9 RF Cable-R03m Jye Bao RG142 CB021 2020-06-12 2021-06-11 10 RF Cable-HIGH SUHNER SUCOFLEX 106 03CH03-HY 2020-06-12 2021-06-11
表格1：
列包括：Item、Equipment、Manufacturer、Model No.、Serial No.、Cal Date、Due Date。
Item为1；Equipment为EMI Test Software；Manufacturer为AUDIX；Model No.为E3；Serial No.为1；Cal Date为N/A；Due Date为N/A。
Item为2；Equipment为3m Semi Anechoic Chamber；Manufacturer为SIDTFRANKONIA；Model No.为SAC-3M；Serial No.为03CH03-HY；Cal Date为2020-06-12；Due Date为2021-06-11。
Item为3；Equipment为Positioning Controller；Manufacturer为MF；Model No.为MF-7082；Serial No.为1；Cal Date为2020-06-12；Due Date为2021-06-11。
Item为4；Equipment为By-log Antenna；Manufacturer为SCHWARZBECK；Model No.为VULB9163；Serial No.为9163-470；Cal Date为2020-07-26；Due Date为2021-07-25。
Item为5；Equipment为Horn Antenna；Manufacturer为SCHWARZBECK；Model No.为BBHA 9120D；Serial No.为9120D-1925；Cal Date为2020-07-02；Due Date为2021-07-01。
Item为6；Equipment为EMI Test Receiver；Manufacturer为R&S；Model No.为ESR 7；Serial No.为101181；Cal Date为2020-06-12；Due Date为2021-06-11。
Item为7；Equipment为RS SPECTRUM ANALYZER；Manufacturer为R&S；Model No.为FSP40；Serial No.为100503；Cal Date为2020-11-22；Due Date为2021-11-21。
Item为8；Equipment为Broadband Preamplifier；Manufacturer为1；Model No.为BP-01M18G；Serial No.为P190501；Cal Date为2020-07-01；Due Date为2021-06-30。
Item为9；Equipment为RF Cable-R03m；Manufacturer为Jye Bao；Model No.为RG142；Serial No.为CB021；Cal Date为2020-06-12；Due Date为2021-06-11。
Item为10；Equipment为RF Cable-HIGH；Manufacturer为SUHNER；Model No.为SUCOFLEX 106；Serial No.为03CH03-HY；Cal Date为2020-06-12；Due Date为2021-06-11。
## 3.2.2. Block Diagram of Test Setup
Below 1GHz
Above 1GHz
## 3.2.3. Radiated Emission Limit (Class B)
表格：FREQUENCYMHz DISTANCEMeters FIELD STRENGTHS LIMIT μV/m dB(μV)/m 30~88 3 100 40 88~216 3 150 43.5 216~960 3 200 46 960~1000 3 500 54 Remark: (1) Emission level (dB)μV = 20 log Emission level μV/m(2) The smaller limit shall apply at the cross point between twofrequency bands.(3) Distance is the distance in meters between the measuringinstrument, antenna and the closest point of any part of thedevice or system. Limits for Radiated Emission Above 1GHz Frequency(MHz) Distance(Meters) Peak Limit(dBμV/m) Average Limit(dBμV/m) 1000~3000 3 70 42~35 3000~6000 3 74 42 ***Note: The lower limit applies at the transition frequency.
表格1：
列包括：FREQUENCYMHz、DISTANCEMeters、FIELD STRENGTHS LIMIT。
FREQUENCYMHz为μV/m；DISTANCEMeters为dB(μV)/m。
FREQUENCYMHz为30~88；DISTANCEMeters为3；FIELD STRENGTHS LIMIT为100；第4列为40。
FREQUENCYMHz为88~216；DISTANCEMeters为3；FIELD STRENGTHS LIMIT为150；第4列为43.5。
FREQUENCYMHz为216~960；DISTANCEMeters为3；FIELD STRENGTHS LIMIT为200；第4列为46。
FREQUENCYMHz为960~1000；DISTANCEMeters为3；FIELD STRENGTHS LIMIT为500；第4列为54。
FREQUENCYMHz为Remark: (1) Emission level (dB)μV = 20 log Emission level μV/m(2) The smaller limit shall apply at the cross point between twofrequency bands.(3) Distance is the distance in meters between the measuringinstrument, antenna and the closest point of any part of thedevice or system.。
FREQUENCYMHz为Limits for Radiated Emission Above 1GHz。
FREQUENCYMHz为Frequency(MHz)；DISTANCEMeters为Distance(Meters)；FIELD STRENGTHS LIMIT为Peak Limit(dBμV/m)；第4列为Average Limit(dBμV/m)。
FREQUENCYMHz为1000~3000；DISTANCEMeters为3；FIELD STRENGTHS LIMIT为70；第4列为42~35。
FREQUENCYMHz为3000~6000；DISTANCEMeters为3；FIELD STRENGTHS LIMIT为74；第4列为42。
FREQUENCYMHz为***Note: The lower limit applies at the transition frequency.。
## 3.2.4. EUT Configuration on Measurement
The following equipment are installed on Radiated Emission Measurement to meet the commission requirements and operating regulations in a manner which tends to maximize its emission characteristics in normal application.
## 3.2.5. Operating Condition of EUT
3.2.5.1. Setup the EUT as shown in Section 3.2.2.
3.2.5.2.Let the EUT work in test Mode 1 and measure it.
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
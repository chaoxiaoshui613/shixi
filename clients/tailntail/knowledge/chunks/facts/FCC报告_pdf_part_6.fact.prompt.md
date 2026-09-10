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

Document: FCC报告.pdf [part 6]

Known glossary terms (reference these as subjects):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Procedure — [concept] 测试程序
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - PASS — [concept] 通过，测试结果判定
  - Simulator — [product] 模拟器，用于产生特定干扰信号的测试设备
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
  - NA — [acronym] 不适用标记
  - WN — [concept] 测试配置标识
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - Levels — [concept] 等级，指测试中施加的电压等级。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - bandwidth — [concept] 带宽，测试接收机的设置参数
  - Detector — [concept] 检波器类型字段，表示使用的检波方式
  - Comment — [concept] 备注，指测试记录中的注释字段
  - Level — [concept] 电平字段，表示测量电平值
  - dBuV — [acronym] 微伏分贝，电压电平单位
  - turntable — [concept] 转台，用于放置EUT并旋转以确定最大发射电平的位置
  - Vertical — [concept] 垂直极化方向，天线极化方式之一
  - Horizontal — [concept] 水平极化方向，天线极化方式之一
  - Distance — [concept] 测试距离，通常为3米
  - Over — [concept] 超限值，指测量值与限值的差值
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
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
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
  - 21.76:40.00-18.24 — [contact] aliases=21.76 公开联系方式：21.76=40.00-18.24
  - 22.86:40.00-17.14 — [contact] aliases=22.86 公开联系方式：22.86=40.00-17.14
  - 12.59:40.00-27.41 — [contact] aliases=12.59 公开联系方式：12.59=40.00-27.41
  - 11.83:43.50-31.67 — [contact] aliases=11.83 公开联系方式：11.83=43.50-31.67
  - 16.04:43.50-27.46 — [contact] aliases=16.04 公开联系方式：16.04=43.50 -27.46
  - 19.16:46.00-26.84 — [contact] aliases=19.16 公开联系方式：19.16=46.00 -26.84

---BEGIN DOCUMENT---
## 3.2.6. Test Procedure
EUT and its simulators are placed on a turntable, which is 0.8 meter high above ground. The turntable can rotate 360 degrees to determine the position of the maximum emission level. EUT is set 3.0 meters away from the receiving antenna, which is mounted on a antenna tower. The antenna can be moved up and down between 1.0 meter and 4 meters to find out the maximum emission level. Broadband antenna (calibrated by-log antenna) is used as receiving antenna. Both horizontal and vertical polarization of the antenna is set on measurement. In order to find the maximum emission levels, all of the interface cables must be manipulated according to ANSI C63.4-2014 on radiated emission measurement.
The bandwidth of the EMI test receiver is set at 120kHz, 300kHz.
The frequency range from 30MHz to 1000MHz is checked.
## PASS.
表格：Test Model P9-K-1 Test Mode Mode 1 Environmental Conditions 21.5℃, 67.5% RH Detector Function Quasi-peak Pol Vertical Distance 3m Test Engineer kelly chen
表格：No. Mk. Freq. Reading Level Correct Factor Measure- ment Limit Over MHz dBuV dB dBuV/m dB/m dB Detector Comment 1 32.2940 19.48 12.77 32.25 40.00 -7.75 QP 2 * 40.5621 20.45 12.91 33.36 40.00 -6.64 QP 3 63.4047 9.97 11.76 21.73 40.00-18.27 QP 4 139.9978 7.51 14.64 22.15 43.50 -21.35 QP 5 150.0104 9.00 15.01 24.01 43.50-19.49 QP 6 203.7611 1.00 18.06 19.06 43.50-24.44 QP
表格：Test Model P9-K-1 Test Mode Mode 1 Environmental Conditions 21.5℃, 67.5% RH Detector Function Quasi-peak Pol Horizontal Distance 3m Test Engineer kelly chen
表格：No. Mk. Freq. Reading Level Correct Factor Measure- ment Limit Over MHz dBuV dB dBuV/m dB/m dB Detector Comment 1 31.9243 9.07 12.69 21.76 40.00-18.24 QP 40.8433 10.16 12.70 22.86 40.00-17.14 QP 3 63.4047 1.00 11.59 12.59 40.00-27.41 QP 4 121.3728 -2.48 14.31 11.83 43.50-31.67 QP 5 159.6325 0.38 15.66 16.04 43.50 -27.46 QP 6 235.0289 -1.06 20.22 19.16 46.00 -26.84 QP
表格1：
列包括：Test Model、P9-K-1、Test Mode、Mode 1。
Test Model为Environmental Conditions；P9-K-1为21.5℃, 67.5% RH；Test Mode为Detector Function；Mode 1为Quasi-peak。
Test Model为Pol；P9-K-1为Vertical；Test Mode为Distance；Mode 1为3m。
Test Model为Test Engineer；P9-K-1为kelly chen。
表格2：
列包括：No. Mk.、Freq.、Reading Level、Correct Factor、Measure- ment、Limit、Over。
Freq.为MHz；Reading Level为dBuV；Correct Factor为dB；Measure- ment为dBuV/m；Limit为dB/m；Over为dB；第8列为Detector Comment。
No. Mk.为1；Freq.为32.2940；Reading Level为19.48；Correct Factor为12.77；Measure- ment为32.25；Limit为40.00；Over为-7.75 QP。
No. Mk.为2 *；Freq.为40.5621；Reading Level为20.45；Correct Factor为12.91；Measure- ment为33.36；Limit为40.00；Over为-6.64；第8列为QP。
No. Mk.为3；Freq.为63.4047；Reading Level为9.97；Correct Factor为11.76；Measure- ment为21.73；Limit为40.00-18.27；第8列为QP。
No. Mk.为4；Freq.为139.9978；Reading Level为7.51；Correct Factor为14.64；Measure- ment为22.15；Limit为43.50 -21.35；第8列为QP。
No. Mk.为5；Freq.为150.0104；Reading Level为9.00；Correct Factor为15.01；Measure- ment为24.01；Limit为43.50-19.49；第8列为QP。
No. Mk.为6；Freq.为203.7611；Reading Level为1.00；Correct Factor为18.06；Measure- ment为19.06；Limit为43.50-24.44；第8列为QP。
表格3：
列包括：Test Model、P9-K-1、Test Mode、Mode 1。
Test Model为Environmental Conditions；P9-K-1为21.5℃, 67.5% RH；Test Mode为Detector Function；Mode 1为Quasi-peak。
Test Model为Pol；P9-K-1为Horizontal；Test Mode为Distance；Mode 1为3m。
Test Model为Test Engineer；P9-K-1为kelly chen。
表格4：
列包括：No. Mk. Freq.、Reading Level、Correct Factor、Measure- ment、Limit、Over。
No. Mk. Freq.为MHz；Reading Level为dBuV；Correct Factor为dB；Measure- ment为dBuV/m；Limit为dB/m；Over为dB；第7列为Detector；第8列为Comment。
No. Mk. Freq.为1 31.9243；Reading Level为9.07；Correct Factor为12.69；Measure- ment为21.76；Limit为40.00-18.24；第7列为QP。
No. Mk. Freq.为40.8433；Reading Level为10.16；Correct Factor为12.70；Measure- ment为22.86；Limit为40.00-17.14；第7列为QP。
No. Mk. Freq.为3 63.4047；Reading Level为1.00；Correct Factor为11.59；Measure- ment为12.59；Limit为40.00-27.41；第7列为QP。
No. Mk. Freq.为4 121.3728；Reading Level为-2.48；Correct Factor为14.31；Measure- ment为11.83；Limit为43.50-31.67；第7列为QP。
No. Mk. Freq.为5 159.6325；Reading Level为0.38；Correct Factor为15.66；Measure- ment为16.04；Limit为43.50 -27.46；第7列为QP。
No. Mk. Freq.为6 235.0289；Reading Level为-1.06；Correct Factor为20.22；Measure- ment为19.16；Limit为46.00 -26.84；第7列为QP。
# 4. EXTERNAL AND INTERNAL PHOTOS OF THE EUT
·THE END OF TEST REPORT
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
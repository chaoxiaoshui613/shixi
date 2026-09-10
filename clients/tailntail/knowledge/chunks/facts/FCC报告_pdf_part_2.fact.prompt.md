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

Document: FCC报告.pdf [part 2]

Known glossary terms (reference these as subjects):
  - Guangdong — [concept] 广东省，中国的一个省份，包含深圳市。
  - 用途 — [concept] aliases=Application 设备的用途分类，如电池充电用或其他用途
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - ElectromagneticCompatibility — [concept] aliases=EMC 电磁兼容性，指设备在电磁环境中正常工作且不产生干扰的能力
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - P9-K-2 — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-K-3 — [product] 附加型号，智能宠物喂食器的其他型号
  - PT03K — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-W-1 — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-W-2 — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-W-3 — [product] 附加型号，智能宠物喂食器的其他型号
  - PT03 — [product] 附加型号，智能宠物喂食器的其他型号
  - P9-V-1 — [product] 附加型号，智能宠物喂食器的其他型号
  - PT03V — [product] 附加型号，智能宠物喂食器的其他型号
  - PETOOL — [product] 被测设备的商标名称。
  - HUT.TEMC.00 — [concept] 测试报告表格编号
  - DC5V — [concept] 直流5伏电源规格，属于设备供电参数。
  - 1A — [concept] 1安培电流额定值
  - Positive — [concept] 测试结果为阳性（通过）
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Procedure — [concept] 测试程序
  - Address — [concept] 地址
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Applicant — [concept] 申请方，表格中记录申请方信息的标签
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - Factory — [concept] 工厂字段标签。
  - Fax — [concept] 传真
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - Revision — [concept] aliases=Revisions 修订版本
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - NA — [acronym] 不适用标记
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - HUT2012523-2F — [product] 本测试报告的报告编号。
  - Trademark — [concept] 商标字段标签。
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - FCC — [acronym] 美国联邦通信委员会认证，一种国际产品认证类型
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 11:23.5681 — [contact] aliases=11 公开联系方式：11=23.5681
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 11:24.5716 — [contact] aliases=11 公开联系方式：11=24.5716
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 11:221.3400 — [contact] aliases=11 公开联系方式：11=221.3400
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 11:2021-06-10 — [contact] aliases=11 公开联系方式：11=2021-06-10
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - TEL:0755-27999599 — [contact] aliases=TEL 公开联系方式：TEL=0755-27999599
  - FAX:0755-27999122 — [contact] aliases=FAX 公开联系方式：FAX=0755-27999122
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识
  - Telephone — [contact] 电话
  - Irence — [contact] 修订人Irence

---BEGIN DOCUMENT---
# FCC Part 15, Subpart B, Class B(sDoC)
表格：Report Reference No. ....: Date Of Issue... HUT2012523-2F May 22, 2021 Testing Laboratory Name .: Address.... Shenzhen HUT Testing Technology Co., Ltd 11F Baohe Building At The Intersection Of BaoAn Road And XiXiang Road BaoAn District ShenZhen City Testing Location/ Procedure. : Full application of Harmonised standards Partial application of Harmonised standards Other standard testing method Dongguan Eursin Pet Electionic Technology Co.,Ltd. Applicant's Name ...: Address... Room 301 building 3, No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province Test specification Standard... FCC Part 15,Subpart B,Class B(sDoC),ANSI C63.4-2014 Test Report Foem No.. HUT.TEMC.00 TRF Originator.... Test item Description......: SHENZHEN HUT TESTING TECHNOLOGY CO., LTD smart pet feeder Trademark..... Model and/or type reference...: petool P9-K-1,P9-K-2, P9-K-3, PT03K, HUT Rating(s).. P9-W-1, P9-W-2, P9-W-3, PT03, P9-V-1, PT03V DC5V, 1A Result........ Positive chen HUT HUT HUT Approved by（name+ Signature） ..... : W HUT SHNZH LTD .:May 22, 2021 HUT HUT
TESTIN
ECHNO
Pro
1
COLTD
SHENZH
表格：Test Report No. : HUT2012523-2F 三 May 22, 2021 Date of issue IUT
表格：Test Model : P9-K-1 EUT. : smart pet feeder Applicant... Address... Telephone. Fax. : Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province Manufacturer.. Address. Telephone.. Fax.. : Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province HUT Factory.. Address. Telephone.. : Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province
表格：Test Result Positive
The test report merely corresponds to the test sample. 
It is not permitted to copy extracts of these test result without the written permission of the test laboratory.
表格1：
列包括：Report Reference No. ....: Date Of Issue...、HUT2012523-2F May 22, 2021。
Report Reference No. ....: Date Of Issue...为Testing Laboratory Name .: Address....；HUT2012523-2F May 22, 2021为Shenzhen HUT Testing Technology Co., Ltd 11F Baohe Building At The Intersection Of BaoAn Road And XiXiang Road BaoAn District ShenZhen City。
Report Reference No. ....: Date Of Issue...为Testing Location/ Procedure. :；HUT2012523-2F May 22, 2021为Full application of Harmonised standards Partial application of Harmonised standards Other standard testing method Dongguan Eursin Pet Electionic Technology Co.,Ltd.。
Report Reference No. ....: Date Of Issue...为Applicant's Name ...: Address...；HUT2012523-2F May 22, 2021为Room 301 building 3, No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province。
Report Reference No. ....: Date Of Issue...为Test specification Standard...；HUT2012523-2F May 22, 2021为FCC Part 15,Subpart B,Class B(sDoC),ANSI C63.4-2014。
Report Reference No. ....: Date Of Issue...为Test Report Foem No..；HUT2012523-2F May 22, 2021为HUT.TEMC.00。
Report Reference No. ....: Date Of Issue...为TRF Originator.... Test item Description......:；HUT2012523-2F May 22, 2021为SHENZHEN HUT TESTING TECHNOLOGY CO., LTD smart pet feeder。
Report Reference No. ....: Date Of Issue...为Trademark..... Model and/or type reference...:；HUT2012523-2F May 22, 2021为petool P9-K-1,P9-K-2, P9-K-3, PT03K, HUT。
Report Reference No. ....: Date Of Issue...为Rating(s)..；HUT2012523-2F May 22, 2021为P9-W-1, P9-W-2, P9-W-3, PT03, P9-V-1, PT03V DC5V, 1A。
Report Reference No. ....: Date Of Issue...为Result........；HUT2012523-2F May 22, 2021为Positive chen。
HUT2012523-2F May 22, 2021为HUT HUT HUT。
Report Reference No. ....: Date Of Issue...为Approved by（name+ Signature） ..... :；HUT2012523-2F May 22, 2021为W HUT。
HUT2012523-2F May 22, 2021为SHNZH LTD .:May 22, 2021 HUT HUT。
表格2：
列包括：Test Report No. : HUT2012523-2F、三、May 22, 2021。
May 22, 2021为Date of issue IUT。
表格3：
列包括：Test Model : P9-K-1 EUT.、: smart pet feeder。
Test Model : P9-K-1 EUT.为Applicant... Address... Telephone. Fax.；: smart pet feeder为: Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province。
Test Model : P9-K-1 EUT.为Manufacturer.. Address. Telephone.. Fax..；: smart pet feeder为: Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province HUT。
Test Model : P9-K-1 EUT.为Factory.. Address. Telephone..；: smart pet feeder为: Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province。
表格4：
列包括：Test Result、Positive。
## Revision History
表格：Revision Issue Date Revisions Revised By 000 May 22, 2021 Initial Issue Irence
表格1：
列包括：Revision、Issue Date、Revisions、Revised By。
Revision为000；Issue Date为May 22, 2021；Revisions为Initial Issue；Revised By为Irence。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
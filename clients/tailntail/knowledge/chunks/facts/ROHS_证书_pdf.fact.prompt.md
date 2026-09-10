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

Document: ROHS 证书.pdf

Known glossary terms (reference these as subjects):
  - Guangdong — [concept] 广东省，中国的一个省份，包含深圳市。
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - PT03 — [product] 附加型号，智能宠物喂食器的其他型号
  - PT03V — [product] 附加型号，智能宠物喂食器的其他型号
  - PETOOL — [product] 被测设备的商标名称。
  - Address — [concept] 地址
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Applicant — [concept] 申请方，表格中记录申请方信息的标签
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - Fax — [concept] 传真
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - WN — [concept] 测试配置标识
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - Trademark — [concept] 商标字段标签。
  - IEC62321-8:2017 — [jargon] 国际电工委员会关于电子电气产品中某些物质测定的标准，2017年版本。
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - RoHS — [acronym] aliases=RestrictionofHazardousSubstances 关于限制在电子电气设备中使用某些有害物质的指令，一种国际产品认证类型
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
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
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
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611
  - TEL:0755-27999599 — [contact] aliases=TEL 公开联系方式：TEL=0755-27999599
  - FAX:0755-27999122 — [contact] aliases=FAX 公开联系方式：FAX=0755-27999122
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
## Certificate of Compliance
Certificate No.:HUT2012625-1R
Applicant ：Dongguan Eursin Pet Electionic Technology Co.,Ltd.
Room 301 building 3, No.2 qingshuiao Road, Applicant Address : Wanjiang streen, Dongguan City, Guangdong Province
Manufacturer
: Dongguan Eursin Pet Electionic Technology Co.,Ltd.
Manufacturer Room 301 building 3, No.2 qingshuiao Road, Address Wanjiang streen, Dongguan City, Guangdong Province
## Product
: smart pet feeder
Model No. P9-1, 9-2, 9-3- ,-P03, P9--1, PT03V
## Trademark
: petool
The submitted products have been tested by us with the listed standards and found in compliance with the following European Directives: The ROHS Directive 2011/65/EU and its amendment directives 2015/863/EU
IEC 62321-3-1:2013 IEC 62321-5:2013 IEC 623214:2013+AMD1:2017 CSV IEC 62321-6:2015 IEC 62321-71:2015 IEC 623217-2:2017 IEC62321-8:2017
The tests were performed in normal operation mode. The test results apply only to the particular sample tested and to the specific tests carried out. This certificate applies specifically to the sample investigated in our test reference number only.
The ROHS markings as shown below can be affixed on the product after preparation of necessary technical documentation.
Other relevant Directives have to be observed.
RoHS
Authorized Signer:
Date of Issue: May 22, 2021
TEL:0755-27999599 FAX:0755-27999122
11F BAOHE BUILDING AT THE INTERSECTION OF BAOAN ROAD AND XIXIANG ROAD BAOAN DISTRICT SHENZHEN CITY
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
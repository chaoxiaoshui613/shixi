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

Document: CE报告.pdf [part 4]

Known glossary terms (extract relations ONLY between these):
  - Guangdong — [concept] 广东省，中国的一个省份，包含深圳市。
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - ElectromagneticCompatibility — [concept] aliases=EMC 电磁兼容性，指设备在电磁环境中正常工作且不产生干扰的能力
  - P9-K-1 — [product] 测试型号，智能宠物喂食器的具体型号
  - HUT2012522-1EC — [concept] 测试报告编号HUT2012522-1EC
  - Positive — [concept] 测试结果为阳性（通过）
  - EUT — [acronym] aliases=EquipmentUnderTest 被测设备（Equipment Under Test）的缩写，指接受测试的设备。
  - Address — [concept] 地址
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Applicant — [concept] 申请方，表格中记录申请方信息的标签
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - Factory — [concept] 工厂字段标签。
  - Fax — [concept] 传真
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
  - 12:2021-06-11 — [contact] aliases=12 公开联系方式：12=2021-06-11
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - 12:0.743926.58 — [contact] aliases=12 公开联系方式：12=0.7439 26.58
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 22:2021-11-21 — [contact] aliases=22 公开联系方式：22=2021-11-21
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - TEL:0755-27999599 — [contact] aliases=TEL 公开联系方式：TEL=0755-27999599
  - FAX:0755-27999122 — [contact] aliases=FAX 公开联系方式：FAX=0755-27999122
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识
  - ARYA — [contact] 批准人员姓名
  - Telephone — [contact] 电话

---BEGIN DOCUMENT---
# EMC TEST REPORT
上文：.
.
.
.
.
:arya HUT HUT Date of issue.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
:May 22, 2021
SHENZHEN HUT TESTING TECHNOLOGY CO., LTD
V
HUT
W
5
1
表格：Test Report No. : HUT2012522-1EC May 22, 2021 Date of issue Test Model. : P9-K-1 EUT. : smart pet feeder : Dongguan Eursin Pet Electionic Technology Co.,Ltd. Applicant... Address.. Telephone. Fax.. :1 Manufacturer... : Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province Address.. Telephone. Fax. : 1 : Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province Factory... Address.. Telephone..... Fax.. : Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province HUT HUT
表格：Test Result according to the standards on page 8: Positive
The test report merely corresponds to the test sample. 
It is not permitted to copy extracts of these test result without the written permission of the test laboratory.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
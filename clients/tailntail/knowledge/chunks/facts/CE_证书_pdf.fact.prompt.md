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

Document: CE 证书.pdf

Known glossary terms (reference these as subjects):
  - Guangdong — [concept] 广东省，中国的一个省份，包含深圳市。
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - ElectromagneticCompatibility — [concept] aliases=EMC 电磁兼容性，指设备在电磁环境中正常工作且不产生干扰的能力
  - EN55014-2:2015 — [jargon] 家用电器、电动工具和类似器具的电磁兼容性抗扰度要求标准（2015版）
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
  - HUT2012522-1EC — [concept] 测试报告编号HUT2012522-1EC
  - Address — [concept] 地址
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Applicant — [concept] 申请方，表格中记录申请方信息的标签
  - Manufacturer — [concept] 制造商，指测试设备的生产厂家
  - EN55014-2 — [jargon] 家用电器、电动工具和类似器具的电磁兼容性抗扰度标准
  - EN5501 — [concept] 电磁兼容性测试标准编号
  - EN55014 — [concept] 电磁兼容测试标准编号
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - Trademark — [concept] 商标字段标签。
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 7:168.1200 — [contact] aliases=7 公开联系方式：7=168.1200
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 12:224.4600 — [contact] aliases=12 公开联系方式：12=224.4600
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
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
（文档开头）
SHENZHEN HUT TESTING TECHNOLOGY CO.LTDWWW.HUTTEST.CN
# Attestation of Compliance
Certificate No.：HUT2012522-1EC
Applicant : Dongguan Eursin Pet Electionic Technology Co.,Ltd.
Room 301 building 3, No.2 qingshuiao Road, Applicant Address : Wanjiang streen, Dongguan City, Guangdong Province
Manufacturer: Dongguan Eursin Pet Electionic Technology Co.,Ltd.
Manufacturer Room 301 building 3, No.2 qingshuiao Road, Address Wanjiang streen, Dongguan City, Guangdong Province
Product：smart pet feeder
Model No. P9-K-1,P9-K-2, P9-K-3, PT03K, P9-W-1, P9-W-2, P9-W-3, PT03, P9-V-1, PT03V
Trademark:N/A
This Attestation of Compliance is issued according to the council Directive 2014/30/EU, Referred to as the Electromagnetic Compatibility. It confirms that the listed product complies with all essential requirements of the EMC directive and applies only to the sample and its technical documentation submitted to Shenzhen HUT Testing Technology Co., Ltd. for testing.
After preparation of the necessary technical documentation as well as the EC conformity declaration the required CE marking can be affixed on the product. Other relevant Directives have to be observed.
表格：Test standards: Report(s) Number Issued By Issued Date EN 55014-1:2017EN55014-2:2015EN IEC 61000-3-2:2019EN 61000-3-3:2013+A1:2019 HUT2012522-1EC HUT May 22, 2021
CE
Authorized Signer:
Date:May 22, 2021
表格1：
列包括：Test standards:、Report(s) Number、Issued By、Issued Date。
Test standards:为EN 55014-1:2017EN55014-2:2015EN IEC 61000-3-2:2019EN 61000-3-3:2013+A1:2019；Report(s) Number为HUT2012522-1EC；Issued By为HUT；Issued Date为May 22, 2021。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
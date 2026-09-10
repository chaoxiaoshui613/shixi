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

Document: CE报告.pdf [part 2]

Known glossary terms (extract relations ONLY between these):
  - Guangdong — [concept] 广东省，中国的一个省份，包含深圳市。
  - 用途 — [concept] aliases=Application 设备的用途分类，如电池充电用或其他用途
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - ElectromagneticCompatibility — [concept] aliases=EMC 电磁兼容性，指设备在电磁环境中正常工作且不产生干扰的能力
  - HUT2012522-1EC — [concept] 测试报告编号HUT2012522-1EC
  - Procedure — [concept] 测试程序
  - Address — [concept] 地址
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - Emission — [concept] 电磁发射（EMC测试中的发射项目）
  - Immunity — [concept] 抗扰度（EMC测试中的抗扰项目）
  - Applicant — [concept] 申请方，表格中记录申请方信息的标签
  - Tools — [concept] 工具类设备，作为电磁兼容测试中的设备类别
  - NA — [acronym] 不适用标记
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - IC — [product] aliases=IntegratedCircuit 集成电路，送检样品的部件名称
  - Unit — [concept] 测试项目的单位标识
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
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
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
  - kellyHUT — [contact] aliases=HUT 测试执行人员姓名及签名标识

---BEGIN DOCUMENT---
# EMC TEST REPORT
上文：t
：1
Date of Report
: Prototype
: May 15, 2021 \~ May 22, 2021
: May 22, 2021
CE
表格：EMC Test Report EN 55014-1:2017 Requirements for household appliances,electric tools and similar apparatus-Part 1:Emission EN 55014-2:2015 Requirements for household appliances,electric tools and similar apparatus-Part 2:Immunity- Report Reference No.
.
.
.
.
: Date Of Issue.
Product family standard HUT2012522-1EC Testing Laboratory Name .
.
.
.
.
: Address.
May 22, 2021 Shenzhen HUT Testing Technology Co.
, Ltd 11F Baohe Building At The Intersection Of BaoAn Road Testing Location/ Procedure And XiXiang Road BaoAn District ShenZhen City Full application of Harmonised standards Partial application of Harmonised standards Applicant's Name .
.
.
Other standard testing method Dongguan Eursin Pet Electionic Technology Co.
,Ltd.
Address.
Room 301 building 3,No.
2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province Test specification EN 55014-1:2017,EN 55014-2:2015, Standard.
EN IEC 61000-3-2:2019,EN 61000-3-3:2013+A1:2019 Test Report Foem No.
.
.
.
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
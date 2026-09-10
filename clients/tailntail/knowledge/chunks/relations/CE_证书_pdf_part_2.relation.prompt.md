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

Document: CE 证书.pdf [part 2]

Known glossary terms (extract relations ONLY between these):
  - CE — [concept] 欧盟强制性安全认证标志，表示产品符合欧盟相关指令要求
  - EN55014-2:2015 — [jargon] 家用电器、电动工具和类似器具的电磁兼容性抗扰度要求标准（2015版）
  - HUT2012522-1EC — [concept] 测试报告编号HUT2012522-1EC
  - Standard — [concept] 标准，表格中记录测试标准的标签
  - EN55014-2 — [jargon] 家用电器、电动工具和类似器具的电磁兼容性抗扰度标准
  - EN5501 — [concept] 电磁兼容性测试标准编号
  - EN55014 — [concept] 电磁兼容测试标准编号
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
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
# Attestation of Compliance
上文：ocumentation submitted to Shenzhen HUT Testing Technology Co., Ltd. for testing.
After preparation of the necessary technical documentation as well as the EC conformity declaration the required CE marking can be affixed on the product. Other relevant Directives have to be observed.
表格：Test standards: Report(s) Number Issued By Issued Date EN 55014-1:2017EN55014-2:2015EN IEC 61000-3-2:2019EN 61000-3-3:2013+A1:2019 HUT2012522-1EC HUT May 22, 2021
CE
Authorized Signer:
Date:May 22, 2021
表格1：
列包括：Test standards:、Report(s) Number、Issued By、Issued Date。
Test standards:为EN 55014-1:2017EN55014-2:2015EN IEC 61000-3-2:2019EN 61000-3-3:2013+A1:2019；Report(s) Number为HUT2012522-1EC；Issued By为HUT；Issued Date为May 22, 2021。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
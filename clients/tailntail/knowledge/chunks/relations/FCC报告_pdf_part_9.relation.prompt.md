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

Document: FCC报告.pdf [part 9]

Known glossary terms (extract relations ONLY between these):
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
  - TestResult — [concept] aliases=Result,Results,TESTRESULTS 测试结果，指测试完成后得到的结论或数据
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - NA — [acronym] 不适用标记
  - Test — [concept] 测试，指测试项目或测试步骤的标签。
  - L — [concept] 火线
  - N — [concept] 零线
  - PE — [concept] 保护接地线
  - HUT — [acronym] 测试实验室名称的缩写，也用于报告编号前缀。
  - HUT2012523-2F — [product] 本测试报告的报告编号。
  - Trademark — [concept] 商标字段标签。
  - FCC — [acronym] 美国联邦通信委员会认证，一种国际产品认证类型
  - 22:2021-06-21 — [contact] aliases=22 公开联系方式：22=2021-06-21
  - 21:2021-07-20 — [contact] aliases=21 公开联系方式：21=2021-07-20
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 12:24.2431 — [contact] aliases=12 公开联系方式：12=24.2431
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 12:25.1926 — [contact] aliases=12 公开联系方式：12=25.1926
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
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
# FCC Part 15, Subpart B, Class B(sDoC)
上文：；HUT2012523-2F May 22, 2021为FCC Part 15,Subpart B,Class B(sDoC),ANSI C63.4-2014。
Report Reference No. ....: Date Of Issue...为Test Report Foem No..；HUT2012523-2F May 22, 2021为HUT.TEMC.00。
Report Reference No. ....: Date Of Issue...为TRF Originator.... Test item Description......:；HUT2012523-2F May 22, 2021为SHENZHEN HUT TESTING TECHNOLOGY CO., LTD smart pet feeder。
Report Reference No. ....: Date Of Issue...为Trademark..... Model and/or type reference...:；HUT2012523-2F May 22, 2021为petool P9-K-1,P9-K-2, P9-K-3, PT03K, HUT。
Report Reference No. ....: Date Of Issue...为Rating(s)..；HUT2012523-2F May 22, 2021为P9-W-1, P9-W-2, P9-W-3, PT03, P9-V-1, PT03V DC5V, 1A。
Report Reference No. ....: Date Of Issue...为Result........；HUT2012523-2F May 22, 2021为Positive chen。
HUT2012523-2F May 22, 2021为HUT HUT HUT。
Report Reference No. ....: Date Of Issue...为Approved by（name+ Signature） ..... :；HUT2012523-2F May 22, 2021为W HUT。
HUT2012523-2F May 22, 2021为SHNZH LTD .:May 22, 2021 HUT HUT。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
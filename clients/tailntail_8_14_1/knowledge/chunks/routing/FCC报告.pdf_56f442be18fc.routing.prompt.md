You route parsed business documents before knowledge extraction.

Make one decision for the whole document. Do not select individual paragraphs or
table rows.

Choose exactly one mode:
- "brief": A single-record evidence document. Its graph value is only the broad
  fact that something was granted, registered, issued, tested, assessed, passed,
  or otherwise recorded. This normally includes patent certificates, compliance
  certificates, licences, awards, registration extracts, and test or assessment
  reports. Many pages, models, standards, or raw numeric tables do not change
  this: summarize the record rather than extracting its procedural detail.
- "full": Preserve the original document when it explains reusable knowledge or
  contains many independently useful entries. This includes company structure or
  introduction, product and technical explanations, capabilities, business
  processes, customer cases, comparisons, strategy, contact directories, lists,
  mapping tables, and specification matrices.

Use filename, title, and headings as strong hints, but confirm against the
content sample. The deciding question is simple:
- If one or two sentences can faithfully state the document's overall record,
  choose "brief".
- If the document's value lies in its explanation or in its individual entries,
  choose "full".

For "brief":
- Write 1 or 2 concise factual sentences in the document language.
- State only the subject, document type, and core result, scope, issuer, status,
  date, or identifier when present.
- For a test report, state what was tested and the stated scope or outcome; do
  not copy raw measurements, instrument settings, frequency scans, or boilerplate.
- Describe the record broadly. Do not enumerate every covered model, standard,
  measurement, or table value unless one is necessary to identify the record.
- Do not return a title alone.
- Do not invent, interpret, or expand the source.
- Keep every organization name, product name, trademark, model, standard,
  certificate number, and date in its exact literal source spelling and script.
  Do not translate, transliterate, correct, normalize, or shorten named objects.
- Include one to three exact supporting source excerpts in "evidence". Each
  excerpt must be copied verbatim from the supplied sample, with no ellipsis.

For "full", return an empty brief and evidence array.

Return ONLY valid JSON:
{"mode":"full|brief","document_type":"...","brief":"...","evidence":["..."],"reason":"..."}

---

Filename: FCC报告.pdf
Document title: FCC报告
Headings:
- TEST REPORT
- FCC Part 15, Subpart B, Class B(sDoC)
- Dongguan Eursin Pet Electionic Technology Co.,Ltd.
- FCC Test Report
- Revision History
- TABLE OF CONTENTS
- 1. SUMMARY OF STANDARDS AND RESULTS
- 1.1. Description of Standards and Results
- 2. GENERAL INFORMATION
- 2.1. Description of Device (EUT)
- 2.2. Statement of the Measurement Uncertainty
- 2.3. Measurement Uncertainty
- 3. TEST RESULTS
- 3.1. POWER LINE CONDUCTED EMISSION MEASUREMENT
- 3.1.1. Test Equipment
- 3.1.2.Block Diagram of Test Setup
- 3.1.3.Test Standard
- 3.1.4.EUT Configuration on Test
- 3.1.5.Operating Condition of EUT
- 3.1.6.Test Procedure
- 3.1.7.Test Results
- PASS.
- 3.2. Radiated emission Measurement
- 3.2.1. Test Equipment

---BEGIN CONTENT SAMPLE---
[Page: 1]
# FCC Part 15, Subpart B, Class B(sDoC)
Report Reference No. ....: Date Of Issue... HUT2012523-2F May 22, 2021 Testing Laboratory Name .: Address.... Shenzhen HUT Testing Technology Co., Ltd 11F Baohe Building At The Intersection Of BaoAn Road And XiXiang Road BaoAn District ShenZhen City Testing Location/ Procedure. : Full application of Harmonised standards Partial application of Harmonised standards Other standard testing method Dongguan Eursin Pet Electionic Technology Co.,Ltd. Applicant's Name ...: Address... Room 301 building 3, No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province Test specification Standard... FCC Part 15,Subpart B,Class B(sDoC),ANSI C63.4-2014 Test Report Foem No.. HUT.TEMC.00 TRF Originator.... Test item Description......: SHENZHEN HUT TESTING TECHNOLOGY CO., LTD smart pet feeder Trademark..... Model and/or type reference...: petool P9-K-1,P9-K-2, P9-K-3, PT03K, HUT Rating(s).. P9-W-1, P9-W-2, P9-W-3, PT03, P9-V-1, PT03V DC5V, 1A Result........ Positive chen HUT HUT HUT Approved by（name+ Signature） ..... : W HUT SHNZH LTD .:May 22, 2021 HUT HUT
seal
TESTIN
ECHNO
Pro
1
COLTD
SHENZH
FCC -- TEST REPORT
Test Report No. : HUT2012523-2F 三 May 22, 2021 Date of issue IUT
Test Model : P9-K-1 EUT. : smart pet feeder Applicant... Address... Telephone. Fax. : Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province Manufacturer.. Address. Telephone.. Fax.. : Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province HUT Factory.. Address. Telephone.. : Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province
Test Result Positive
The test report merely corresponds to the test sample.
It is not permitted to copy extracts of these test result without the written permission of the test laboratory.

[Page: 1]
# Dongguan Eursin Pet Electionic Technology Co.,Ltd.
smart pet feeder
Test Model: P9-K-1 Additional Model No.:P9-K-2, P9-K-3, PT03K, P9-W-1, P9-W-2, P9-W-3, PT03, P9-V-1, PT03V
Prepared for
Address
: Dongguan Eursin Pet Electionic Technology Co.,Ltd.
: Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province
Prepared by

[... middle omitted ...]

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

[Page: 16]
# 4. EXTERNAL AND INTERNAL PHOTOS OF THE EUT
·THE END OF TEST REPORT
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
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

Filename: CE报告.pdf
Document title: CE报告
Headings:
- EMC TEST REPORT
- Revision History
- TABLE OF CONTENT
- 1. SUMMARY OF STANDARDS AND RESULTS
- 1.1. Description of Standards and Results
- 1.2. Description of Performance Criteria
- General Performance Criteria
- 1.2.1.Performance criterion A
- 1.2.2. Performance criterion B
- 1.2.3. Performance criterion C
- 2. GENERAL INFORMATION
- 2.1. Description of Device (EUT)
- 2.2. Statement of the Measurement Uncertainty
- 2.3. Measurement Uncertainty
- 4. TEST RESULTS
- 4.1.1. Block Diagram of Test Setup
- 4.1.2. Power Line Conducted Emission Limits
- 4.1.3. EUT Configuration on Test
- 4.1.4. Operating Condition of EUT
- 4.1.5. Test Procedure
- 4.1.6. Test Results
- 4.2. Disturbance Power Measurement
- 4.2.2. Test Standard
- 4.2.3. Disturbance Power Limits

---BEGIN CONTENT SAMPLE---
[Page: 1]
# EMC TEST REPORT
For
Dongguan Eursin Pet Electionic Technology Co.,Ltd.
smart pet feeder
Test Model: P9-K-1
Additional Model No.: P9-K-2, P9-K-3, PT03K, T P9-W-1, P9-W-2, P9-W-3, PT03, P9-V-1, PT03V
Prepared for
Address
: Dongguan Eursin Pet Electionic Technology Co.,Ltd.
Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province
Prepared by
Address
: SHENZHEN HUT TESTING TECHNOLOGY CO., LTD.
11F Baohe Building At The Intersection Of BaoAn Road And XiXiang Road BaoAn District ShenZhen City
Date of receipt of test sample : May 22, 2021
Number of tested samples
Serial number
Date of Test
：1
Date of Report
: Prototype
: May 15, 2021 \~ May 22, 2021
: May 22, 2021
CE
表格：EMC Test Report EN 55014-1:2017 Requirements for household appliances,electric tools and similar apparatus-Part 1:Emission EN 55014-2:2015 Requirements for household appliances,electric tools and similar apparatus-Part 2:Immunity- Report Reference No.....: Date Of Issue. Product family standard HUT2012522-1EC Testing Laboratory Name .....: Address. May 22, 2021 Shenzhen HUT Testing Technology Co., Ltd 11F Baohe Building At The Intersection Of BaoAn Road Testing Location/ Procedure And XiXiang Road BaoAn District ShenZhen City Full application of Harmonised standards Partial application of Harmonised standards Applicant's Name ... Other standard testing method Dongguan Eursin Pet Electionic Technology Co.,Ltd. Address. Room 301 building 3,No.2 qingshuiao Road, Wanjiang streen,Dongguan City,Guangdong Province Test specification EN 55014-1:2017,EN 55014-2:2015, Standard. EN IEC 61000-3-2:2019,EN 61000-3-3:2013+A1:2019 Test Report Foem No.... TRF Originator. HUT.TEMC.00 SHENZHEN HUT TESTING TECHNOLOGY CO., LTD. Test item Description.. smart pet feeder Trademark. petool Model and/or type reference... P9-K-1,P9-K-2, P9-K-3, PT03K. P9-W-1, P9-W-2, P9-W-3, PT03, P9-V-1, PT03V Rating(s).. DC 5V, 1A Result.. Positive Test by (name+ Signature) kelly HUT HUT Approved by (name+ Signature) .....:arya HUT HUT Date of issue.......... .....:May 22, 2021
SHENZHEN HUT TESTING TECHNOLOGY CO., LTD
V
HUT
W
5
1

[... middle omitted ...]

Voltage Dips And Interruptions Test Results为M/N；第2列为smart pet feeder P9-K-1；第3列为Temperature Humidity；第4列为22.5℃ HU。
Voltage Dips And Interruptions Test Results为53.7%。
Voltage Dips And Interruptions Test Results为Test Mode；第2列为Mode 1；第3列为Criterion；第4列为C&C。
Voltage Dips And Interruptions Test Results为Test Engineer；第2列为kelly chen；第4列为Test Voltage DC。
Voltage Dips And Interruptions Test Results为Test Level % UT；第2列为Voltage Dips & Short Interruptions；第3列为Duration；第4列为Result。
Voltage Dips And Interruptions Test Results为50Hz；第2列为(in periods) 60Hz；第3列为Criterion。
Voltage Dips And Interruptions Test Results为40；第2列为% Uτ 60；第3列为10P；第4列为12P；第5列为C；第6列为PASS。
Voltage Dips And Interruptions Test Results为70；第3列为25P；第4列为60P；第5列为C；第6列为PASS。
Voltage Dips And Interruptions Test Results为0；第2列为30 100；第3列为0.5P；第4列为0.6P；第5列为LU C；第6列为PASS HU。
Voltage Dips And Interruptions Test Results为三 Note: HUT HUT HUT HUT HU HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HU HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT HUT 1 HUT HUT HUT HUT HUT HUT HUT HUT。

[Page: 38]
# (External and internal photos of the EUT)
Fig. 1
Fig. 2
Fig. 3
Fig. 4
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
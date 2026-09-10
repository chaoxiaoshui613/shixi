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

Filename: ROHS报告.pdf
Document title: ROHS报告
Headings:
- TEST REPORT
- Report on the submitted samples said to be:
- 1. LISTS
- 2. TEST DATA SUMMARY
- 3. PHOTOGRAPHS OF TEST SAMPLE

---BEGIN CONTENT SAMPLE---
[Page: 1]
# TEST REPORT
Applicant Dongguan Eursin Pet Electionic Technology Co.,Ltd. : Room 301 building 3, No.2 qingshuiao Road, Wanjiang streen, Address YUT Dongguan City, Guangdong Province H

[Page: 1]
## Report on the submitted samples said to be:
Sample Name smart pet feeder
Trade Mark petool
Style/ Item No. P9-K-1,P9-K-2, P9-K-3, PT03K, P9-W-1, P9-W-2, P9-W-3, PT03, P9-V-1, PT03V
Manufacturer Dongguan Eursin Pet Electionic Technology Co.,Ltd. Address UT Room 301 building 3,No.2 qingshuiao Road, Wanjiang
Sample Receiving Date：May 22, 2021
Testing Period May 22, 2021 \~ May 22, 2021
Results Please refer to next page(s).
Based on the performed tests on submitted sample(s), the results of Lead, Mercury, Cadmium, Hexavalent chromium, Polybrominated biphenyIs(PBBS), Polybrominated diphenyl ethers(PBDEs) and phthalates Conclusion such as bis(2-ethylhexyl) phthalate(DEHP), Butyl benzyl phthalate(BBP), Dibutyl phthalate(DBP), and diisobutyl phthalate(DIBP) comply with the limits as set by ROHS Directive (EU)2015/863 amending Annex Il to Directive 2011/65/EU.
Written By: oryo n
The Test Report is issued by the Company subject to its General Conditions of Service printed overleaf. Attention is drawn to the limitations of liability, indemnification and jurisdictional issues defined therein. The results shown in this test report refer only to the sample(s) tested unless otherwise stated. This Test Report cannot be reproduced, except in full, without prior written permission of the Company.

[Page: 2]
## 1. LISTS
表格：No. Part Name Report No. 1 Black plastic shell SGS EH266328 2 white plastic SGS SH8078290-1/CHEM 3 Button SGS CANEC090068801 4 metal spring SGS CANEC091263356 5 IC SGS CANEC0801173702 6 Diode SGS SH7093218/CHEM 7 Chips of resistance SGS SH8078290-1/CHEM 8 Chips of capacitance SGS GZ0901009418/CHEM 9 PCB SGS GZ0903037330/CHEM
表格1：
列包括：No.、Part Name、Report No.。
No.为1；Part Name为Black plastic shell；Report No.为SGS EH266328。
No.为2；Part Name为white plastic；Report No.为SGS SH8078290-1/CHEM。
No.为3；Part Name为Button；Report No.为SGS CANEC090068801。
No.为4；Part Name为metal spring；Report No.为SGS CANEC091263356。
No.为5；Part Name为IC；Report No.为SGS CANEC0801173702。
No.为6；Part Name为Diode；Report No.为SGS SH7093218/CHEM。
No.为7；Part Name为Chips of resistance；Report No.为SGS SH8078290-1/CHEM。
No.为8；Part Name为Chips of capacitance；Report No.为SGS GZ0901009418/CHEM。

[... middle omitted ...]

Testitems为3；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为4；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为5；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为6；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为7；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为8；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。
Testitems为9；Lead(Pb)为N.D.；Cadmium(Cd)为N.D.；Mercury(Hg)为N.D.；HexavalentChromiumCr(VI)为N.D.；PBBs为N.D.；PBDEs为N.D.；BBP为N.D.；DBP为N.D.；DEHP为N.D.；DIBP为N.D.。

[Page: 4]
## 3. PHOTOGRAPHS OF TEST SAMPLE
Page 4 of 4
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
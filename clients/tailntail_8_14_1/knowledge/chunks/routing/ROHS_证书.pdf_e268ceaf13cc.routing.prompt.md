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

Filename: ROHS 证书.pdf
Document title: ROHS 证书
Headings:
- HUT
- Certificate of Compliance
- Product
- Trademark

---BEGIN CONTENT SAMPLE---
[Page: 1]
## Certificate of Compliance
Certificate No.:HUT2012625-1R
Applicant ：Dongguan Eursin Pet Electionic Technology Co.,Ltd.
Room 301 building 3, No.2 qingshuiao Road, Applicant Address : Wanjiang streen, Dongguan City, Guangdong Province
Manufacturer
: Dongguan Eursin Pet Electionic Technology Co.,Ltd.
Manufacturer Room 301 building 3, No.2 qingshuiao Road, Address Wanjiang streen, Dongguan City, Guangdong Province

[Page: 1]
## Product
: smart pet feeder
Model No. P9-1, 9-2, 9-3- ,-P03, P9--1, PT03V

[Page: 1]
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
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
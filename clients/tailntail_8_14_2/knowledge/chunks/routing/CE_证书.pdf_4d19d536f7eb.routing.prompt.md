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

Filename: CE 证书.pdf
Document title: CE 证书
Headings:
- （文档开头）
- Attestation of Compliance

---BEGIN CONTENT SAMPLE---
[Page: 1]
（文档开头）
SHENZHEN HUT TESTING TECHNOLOGY CO.LTDWWW.HUTTEST.CN

[Page: 1]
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
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
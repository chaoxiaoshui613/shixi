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

Filename: 宠物喂食器（B）专利.pdf
Document title: 宠物喂食器（B）专利
Headings:
- 外观设计专利证书
- 申请人：
- 设计人：

---BEGIN CONTENT SAMPLE---
[Page: 1]
# 外观设计专利证书
外观设计名称：宠物喂食器（B)
设计人：杨友明;侯超
专利 号：ZL 2020 3 0756806.X
专利申请日：2020年12月09日
专利权人：东莞市优普宠爱电子科技有限公司
地 址：523000广东省东莞市万江街道清水凹路2号3栋301室
授权公告日：2021年05月25日
授权公告号：CN306566003S
国家知识产权局依照中华人民共和国专利法经过初步审查，决定授予专利权，颁发外观设计专利证书并在专利登记簿上予以登记。专利权自授权公告之日起生效。专利权期限为十年，自申请日起算。
专利证书记载专利权登记时的法律状况。专利权的转移、质押、无效、终止、恢复和专利权人的姓名或名称、国籍、地址变更等事项记载在专利登记簿上。
局长 申占雨 申长雨
国家知识产权局
证书号第6586438号
国国家税务总局北京市海淀区税务局
印花税
代扣专用章
权局
家
知识产
专利权人应当依照专利法及其实施细则规定缴纳年费。本专利的年费应当在每年12月09日前缴纳。未按照规定缴纳年费的，专利权自应当缴纳年费期满之日起终止。
申请日时本专利记载的申请人、设计人信息如下：

[Page: 2]
## 申请人：
东莞市优普宠爱电子科技有限公司

[Page: 2]
## 设计人：
杨友明；侯超
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
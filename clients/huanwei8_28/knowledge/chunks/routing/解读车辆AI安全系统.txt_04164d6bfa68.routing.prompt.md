You route parsed business documents before knowledge extraction.

Make one decision for the whole document. Do not select individual paragraphs or
table rows.

Choose exactly one mode:
- "brief": ONLY for single-record evidence documents whose sole graph value is
  that something was granted, registered, issued, tested, assessed, or passed.
  This is restricted to: patent certificates, compliance certificates, licences,
  awards, registration extracts, and test or assessment reports. If the document
  is NOT one of these types, choose "full".
- "full": Preserve the original document in all other cases. This includes but
  is not limited to: company introductions, product and technical explanations,
  capability descriptions, business processes, customer cases, comparisons,
  strategy documents, contact directories, specification matrices, promotional
  materials, video transcripts, presentation scripts, and any narrative or
  explanatory text that contains reusable knowledge, product names, numerical
  data, or technical details.

Default to "full" when uncertain. A document is "brief" only if it is a formal
certificate, licence, or test report — not merely because it is short, simple,
or conversational.

Use filename, title, and headings as hints, but confirm against the
content sample. The deciding question is:
- Is this a certificate, licence, or test report whose value is a single record?
  Choose "brief".
- Everything else? Choose "full".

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

Filename: 解读车辆AI安全系统.txt
Document title: 解读车辆AI安全系统
Headings:
- 解读车辆AI安全系统

---BEGIN CONTENT SAMPLE---
[Page: unknown]
# 解读车辆AI安全系统
今天由我来介绍环卫车辆AR安全系统，这是一款专门为环卫场景定制的AR主动安全系统。一个产品要从三个方面来评价，呃，一是硬件，二是软件，三是平台。我们的硬件采用强劲的AR算法芯片来运行。内置软件是为环卫定制的行车安全AI算法，搭配安全监控平台一起使用，那现在在后装市场里已经是最好用的车辆安全管理系统了。现在我分别从硬件、软件和平台应用三个方面来介绍。首先来介绍一下DSM价值行为分析。那DSM驾驶行为分析功能是我们最重要的亮点之一。据交通部的数据显示，80%的交通事故都是由疲劳驾驶引起的。这是一个非常严峻的问题，而我们的DSM算法能够精准的识别疲劳驾驶、分神、玩手机、打瞌睡等问题。这样能够有效减少疲劳驾驶带来的安全隐患。针对环卫场景，我们是最精准的，比如行业水平是2.5，我们做到3.5。能够精准识别。司机扭头看后视镜。司机眼睛小。减少误报。呃，来降低干扰。其次，我们的BSD侧方盲区告警，嗯，这是反应最快的。一般的做法是通过高音喇叭提醒行人或非机动车，然而他们并不理会，事故照样会发生。那现在我们结合环卫车的特点。以极快的速度提醒驾驶员。我们的软件加上高性能的硬件。反应速度非常快，发现盲区，有行人第一时间提醒驾驶员，嗯，比如说图片抓拍是0.5秒，我们提醒驾驶员的速度比图片抓拍的还要快。那这么做的好处是避免交通事故的发生？那通过我们的实际调研，BSD摄像功能是最受驾驶员欢迎的，嗯，在下雨天的时候，驾驶员看不到两侧。我们的呃BSD摄像头就完美的解决了。最后说一下A大s功能，嗯，不得不说这是一个完全没有用的功能，虽然我们已经把A大s功能做到最好了，我仍然说它是最没用的功能。嗯，驾驶员也会这么认为的，嗯，比如说变换车道，有人超车，前车距离过近。车前方有行人或非机动车，这些报警，嗯，那这些报警，呃，驾驶员肉眼都可以看得到。可是我们还是把这些功能做到最好了，因为我们相信哪怕是万分之一的概率。A大4提醒了驾驶员，避免了一场事故就能挽救一个家庭，嗯，就能挽救一条生命。这也是我们坚持的理念，为客户提供更智慧、更安全的行车环境，零事故就是藏本忠孝。上面我说了3个最实用的环卫车辆安全解决方案。有了高性能的软硬件，要想打造一个零事故率的环卫车队，那这就需要一个一套好的平台和好的管理制度。那现在我给大家演示一下平台的操作，嗯，虽然这也是多余的，因为平台界面非常简单易用，但是它太好用了，我忍不住要给要给你介绍一下，首先我们看到的就是安全监控界面啊，这个界面主要针对的是适中管控。我们知道传统的监控要通过调取视频来检查驾驶员是否存在安全问题，呃，根本没有办法全覆盖。有了AI安全系统之后呢？当车辆发生异常或危险驾驶行为的时候。将自动把这个安全监呃监控界面上显示呃，告警信息，嗯，例如我们现在来点击屏幕中的任意一台车，在屏幕右边就会出现这台车最近几条告警信息。监控员可以播放视频，查看图片。来诊断是否需要介入，如果要介入处理，可以点击报警处理。选择事先设置好的消息模板。也可以自己输入文字。选择语音下发。一键处理。此时驾驶室就会收呃接收到语音播报，提醒驾驶员这里采用的是TDS技术，语音清晰流畅，也可以用车载对讲机进行喊话。如果要想打造零事故，离不开事后管理，事后管理离不开数据分析和诊断。那现在我们进入的是安全管理的界面，来看一看如何做诊断和分析。那我们可以选择时间，比如最近2天。点击查询。会显示出最近两天的全部告警信息。我们点击其中一条信息。嗯，查看视频图片，定位速度等信息来诊断是否有严重的违规行为。嗯，比如我们现在看到这条是系统判定为疲劳驾驶的事件，经过诊断可以判定这确实属于疲劳驾驶，在查询按钮的后面。导出Excel表格进行分析，找出共性问题和个性问题。对于共性的问题，可以组织驾驶员进行安全培训。对于个性的问题，可以对驾驶员进行批评教育。经过一段时间的整改，可以对管理成效进行进行评估。例如，对上月和本月数据进行对比，可以看到变化趋势。那这些行为有没有去改进？以上我们对环卫车辆AI安全系统的软硬件进行了初步介绍，更丰富的平台功能期待大家进行探索。
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
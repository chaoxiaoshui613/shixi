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

Filename: 白山YUNDUN安全服务整体介绍.pdf
Document title: 白山YUNDUN安全服务整体介绍
Headings:
- 白山YUNDUN安全服务介绍
- 目 录
- 白山YUNDUN安全服务体系
- 02安全服务介绍
- 一站式反钓鱼网站发现关停服务
- 钓鱼网站发现服务
- 钓鱼网站关停服务
- 一站式反仿冒APP发现下架服务
- 仿冒APP发现服务
- 仿冒APP下架服务
- 一站式反钓鱼公众号监测冻结服务
- 钓鱼公众号监测服务
- 钓鱼公众号冻结服务
- 网络钓鱼攻击侦测服务
- 事前评估准备 － 风险看得清
- 目标梳理
- 资产评估
- 应急演练
- 事中检测防御 － 攻击防得住
- 事后总结加固 － 管理有提升
- 专业的保障团队：
- 丰富的服务经验：
- 完善的保障体系：
- 事前预案

---BEGIN CONTENT SAMPLE---
[Page: 1]
## 白山YUNDUN安全服务介绍
2023年9月11日
01 白山YUNDUN安全服务体系 
02 安全服务介绍 
03 成功案例 
04 关于白山云科技

[Page: 3]
# 白山YUNDUN安全服务体系
表格：服务分类 安全服务 服务介绍 咨询规划类 等保一体化服务 帮助企业客户通过国家等级保护测评，提供等保咨询并协调属地测评机构对系统等级进行测评，辅导进行差距整改加固。 白山云科技监测检测类CLOU 互联网暴露面检测服务 对互联网中暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议。 漏洞扫描服务 基于强大漏洞库，提供全面的主机、数据库、应用系统的漏洞扫描，帮助组织及时发现已知漏洞，以便修补系统和应用程序，提高安全性。 渗透测试服务 渗透测试服务是一种模拟真实攻击手法，评估目标系统和应用程序的安全性的测试方法，并提供安全建议和修复方案的服务。B 反钓鱼监测和关停服务 站式反网络钓鱼安全服务，包含反钓鱼网站的发现和关停服务以及仿冒APP发现和下架服务。 安全巡检与加固服务 针对客户业务服务进行安全检查，包括基线检查、日志审计、暴露面梳理、漏洞发现。通过安全巡检，帮助客户进行安全加固。 攻防演练服务D 模拟攻击行为，检验企业信息系统安全性能和应急响应能力的服务，通过针对性的测试和演练，有效提高企业的安全防御和应对能力。 重保应急类 重保服务 重要时期（HVV、重要会议、节假日等）提供全周期的保障服务。防止黑客攻击入侵、网站篡改、感染勒索病毒等安全事件发生。 应急响应服务 事前梳理应急预案并进行演练，在系统遭到黑客攻击时，安全技术专家帮助客户进行紧急响应处理，阻止黑客非法攻击，抑制事件的影响扩散。 HAN 培训类 安全意识培训 种针对企业员工进行网络安全知识和技能培训的服务，提高员工的安全意识和防范能力，降低企业的安全风险。
表格1：
列包括：服务分类、安全服务、服务介绍。
服务分类为咨询规划类；安全服务为等保一体化服务；服务介绍为帮助企业客户通过国家等级保护测评，提供等保咨询并协调属地测评机构对系统等级进行测评，辅导进行差距整改加固。。
服务分类为白山云科技监测检测类CLOU；安全服务为互联网暴露面检测服务；服务介绍为对互联网中暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议。。
服务分类为漏洞扫描服务；安全服务为基于强大漏洞库，提供全面的主机、数据库、应用系统的漏洞扫描，帮助组织及时发现已知漏洞，以便修补系统和应用程序，提高安全性。。
服务分类为渗透测试服务；安全服务为渗透测试服务是一种模拟真实攻击手法，评估目标系统和应用程序的安全性的测试方法，并提供安全建议和修复方案的服务。B。
服务分类为反钓鱼监测和关停服务；安全服务为站式反网络钓鱼安全服务，包含反钓鱼网站的发现和关停服务以及仿冒APP发现和下架服务。。
服务分类为安全巡检与加固服务；安全服务为针对客户业务服务进行安全检查，包括基线检查、日志审计、暴露面梳理、漏洞发现。通过安全巡检，帮助客户进行安全加固。。
服务分类为攻防演练服务D；安全服务为模拟攻击行为，检验企业信息系统安全性能和应急响应能力的服务，通过针对性的测试和演练，有效提高企业的安全防御和应对能力。。
服务分类为重保应急类；安全服务为重保服务；服务介绍为重要时期（HVV、重要会议、节假日等）提供全周期的保障服务。防止黑客攻击入侵、网站篡改、感染勒索病毒等安全事件发生。。
服务分类为应急响应服务；安全服务为事前梳理应急预案并进行演练，在系统遭到黑客攻击时，安全技术专家帮助客户进行紧急响应处理，阻止黑客非法攻击，抑制事件的影响扩散。 HAN。
服务分类为培训类；安全服务为安全意识培训；服务介绍为种针对企业员工进行网络安全知识和技能培训的服务，提高员工的安全意识和防范能力，降低企业的安全风险。。

[Page: 5]
## 02安全服务介绍
帮助企业客户通过国家等级保护测评 ，提供等保咨询并协调属地测评机构对系统等级进行测评，辅导进行差距整改加固
表格：等级 分级定义 适用系统 白云科技BAISAANC 信息系统受到破坏后，会对公民、法人和其他组织的合法权益造成损害NCLL白山云BAISHAN但不损害国家安全、社会秩序和公共利益 OUD不重要系统 第二级 信息系统受到破坏后，会对公民、法人和其他组织的合法权益产生严重损禁止外害，或者对社会秩序和公共利益造成损害，但不损害国家安全 一般重要系统 第三级 信息系统受到破坏后，会对社会秩序和公共利益造成严重损害，或者对国家安全造成损害 比较重要系统 斗技BAISH第四级HAN OUD信息系统受到破坏后，会对社会秩序和公共利益造成特别严重损害，或者对国家安全造成严重损害 非常重要系统 第五级 信息系统受到破坏后，会对国家安全造成特别严重损害 极度重要系统
对互联网暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议
监测采集
组织检测
暴露风险检测
报告和辅导
检测逻辑和流程
本组织
系统／应用
域名
公开网络
二级组织
IP
人员信息
服务报告
隐匿网络
疑似泄露代码校验
代码平台
三级组织
端口
安全建议
疑似文档校验
疑似信息系统校验
社区
云盘
定期进行互联网暴露面检测服务，根据建议进行暴露面收敛，可有效提升黑客攻击成本
系基于强大漏洞库，提供全面的主机、数据库、应用系统的漏洞扫描，帮助组织及时发现已知漏洞，以便修补系统和应用程序，提高安全性
以企业IT资产为核心，提供全面、快速、精准的漏洞扫描及风险监测服务，帮助企业持续地发现暴露在互联网边界上的常见安全风险。

[... middle omitted ...]

此致敬札！

[Page: 30]
## 表扬信
白山云科技股份有限公司：
2020年10月，你公司免费为农业农村部政府网站部署了WEB安全网络应用集成科技产品，经过3个多月运行测试，让我们感受到了其产品功能的特色和优越性，同时，也感受到来自你公司有关人员及时、主动和贴切的服务。主要表现在，进一步提升了我部政府网站的高效运行。据相关人员反应，我部政府网站页面浏览速度、文件下载速度等浏览情况与未部署WEB安全加速的网站相比大幅提升：进一步提升了我部政府网站的安全性和稳定性，据监测，我部政府网站近期出现了多次DDOS攻击，你公司WEB安全网络应用集成科技产品对该攻击进行了有效防范：你公司技术人员的主动服务，进一步提高了我部政府网站应急处置速度，在发生DDOS攻击和其它类型的网络攻击时，你公司第一时间向我们发出通知，提出防范措施建议。同时，你公司路建伟，帅红霞、蒙旭东、陈杰军、郭丽茜、杨港港、王凤珍等多名技术人员与我部网络安全技术人员通力协作，在最短时间防止了网络
鉴于你公司的出色表现，特提出表扬，并期待2021年继续得到大力支持！

[Page: 30]
## 感谢信
我部网站提供了CDN加速、智能备源等服务。工作人员能够做到积极配合，及时响应，认真落实各项需求，协助我中心圆满完成了多项安全运行保障工作任务。你公司销售总监路建伟、销售经理陈慧，售前工程师蒙旭东、项目工程师王露露、兰晓琴、陈万
提出表扬，对上述同志和各级领导的鼎力支持表示诚挚感谢。望

[Page: 30]
## 感谢信
##
seal
法制网传媒(北京)有限公
1610501
任务已圆满完成。建党百年庆祝活动政治性强，保障任务重，安全责任大，贵公司作为央视网的技术服务商，积极派出精兵强将，精心组织筹备，为卖视网提供了强有力的支撑服务，最终按时保质完成了各项技术保障任务。尤其是由江桂林，胡晓行、李越、陈腾飞组成的技术重保团队能迅速适应工作，认真负责，恪尽职守，连续奋战在一线，不怕苦、不怕累，表现出强烈的查任心和使命感、为庆祝建党百年活动技术重保工作有序推进做出了积极努力和重要贡献。
建议贵公司对于参与重保的员工给予表彰奖励
此致敬札！
我部网站提供了CDN加速、智能备源等服务。工作人员能够做到积极配合，及时响应，认真落实各项需求，协助我中心圆满完成了多项安全运行保障工作任务。你公司销售总监路建伟、销售经理陈慧，售前工程师蒙旭东、项目工程师王露露、兰晓琴、陈万
提出表扬，对上述同志和各级领导的鼎力支持表示诚挚感谢。望
##

[Page: 31]
## 地产
香联招聘
神州租车

[Page: 32]
## 乘风破浪 安全启航
成就不可预知的需求，防护不可预知的风险
白山云科技有限公司
Copyright © 2015-2022 Baishan. All rights reserved.
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
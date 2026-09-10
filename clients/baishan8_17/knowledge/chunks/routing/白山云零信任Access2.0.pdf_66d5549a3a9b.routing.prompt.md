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

Filename: 白山云零信任Access2.0.pdf
Document title: 白山云零信任Access2.0
Headings:
- 白山云零信任Access2.0
- 目录
- 01 背景和挑战
- 数字化时代企业IT架构变化
- 数字化时代新IT架构带来的挑战
- 法律法规驱动安全合规合法建设
- 中华人民共和国网络安全法
- 全国人民代表大会常务委员会公报2016·6
- 中华人民共和国主席令
- 中华人民共和国数据安全法
- 全国人民代表大会常务委员会公报2021·5
- 中华人民共和国个人信息保护法
- 2016年11月7日
- 第一章 总 则
- 2021年6月10日
- 全国人民代表大会常务委员会公报2021·6
- 2021年8月20日
- 如何破局？ — 依托政策及市场的指导
- 国家层面
- 企业层面
- 据Gartner预测
- 据IDC预测
- 零信任的发展历程
- 国内首批零信任专业认证

---BEGIN CONTENT SAMPLE---
[Page: 1]
## 白山云零信任Access2.0
基于零信任理念的全新安全架构体系
2 0 2 3 年 1 月

[Page: 2]
## 目录
背景和挑战 
基于零信任的解决方案 
应用场景及实践案例 
关于白山

[Page: 3]
## 01 背景和挑战
数字化时代下的挑战国家政策/市场预测

[Page: 4]
## 数字化时代企业IT架构变化
网络边界逐渐消失，传统安全架构无法满足业务发展需求

[Page: 5]
## 数字化时代新IT架构带来的挑战
数据泄露非法攻击“内鬼”影子资产层层跳转资源维护换网掉线访问延时内部员工外部伙伴内外资源行为管控
传统方式已经无法满足新IT架构的变化。安全和用户体验如何平衡？牺牲安全提升用户体验，还是降低用户体验提升安全性？

[Page: 6]
## 中华人民共和国网络安全法
(2016年11月7日第十二届全国人民代表大会常务委员会第二十四次会议通过）
目 录
健康发展，制定本法。
第一章总 则
第二章 网络安全支持与促进营、维护和使用网络，以及网络安全的监督管理，适用本法。
第三章 网络运行安全第一节 一般规定
第二节 关键信息基础设施的运行安全第四章 网络信息安全
第五章 监测预警与应急处置第六章 法律责任
第七章 附 则
全人才，建立健全网络安全保障体系，提高网络安全保护能力。
第一章 总 则
第一条为了保障网络安全，维护网络空间主权和国家安全、社会公共利益，保护公民、法人和其他组织的合法权益，促进经济社会信息化
第四条 国家制定并不断完善网络安全战略，明确保障网络安全的基本要求和主要目标，提出重点领域的网络安全政策、工作任务和措施。
第五条国家采取措施，监测、防御、处置来源于中华人民共和国境内外的网络安全风险和— 899 —

[Page: 6]
## 中华人民共和国主席令
第五十三号
《中华人民共和国网络安全法》已由中华人民共和国第十二届全国人民代表大会常务委员会第二十四次会议于2016年11月7日通过，现予公布，自2017年6月1日起施行。
中华人民共和国主席习近平2016年11月7日

[Page: 6]
## 中华人民共和国网络安全法
(2016年11月7日第十二届全国人民代表大会常务委员会第二十四次会议通过）
目 录
健康发展，制定本法。
第一章总 则
第二章 网络安全支持与促进营、维护和使用网络，以及网络安全的监督管理，适用本法。
第三章 网络运行安全第一节 一般规定
第二节 关键信息基础设施的运行安全第四章 网络信息安全
第五章 监测预警与应急处置第六章 法律责任
第七章 附 则
全人才，建立健全网络安全保障体系，提高网络安全保护能力。
第一章 总 则
第一条为了保障网络安全，维护网络空间主权和国家安全、社会公共利益，保护公民、法人和其他组织的合法权益，促进经济社会信息化
第四条 国家制定并不断完善网络安全战略，明确保障网络安全的基本要求和主要目标，提出重点领域的网络安全政策、工作任务和措施。
第五条国家采取措施，监测、防御、处置来源于中华人民共和国境内外的网络安全风险和— 899 —

[Page: 6]
## 中华人民共和国数据安全法
(2021年6月10日第十三届全国人民代表大会常务委员会第二十九次会议通过）
目 录
第一章 总则

[Page: 6]
## 中华人民共和国主席令
第八十四号
《中华人民共和国数据安全法》已由中华人民共和国第十三届全国人民代表大会常务委员会第二十九次会议于2021年6月10日通过，现予公布，自2021年9月1日起施行。
中华人民共和国主席习近平
2021年6月10日

[Page: 6]
## 中华人民共和国数据安全法
(2021年6月10日第十三届全国人民代表大会常务委员会第二十九次会议通过）
目 录
第一章 总则

[Page: 6]
## 中华人民共和国个人信息保护法
第二章 数据安全与发展
第三章 数据安全制度

[Page: 6]
## 2016年11月7日
第六章 法律责任
第四章 数据安全保护义务
第七章 附 则
第五章 政务数据安全与开放

[Page: 6]
## 第一章 总 则
第一条 为了规范数据处理活动，保障数据安全，促进数据开发利用，保护个人、组织的合法权益，维护国家主权、安全和发展利益，制定本法。
第二条 在中华人民共和国境内开展数据处理活动及其安全监管，适用本法在中华人民共和国境外开展数据处理活动，损害中华人民共和国国家安全、公共利益或者公民、组织合法权益的，依法追究法律责任第三条 本法所称数据，是指任何以电子或者其他方式对信息的记录。数据处理，包括数据的收集、存储、使用加工、传输、提供、公开等。数据安全，是指通过采取必要措施，确保数据处于有效保护和合法利用的状态，以及具条保障持续安全状态的能力。第四条 维护数据安全，应当坚持总体国家安全观，建立健全数据安全治理体系，提高数据安全保障能力。

[Page: 6]
## 中华人民共和国主席令
第九十一号
《中华人民共和国个人信息保护法》已由中华人民共和国第十三届全国人民代表大会常务委员会第三十次会议于2021年8月20日通过，现予公布，自2021年11月1日起施行。
中华人民共和国主席习近平
2021年8月20日

[Page: 6]
## 中华人民共和国个人信息保护法
(2021年8月20日第十三届全国人民代表大会常务委员会第三十次会议通过)
目 录
第一章 总 则
第二章 个人信息处理规则第一节 一般规定
第二节 敏感个人信息的处理规则
第一章 总 则
第三节 国家机关处理个人信息的特别规定
第一条 为了保护个人信息权益，规范个人
信息处理活动，促进个人信息合理利用，根据宪法，制定本法。

[... middle omitted ...]

[Page: 51]
## SaaS应用加速
• 客户终端通过轻量级客户端，接入白山自有边缘云网络，借助部署在全球的PoP节点，就近调度到SaaS应用边缘节点，以实现流畅访问
• 采用白山云自有加密传输协议，全程加密，保障数据安全

[Page: 51]
## 突尼斯 跨境应用加速
• 跨境应用加速服务，覆盖全球
• 依托白山云优质网络资源及融合网络，实现全球网络就近接入和跨地域部署尼
• 减少延迟、抖动、丢包等网络问题，为客户圣保罗提供高性能，高质量的网络加速服务

[Page: 52]
## 2021年可信云，白山云获评：
先进级
广域网用户零信任访问代表厂商
AAA级

[Page: 52]
## ABISHAN CLOUD
贵州白山云科技股份有限公司白山云网络安全同态云化（SASE）解决方案荣获
2021数字化赋能千行百业优秀解决方案
信息化建设服务平台二〇二一年十二月
白山云凭借其Baishan Canvas平台强大的「网络+安全+算力」能力，获评SASE成熟度能力先进级（全国6家之一）；作为广域网用户零信任访问的代表厂商，通过零信任安全能力评估（全国九家之一）并被选任 “零信任标准推进和测评实验室”副理事长单位，20项实审和授权专利 A Λ自

[Page: 53]
## 04关于白山
白山公司情况

[Page: 54]
## 关于白山
白山成立于2015年，作为国内领先的边缘云服务提供商，白山云科技通过打造面向开发者的可编程边缘网络，提供基于Serverless的中立、安全、快速、强大的混合边缘云服务。边缘云平台围绕基础设施、安全、开发者引擎三大产品线，构建CDN、智能DNS、SD-WAN、内容优化、WAF、DDoS防护、零信任安全接入、NG-SIEM、API全生命周期管理、应用集成编排等核心功能。
目前，我们已建立了遍布全球的边缘网络，超过1000个边缘节点，遍布海内外城市250+，每日处理全球请求数5000亿+，已覆盖互联网、政府、电商、游戏、能源交通、金融、制造、医疗、地产等众多行业，为1000+家企业客户提供安全可靠的高性能服务。

[Page: 55]
## 数字白山
5G/loT时代，让世界每一台设备都能高质量的连接
8
8地办公：北京、上海、深圳、广州、厦门、贵阳、西雅图、新加坡
700+ 
复合型创新人才结构，包括：各大一线云厂 
商、海外等人
67.6%技术人员占比
400+ 已提交专利申请
203已获得专利
5000亿+每日处理全球请求数5000亿+

[Page: 56]
## 大型互联网
JUMEI.COM

[Page: 57]
## Thanks
A 白山云科技BAISHANCLOUD
Copyright © 2015-2022 Baishan. All rights reserved.
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
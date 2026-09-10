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

Filename: 白山云渗透测试报告模板（demo）.pdf
Document title: 白山云渗透测试报告模板（demo）
Headings:
- XX公司XX系统渗透测试报告
- 版权说明
- 目录
- 1.渗透测试申明
- 1.1 保密申明
- 1.2 报告局限性
- 2.渗透测试概述
- 2.1 摘要
- 2.2 测试目的
- 2.3 测试信息
- 2.4 渗透测试人员
- 2.5 参考标准
- 2.6 渗透测试方式
- 2.7 渗透测试的必要性
- 3.渗透测试步骤
- 3.1 渗透测试工具
- 3.2 渗透测试流程
- 3.3 渗透测试方法
- 3.3.1 前期交互
- 3.3.2 信息收集
- 3.3.3 漏洞分析
- 3.3.4 漏洞利用
- 3.3.5 报告输出
- 4.漏洞详情

---BEGIN CONTENT SAMPLE---
[Page: 1]
# XX公司XX系统渗透测试报告
表格：文件类型 项目文档 密级 1商业秘密 编制人 版本 V1.0 批准人 涂子荣 批准日期 2023年03月15日
贵州白山云科技有限公司2023 年 xx 月 xx 日
表格1：
列包括：文件类型、项目文档、密级、1商业秘密。
文件类型为编制人；密级为版本；1商业秘密为V1.0。
文件类型为批准人；项目文档为涂子荣；密级为批准日期；1商业秘密为2023年03月15日。

[Page: 2]
## 版权说明
本文中出现的任何文字叙述、文档格式、插图、图片、方法、过程等内容，除另有特别注明，版权均为XX 公司和白山云所有，受到有关产权及版权法保护。任何个人、机构未经XX 公司和白山云的书面授权许可，不得以任何方式复制或引用本文的任何片段。
本文件包含了来自白山云科技的可靠、权威的信息，以及被检测单位信息系统的敏感信息，接受这份文件表示同意未经白山云书面请求和书面认可，不得复制，泄露或散布这份文件。如果你不是有意接受者，请注意对这份文件内容的任何形式的泄露、复制或散布都是被禁止的。

[Page: 3]
## 目录
1.渗透测试申明 .. 
1.1 保密申明 . 
1.2 报告局限性 
2.渗透测试概述 .. 
2.1 摘要 . 
2.2 测试目的 5 
2.3 测试信息 5 
2.4 渗透测试人员 5 
2.5 参考标准 . 6 
2.6 渗透测试方式 . C 
2.7 渗透测试的必要性 . 6 
3.渗透测试步骤 ... 
3.1 渗透测试工具 7 
3.2 渗透测试流程 
3.3 渗透测试方法 . 8 
3.3.1 前期交互 . .8 
3.3.2 信息收集 
3.3.3 漏洞分析 . .8 
3.3.4 漏洞利用 .8 
3.3.5 报告输出 .8 
4.漏洞详情 ...... 9 
4.1XXXXX 官网 9 
（一）任意目录遍历. .9 
4.2XXXXX 系统 . 10 
（二）平行越权漏洞 .10 
5.综合分析 .... . 11 
5.1 整体安全建议 . 12 
6.致谢 ........ . 13 
附录.漏洞等级说明 .. 13

[Page: 4]
## 1.1 保密申明
本报告由白山云科技编写，文档内容包含了xxx 渗透测试项目相关的秘密信息。查阅本报告表示阅读者同意对其内容保密，未经甲方或白山云科技书面授权，不得复制、泄露或散布此报告的全部或部分内容。

[Page: 4]
## 1.2 报告局限性
本次针对 xxx 官网 xx 端的渗透测试工作是自2023年xx月xx日正式启动，于xx 月xx日完成。渗透测试是针对当前已知安全漏洞进行的测试，测试结果主要以测试过程中收集的资料为依据，测试结果具有一定时效性，随着时间的推移，技术的更新，应用系统的修改或升级，此报告测试结果将逐渐失去参考性。

[Page: 4]
## 2.1 摘要
本次针对 xxx官网xx端进行渗透测试，白山云科技渗透测试小组于xxxx年xx月xx 日-xxxx年xx 月xx日，对 XX 系统进行了渗透测试工作，发现安全漏洞共计xxx个，高风险漏洞x个，中风险漏洞x个，低风险漏洞x个。
表格：测试对象 问题等级 种类 数量 安全问题名称 XX系统 严重问题 1种 1个 SQL 注入 中等问题 1种 1个 反射型跨站腳本攻击 1种 1个 暴力破解 轻度问题 1种 1个 明文传输 风险提示 1种 1个 绝对路径泄漏
表格1：
列包括：测试对象、问题等级、种类、数量、安全问题名称。
测试对象为XX系统；问题等级为严重问题；种类为1种；数量为1个；安全问题名称为SQL 注入。
测试对象为中等问题；问题等级为1种；种类为1个；数量为反射型跨站腳本攻击。
测试对象为1种；问题等级为1个；种类为暴力破解。
测试对象为轻度问题；问题等级为1种；种类为1个；数量为明文传输。
问题等级为风险提示；种类为1种；数量为1个；安全问题名称为绝对路径泄漏。

[Page: 5]
## 2.2 测试目的
渗透测试是由安全专家模拟黑客攻击行为，在远端或本地对应用系统实施的一种非破坏性入侵测试。渗透测试可以发现逻辑性更强、更深层次的安全隐患，并直观反映漏洞的潜在危害，为制定相应的安全措施与解决方案提供实际的依据。

[Page: 5]
## 2.3 测试信息
本次渗透测试服务范围如下：
表格：编号 应用系统名称 应用系统URL 应用系统运行环境 1 生产II测试
本次渗透测试方式（甲方提供）：
表格：测试账号权限 测试类型: 灰盒ll黑盒 测试途径： 现场Il远程 已有防御： 无llwaf
表格1：
列包括：编号、应用系统名称、应用系统URL、应用系统运行环境。
编号为1；应用系统运行环境为生产II测试。
表格2：
列包括：测试账号权限、、测试类型:、灰盒ll黑盒。
测试账号权限为测试途径：；第2列为现场Il远程；测试类型:为已有防御：；灰盒ll黑盒为无llwaf。

[Page: 5]
## 2.4 渗透测试人员
表格：各阶段负责人 姓名 人员部门/厂商 各阶段负责人职责 渗透测试人 白山云 渗透测试 渗透测试人 白山云 渗透测试 报告编写人 白山云 渗透测试报告撰写 报告审核人 白山云 渗透测试报告审核
表格1：
列包括：各阶段负责人、姓名、人员部门/厂商、各阶段负责人职责。
各阶段负责人为渗透测试人；人员部门/厂商为白山云；各阶段负责人职责为渗透测试。
各阶段负责人为渗透测试人；人员部门/厂商为白山云；各阶段负责人职责为渗透测试。
各阶段负责人为报告编写人；人员部门/厂商为白山云；各阶段负责人职责为渗透测试报告撰写。

[... middle omitted ...]

[Page: 12]
## （3）安装web 应用防火墙WAF
WAF检查web流量，从而找出可疑活动、封锁非法流量（垃圾邮件发送者、恶

[Page: 12]
## （4）数据备份
按月或周对整个网站的数据进行备案。根据数据存储容量、更新频率以及日常网站流量来制定备份计划。你可以将网站数据手动备份到一部单独本地计算机或云上。也可以使用自动备份工具。

[Page: 12]
## （5）使用 SSL
安全套接层（SSL）安全协议利用加密来确保 web 浏览器和服务器之间的通讯安全，将 http 网站转换成https网站。

[Page: 12]
## （6）渗透测试
可以聘请白帽子，他们能在黑客利用漏洞前便发现漏洞。这是保证网站安全的必要做法，每年至少进行一次。

[Page: 12]
## （7）使用CDN 加速
使用 CDN加速可以使用户通过最近的节点访问网站内容，从而提升网站的相应速度，之所以在这里提及 CDN 加速，是因为通过 CDN 加速可以隐藏服务器的真实 IP，从一定程度上可以规避DDOS 攻击。
安全问题日新月异，业务在发展，网络在变化，技术在变化，人员在变化，攻击手段也在不断变化。网络安全没有“一招鲜”的方式，需要在日常工作中，不断积累不断创新，不断适应变化，持续地构建自身的安全能力，才能面对随时
可能威胁系统的各种攻击，必须立足根本、打好基础，加强安全建设和优化安全运营过程，并针对各种攻击事件采取重点防护才是根本。

[Page: 13]
## 6.致谢
在本次远程渗透测试过程中，白山云科技感谢XX公司相关人员和在渗透测试过程中进行沟通、协调的相关部门和人员的大力配合，使得我们的工作能够顺利完成。

[Page: 13]
## 附录.漏洞等级说明
表格：安全风险状况说明 低危漏洞 安全漏洞一旦被利用，可能泄漏一些系统信息或有价值的信息，导致攻击者能够利用这些信息进行深入的攻击和探测，以获取大的权限和更多的信息 中危漏洞 安全漏洞一旦被利用，将直接导致攻击者获得一般的应用系统访问权限或敏感信息，或者能通过该漏洞进一步获取超级用户权限和机密信 M息。 高危漏洞 安全漏洞一旦被利用，将直接导致攻击者获得部分应用系统权限或重要敏感信息或较大经济损失。
表格1：
列包括：安全风险状况说明。
安全风险状况说明为低危漏洞；第2列为安全漏洞一旦被利用，可能泄漏一些系统信息或有价值的信息，导致攻击者能够利用这些信息进行深入的攻击和探测，以获取大的权限和更多的信息。
安全风险状况说明为中危漏洞；第2列为安全漏洞一旦被利用，将直接导致攻击者获得一般的应用系统访问权限或敏感信息，或者能通过该漏洞进一步获取超级用户权限和机密信 M息。。
安全风险状况说明为高危漏洞；第2列为安全漏洞一旦被利用，将直接导致攻击者获得部分应用系统权限或重要敏感信息或较大经济损失。。
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
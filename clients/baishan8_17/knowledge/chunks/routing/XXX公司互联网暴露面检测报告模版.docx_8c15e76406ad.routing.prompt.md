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

Filename: XXX公司互联网暴露面检测报告模版.docx
Document title: XXX公司互联网暴露面检测报告模版
Headings:
- （文档开头）
- 网站风险概览
- 风险信息资产详情
- 1.1 高风险资产业务类型分布统计详情
- 1.2 中风险资产业务类型分布统计详情
- 信息资产暴露风险
- 信息资产收敛处置建议
- 附件

---BEGIN CONTENT SAMPLE---
[Page: 1]
（文档开头）
XXX公司互联网暴露面检测报告
2023-01-01

[Page: 1]
# 网站风险概览
2023年1月1日，我司对XXX公司进行了互联网暴露面检测，目前发现XXX个相关资产。存在XXX系统暴露在公网的不安全场景。这种不安全场景可能会泄露贵公司相关敏感信息，攻击者可能会通过漏洞利用、账密爆破等威胁行为，直接窃取敏感数据，获取服务器权限。建议下架不再使用的业务站点，核心业务系统源站疑似暴露，建议收敛到内网或vpn下，如果需开放公网，建议云防护，并做好监控。详细的整改建议请参考第四部分-信息资产收敛处置建议。

[Page: 1]
# 风险信息资产详情
本次检测共发现信息资产数据XXX条，通过人工风险识别后，发现有XXX个高风险资产，XXX个中风险资产。下面会分别对高风险资产和中风险资产，从业务类型上进行分布统计。
总体高、中、低风险概览图如图所示：
Series1 高风险 295 中风险 47 低风险 103

[Page: 1]
## 1.1 高风险资产业务类型分布统计详情
本次检测高风险资产业务类型的分布如下图所示：
**插入图表**
表格：业务类型 个数 核心业务系统 管理系统-登录页 总计
贵公司XXX系统，暴露了公司客户大量信息，疑似业务核心资产，建议接入云防护并收敛到内网或VPN下。建议对余下暴露的高风险资产进行进一步的确认，优先收敛到内网下，如果需开放公网，建议云防护，检测账密强度并做好监控。
表格1：
列包括：业务类型、个数。
业务类型为核心业务系统。
业务类型为管理系统-登录页。
业务类型为总计。

[Page: 1]
## 1.2 中风险资产业务类型分布统计详情
本次检测中风险资产业务类型的分布如下图所示：
**插入图表**
表格：业务类型 数量 CentOS 默认页面 JSON数据 信息系统-首页 总计
对于接口类的业务，建议确认接口的业务场景以及对应业务，关闭非必要的接口，业务接口建议接入云防护，并检查接口的安全设置。对于默认界面业务，建议确认业务是否还在使用，以及是否存在源站暴露的情况，暴露的话建议接入云防护。对于信息系统业务，建议确认是否存在源站暴露的情况，暴露的话建议接入云防护。
表格1：
列包括：业务类型、数量。
业务类型为CentOS 默认页面。
业务类型为JSON数据。
业务类型为信息系统-首页。
业务类型为总计。

[Page: 1]
# 信息资产暴露风险
信息资产暴露的过程中，不可避免的会出现信息特征的暴露。信息特征是指Web应用程序、数据库、中间件上能标识对象类型的一段特征信息，在渗透测试信息收集环节中可以快速识别目标服务。大部分应用组件都存在足以说明当前服务名称和版本的特征，攻击者可以通过识别这些特征从而获取当前服务信息。
常见利用方式如下：
• 1. 依据获取到的指纹信息进行公开漏洞检索，例如：攻击者通过指纹识别发现某个业务系统使用某开源组件或者商业软件搭建，通过检索发现该版本存在的系统配置文件信息泄露漏洞或者其他已公开漏洞，攻击者可能利用该漏洞未授权查看配置文件并发现包括数据库连接的用户名、密码等敏感信息，再进一步获取数据库权限和数据；
• 2. 可通过IT组件指纹信息在互联网上获取所对应的源码，通过白盒审计进行深度的漏洞挖掘，为攻击提供最新的利用方式（0Day）；
• 3. 在众多暴露的信息资产中寻找“影子资产”（影子资产通常指不在企业内IT管理部门或IT安全部门管辖和预期范围内的IT资产，可能是IP服务器、对外开放的服务或数据库，也可能是云资源等，它们由于没有良好的管理措施和责任部门，缺少必要的防护，安全性普遍较差），针对其进行攻击，并取得权限后进行内网漫游，获取更多企业内权限和数据。

[Page: 1]
# 信息资产收敛处置建议
信息资产暴露面的收敛，主要需要考虑3方面的场景：
• - 确认哪些系统或服务可以进行收敛和关闭，哪些属于“影子资产”；
• - 确认哪些部门负责进行收敛和关闭，“影子资产”归属的部门；
• - 对必须开放的系统和服务进行风险评估。
在这基础上，需要关注：
• 1. 对信息系统暴露面数据进行服务类型和协议甄别、当前开放性验证、同服务不同协议或同业务不同IP去重、历史已确认系统排除、疑似资产的确认（包括疑似资产是否归属本组织，是否属于伪造、诈骗站点，是否存在黄赌毒信息和其他违规内容等）等工作，得到当前需处置列表，对于伪造和诈骗网站资产等，应联系相关部门进行关停或下线处置；
• 2. 对当前需处置列表进行影子资产排查，主要通过与CMDB和相关部门协同等技术与管理手段，获悉准确分类；
• 3. 对影子资产进行处置，对于必要开放的资产，明确其责任部门并纳入IT管理和安全管理范畴，对于可关闭和收敛的资产进行关闭和收敛处置；
• 4. 对非影子资产进行处置，对于可关闭和收敛的资产进行关闭和收敛处置；
• 5. 由以上工作输出的不可关闭和收敛的信息资产，进入本司风险管理流程，从信息系统暴露面数据中提取交互系统、CDN、组件和版本等信息，进行常态化、定期和事件型风险评估、渗透测试、安全运营、漏洞应急响应等工作。

[Page: 1]
# 附件
详情见附件：
《XXX公司-信息系统数据.xlsx》
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
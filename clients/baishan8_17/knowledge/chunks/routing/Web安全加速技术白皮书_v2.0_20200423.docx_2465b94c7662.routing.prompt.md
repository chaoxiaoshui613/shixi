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

Filename: Web安全加速技术白皮书 v2.0 20200423.docx
Document title: Web安全加速技术白皮书 v2.0 20200423
Headings:
- （文档开头）
- **保密申明**
- **Web安全加速产品架构**
- **功能模块和技术实现**
- **2.1 漏洞入侵防御**
- **2.1.1 模块说明**
- **2.1.2 原理和技术实现**
- **2.2 Web蜜网**
- **2.2.1 模块说明**
- **2.2.2 原理和技术实现**
- **2.3 内容安全**
- **2.3.1 模块说明**
- **2.3.2 原理和技术实现**
- **2.3.2.1 工作原理与核心功能**
- **2.3.2.2 核心功能技术实现**
- **2.4 精准访问控制**
- **2.4.1 模块说明**
- 2.**4.2 原理和技术实现**
- **2.5 ADS**
- **2.5.1 模块说明**
- **2.5.2 原理和技术实现**
- **2.5.2.1 工作原理与核心功能**
- **2.6.2.2 核心功能技术实现**
- **2.5 CDN加速**

---BEGIN CONTENT SAMPLE---
[Page: 1]
（文档开头）
Web安全加速产品技术白皮书
上海云盾科技有限公司
2020年4月
表格：版本 完成时间 起草人 修订 v1.0 2020年4月21日 朱传江、刘美麟 朱传江、刘美麟 v2.0 2020年4月23日 高力、刘贺 朱传江、刘美麟
表格1：
列包括：版本、完成时间、起草人、修订。
版本为v1.0；完成时间为2020年4月21日；起草人为朱传江、刘美麟；修订为朱传江、刘美麟。
版本为v2.0；完成时间为2020年4月23日；起草人为高力、刘贺；修订为朱传江、刘美麟。

[Page: 1]
# **保密申明**
本文为上海云盾信息技术有限公司Web安全加速产品核心技术秘密和商业秘密，文中出现的任何文字叙述、文档格式、插图、照片、方法、过程等内容，除另有特别注明，仅供内部学习使用，禁止外部传播。
任何个人、机构在履行商业合作过程中，以任何方式获知了本文，均对本文负有保密义务，不得向任何第三方透露或泄露其中部分或全部内容。否则，我方有权追究泄密方法律责任，并且由此产生的一切后果由泄密方承担。

[Page: 1]
### **2.1.1 模块说明**
漏洞入侵模块由自动机算法驱动，基于语义分析引擎、规则引擎和机器学习引擎三大部分，面向针对Web系统脆弱性造成的入侵行为进行检测和处置。自动机算法驱动引擎可灵活调配三大核心检测引擎对威胁进行检测，三大核心检测引擎极大程度地提升了漏洞检测的准确率和召回率，具有很强的抗干扰性；同时，风险决策模块和风险处置模块可以依据检测结果进行决策和处置，使整个威胁防御过程更灵活，更贴合用户需求。
同时，针对Webshell，该模块提供了专门的完全基于机器学习的检测引擎，以确保精确识别真正的Webshell。这种检测方式无需考虑Webshell源文件进行如何的变形及加密，亦无需考虑请求通信中是否含有特征，只要黑客攻击者尝试访问Webshell时，均可被识别。

[Page: 1]
### **2.1.2 原理和技术实现**
• - **“1+3”核心防护体系**
漏洞防护核心体系主要由“1+3”防护体系构成，“1”指的是自动机算法驱动机制，“3”则指的是由规则检测引擎、语义检测引擎、机器学习模型检测引擎这三大引擎组成。
**规则检测引擎**，主要用于紧急漏洞、新型漏洞、0day漏洞等快速响应、有效实施防护，达到快速响应、快速防护、及时阻断新型漏洞对应用及业务造成攻击的风险。之所以仍保留规则检测引擎，正是由于其具备天生的可靠性、可控性、灵活性。试想下，在新型漏洞出现的时候，并且恰好现有的语义检测引擎和AI模型检测引擎均不能识别时，此时若针对该新型漏洞，进行新的机器学习模型训练迭代，一方面新的机器学习模型进行训练迭代，需要足够的新型样本数据，这就需要一个前提条件，要准备足够的样本数据，另外还要考虑训练时长及精度的参数调优等问题，在及时性以及效果上很难保证快速响应、快速防护；同样的对于语义检测引擎，我们能要考虑新型攻击的指纹特征、语法树构建等因素，甚至需要完善内部的代码处理逻辑，并进行新的编译与发布。
总而言之，规则检测引擎与其他的引擎相比，在快速响应、快速防护、灵活调整、可控性强上仍具备其天然优势。
**语义检测引擎**，主要用于应对各种绕过手法，目前支持SQL注入语义检测和XSS注入语义检测。SQL注入和XSS注入是最容易出现且容易被利用的攻击，对于黑客攻击者来说，也总是喜爱尝试寻找SQL或XSS的注入点，一旦发现业务系统中存在SQL注入点或XSS注入点，则会重点作为攻破的入口之一， 可谓是业务系统漏洞的重灾区。即便业务系统业务接口逻辑中做了一些安全策略或者开启了漏洞防护功能，黑客也总是绞尽脑汁进行各种尝试，试图寻找绕过点。攻击者通常会利用一种技术思想---Fuzzing技术（模糊测试），作为绕过防护尝试的方针。总体思路就是利用脚本或工具，在主体的注入语句中掺杂一些干扰因素、特殊字符符号或构建、拼接成较为独特的语句，这对于漏洞防护体系来说，特别是仅依靠正则表达式规则的防护来说，对抗成本和要求是较为严格的。
语义检测，是不同于规则检测SQL注入防护、XSS注入防护的另外一种检测方法，在对抗SQL注入、XSS注入的各类奇葩绕过上具有天然的抗干扰能力，透过“表面现象看本质”，在引擎的内部层层剥离语句，排除干扰因素，构建识别其本质涵义。所以，语义检测上对SQL注入和XSS注入的识别不仅仅效果好、抗干扰能力强，而且误报率极小。
**机器学习模型检测引擎**，则主要作为实时漏洞防护体系中最后一道主要防线，弥补剩下的、极小概率未知的攻击威胁。通过海量攻击威胁数据训练出的机器学习模型，依靠其自身的泛化学习能力，承担着对经过语义分析引擎和规则分析引擎检测后，仍具备可疑攻击风险的请求报文进行进一步的深入检测。目前，机器学习模型检测引擎中内置了三种攻击类型的检测：SQL注入防护、XSS注入防护、命令执行防护。由于应用场景为边缘节点上的实时检测，而机器学习模型在检测时会进行大量的向量转化与计算，属于CPU计算密集型，为了减低计算带来的性能损失，避免模型计算给访客带来访问不佳体验，所以我们在设计上，将机器学习模型检测放在了检测系统中靠后的位置，而且可以进行机器学习模型检测的报文要具备一定的感兴趣特质（即达到一定的可疑性）。经过机器学习模型计算，输入的报文最终会计算出一个0-1之间的值，可以简单的理解为一个概率值，越接近于1则说明其具备攻击的可能性越高。

[... middle omitted ...]

• - 除 80、8080 和 443、8443 端口指定协议外，其他允许使用的非标端口具有优先占用原则
• - 回源到 IP 请填写服务器 IP 地址，回源到域名请填写对应域名（支持一条域名并且不能是源站域名本身）
• - 使用HTTPS协议请上传 SSL&TLS 并开启 HTTPS，否则将影响站点正常访问
• - 不支持端口：21, 22, 23, 25, 68, 135, 139, 445, 593, 873, 1068, 1111, 1434, 1871, 2121, 3208, 4331, 4334, 4444, 4510, 4557, 5152, 5153, 5154, 5554, 5800, 5900, 9995, 9996, 45050, 45060, 65432, 65050, 64150, 64151, 61081, 10050, 32767
(3) 等待审核。配置成功后，等待审核，在域名列表页面中可以查看到当前域名所使用的接入方式；
(4) 审核通过后点击复制别名按钮，复制后转到该域名的DNS下修改解析记录，解析生效后，复制业务列表域名接入模式中CNAME旁边小图标；
(5) 修改DNS解析记录。
• - DNSpod的DNS：
第一步，登陆自己域名的DNS账号，点击域名。
第二步.添加解析记录
例如：您要将www.test.com、test.com解析到红网卫士，只需删除www和@（@代表顶级域名test.com）的A记录，然后添加www和@的cname解析记录。（记录值为对应的红网卫士服务别名。）
• - 新网DNS：
第一步，登陆http://dcp.xinnet.com，点击mydns ,点击添加别名解析记录。
例如：www.test.com 添加别名为www，别名主机为对应的红网卫士服务别名。
其他主机记录同上。
备注：新网DNS不支持@做别名解析。
• - 万网DNS：
第一步，登陆我的万网账号，点击域名列表。
第二步，选择域名，点击域名解析。
第三步，新增相应的cname解析记录，记录值处输入YUNDUN服务别名（进行此操作前，需要删除要解析的主机记录的A记录）。
注1：如果您的域名提供商不在上述例子内，也可参考以上操作步骤。
注2：如果您的域名使用的DNS不支持@做别名解析，也可以只接入除@之外的其他主机记录。但这样操作的话，您域名的@记录并不在Web安全加速服务的保护范围内，黑客有可能由此绕过防护直接攻击您的源。我们建议您修改DNS，选择支持@做别名解析的DNS服务商，例如DNSpod，也可使用YUNDUN的免费DNS安全加速。
(6) 审核通过并等待解析生效后，可自行测试是否接入。
测试方法：使用ping命令，ping您的域名，返回Web安全加速节点IP即表明已接入Web安全加速服务。或用测试工具测试也可以。
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
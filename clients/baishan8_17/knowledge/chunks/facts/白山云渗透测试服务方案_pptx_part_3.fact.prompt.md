You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

Use these predicate types:
- has_attribute   — 具有静态属性、指标或描述
- has_event       — 发生带时间锚点的事件或状态变化
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like. The only exception is has_event: its object is a concise event name and the pipeline will materialize an event node after validating the evidence.
3. Choose the representation that matches the assertion, not the document title or domain:
   - has_event: a real action, state transition, achievement, release, approval, failure, or other occurrence with an explicit temporal anchor. The object is the short event name WITHOUT the date; the context must retain the exact date/period and event wording.
   - has_attribute: a static property, metric, literal value, description, contact detail, or other fact that should remain attached to the subject rather than becoming a node.
   - Other predicates: a supported semantic relation. Do not select part_of, depends_on, uses, or has_capability merely because entities occur in the same dated list or table row.
   - Record metadata alone (certificate number, patent number, application/issue/expiry date, model number, report field) is not an event. Keep it as has_attribute evidence unless the source explicitly states a real change or achievement.
4. confidence: high = explicitly stated, medium = clearly implied, low = inferred
5. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
6. Use has_contact only for a real public contact endpoint: a phone, email, website, or similar reachable entry paired with a contact label such as phone, hotline, email, website, or customer service. Keep the label and exact value together as the object; contact endpoints may become entities. A generic 'label: value' pattern is not contact. Dates, people, certificate/patent/report numbers, model numbers, addresses in records, and arbitrary table fields must never use has_contact.
   Only a real explicit public contact endpoint may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities. A dated achievement is still allowed as has_event; the metric belongs in that event's evidence.
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
7. Only extract facts with clear supporting text — don't invent
8. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "has_event|has_attribute|provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "event|attribute|capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: 白山云渗透测试服务方案.pptx [part 3]

Known glossary terms (reference these as subjects):
  - 上海云盾信息技术有限公司 (primary) — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - SQL注入 — [concept] aliases=SQLInjection 一种常见的Web攻击方式，通过注入SQL语句进行攻击。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - .a — [concept] iOS静态库文件格式
  - 0day漏洞 — [concept] aliases=零日漏洞 0Day漏洞，指尚未公开的软件漏洞。
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源IP — [concept] 源站的 IP 地址
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 盾眼 — [product] 云盾推出的安全产品
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 安全扫描 — [concept] 包括Web扫描、主机扫描、端口探测的安全检测手段
  - 高危漏洞 — [concept] 风险等级高的漏洞
  - 中危漏洞 — [concept] 风险等级中等的漏洞
  - 内部测试 — [concept] 从内部网络进行的渗透测试
  - 外部测试 — [concept] 从外部网络进行的渗透测试
  - 测试方式 — [concept] 测试的具体方法或手段
  - 跨站脚本 — [concept] aliases=XSS 跨站脚本攻击，一种在网页中注入恶意脚本的漏洞类型
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 黑盒测试 — [concept] 一种渗透测试方法，测试人员对系统内部信息一无所知。
  - 灰盒测试 — [concept] 介于白盒测试与黑盒测试之间的一种渗透测试方法，测试人员仅知晓部分系统信息。
  - Apache — [product] 一种广泛使用的开源Web服务器软件
  - Shell — [concept] 操作系统的命令行解释器
  - 项目经理 — [concept] 负责管理渗透测试项目的人员角色
  - 渗透测试工程师 — [concept] 执行渗透测试的技术人员
  - 漏洞复核专家 — [concept] 负责评估渗透测试质量和漏洞修复情况的专业人员。
  - YUNDUN盾眼实验室 — [product] aliases=盾眼实验室 白山云的安全研究实验室，持续进行安全攻防研究。
  - 渗透测试用例 — [concept] 用于渗透测试的测试案例集合
  - 主机漏洞扫描 — [concept] 扫描主机设备以发现安全漏洞的技术
  - 逻辑权限 — [concept] 指因业务逻辑设计缺陷导致权限控制失效的漏洞类型
  - 敏感信息泄露 — [concept] 指系统或应用中敏感数据被未授权访问或暴露的安全漏洞类型
  - 任意文件上传 — [concept] 允许上传任意文件的安全漏洞
  - 白盒测试 — [concept] 一种渗透测试方法，测试人员拥有系统全部信息。
  - 渗透测试服务流程 — [concept] 渗透测试服务的标准流程，包括情报搜集、威胁建模、漏洞分析、渗透攻击、分析评估等阶段。
  - 情报搜集 — [concept] 渗透测试流程中的第一阶段，收集目标系统信息。
  - 威胁建模 — [concept] 渗透测试流程中的阶段，用于识别和分析潜在威胁。
  - 漏洞分析 — [concept] 渗透测试流程中的阶段，分析已发现的漏洞。
  - 渗透攻击 — [concept] 渗透测试流程中的阶段，利用漏洞进行攻击测试。
  - 渗透测试实施过程规划 — [concept] 对渗透测试实施过程进行规划，包括信息收集、漏洞利用、复测等步骤。
  - 扫描分析 — [concept] 一种常见的渗透测试手段，通过扫描分析目标系统。
  - 溢出测试 — [concept] 一种常见的渗透测试手段，测试系统是否存在溢出漏洞。
  - 口令爆破 — [concept] 一种常见的渗透测试手段，通过暴力破解口令。
  - 社会工程学 — [concept] 一种常见的渗透测试手段，利用人际交往获取信息。
  - 客户端攻击 — [concept] 一种常见的渗透测试手段，针对客户端进行攻击。
  - 中间人攻击 — [concept] 一种常见的渗透测试手段，攻击者介入通信双方之间。
  - 前期准备阶段 — [concept] 渗透测试服务流程中的准备阶段，包括沟通和授权。
  - 测试阶段实施 — [concept] 渗透测试服务流程中的实施阶段，包括工具辅助和专家渗透。
  - 工具辅助 — [concept] 使用自动化安全扫描工具进行初步信息收集等工作的阶段。
  - 专家渗透 — [concept] 由专家根据收集的信息进行人工深入渗透测试的阶段。
  - 复测阶段实施 — [concept] 客户整改后进行的回归测试阶段。
  - 客户整改 — [concept] 客户针对渗透测试发现的问题进行整改或加固。
  - 改后复测 — [concept] 整改后进行的二次复测。
  - 成果汇报阶段 — [concept] 整理渗透测试服务输出成果并进行汇报的阶段。
  - 安全风险状况分级 — [concept] 对安全风险状况进行分级。
  - 项目管理 — [concept] 白山云为渗透测试服务提供的专业项目管理。
  - Apache反序列化 — [concept] 针对Apache组件反序列化漏洞的攻击类型
  - 垂直越权 — [concept] 指低权限用户能够访问或操作高权限功能的安全漏洞类型
  - 代码审计 — [concept] 对源代码进行安全审查以发现漏洞的过程
  - Getshell — [jargon] 获取系统命令行执行权限的攻击行为
  - 互联网 — [concept] 全球性的计算机网络系统
  - Web应用 — [contact] 通过浏览器访问的应用程序类型


Note: The entity marked (primary) is the client's main organization. All supplied documents belong to this client. Document content may implicitly describe its attributes, capabilities, or business even when the entity name is not explicitly mentioned in the text. Link such claims to the (primary) entity, but keep people, identifiers, dates, and contact values as evidence unless the document explicitly states a semantic relationship.
---BEGIN DOCUMENT---
## **渗透测试主要方式**
• - 按测试的位置划分
• - 按测试的方法划分
• - **内部测试：测试人员到达用户工作现场，接入到用户的办公网络甚至业务网络中。免去了测试人员从外部绕过防火墙、入侵保护等安全设备的工作。一般用于检测内部威胁源和路径。**
• - **外部测试：** 从互联网访问用户的某个接入到互联网的系统进行测试。主要用于检测外部威胁源和路径。
• - **黑盒测试** ：渗透者完全处于对系统一无所知的状态。
• - **白盒测试** ：白盒测试与黑箱测试恰恰相反，测试者可以通过正常渠道向被测单位取得各种资料，这类测试的目的是模拟企业内部雇员的越权操作。
• - **灰盒测试** ：介于白盒测试与黑盒测试之间。灰盒测试被测单位中仅有极少数人知晓测试的存在，被测单位相关人员将告诉测试人员被测系统部分信息但并非所有信息，辅助进行测试。能够有效地检验单位中的信息安全事件监控、响应、恢复是否符合预期应急响应效果。
## **渗透测试服务流程**
情报搜集
威胁建模
漏洞分析
渗透攻击
分析评估、结果呈现
• - 04
• - 渗透测试实施过程
• - 白山云科技
## **渗透测试实施过程规划**
• - 利用公开域查询、扫描、嗅探以等手段收集测试系统大量信息，从中提取有用信息。
• - 对收集的敏感或者漏洞信息进行利用。常见渗透测试手段：扫描分析、溢出测试、口令爆破、社会工程学、客户端攻击、中间人攻击等。
• - 修复完成后对修复结果进行复测，检测修复效果，并完成复测报告。
• - 确认授权测试范围
• - 确定项目接口人信息
• - 确认报告模板
• - 确认安全检查项
• - 使用专业扫描器
• - 互联网IP漏洞扫描
• - 集团互联网系统扫描
• - 分公司互联网系统扫描
• - 项目总结汇报，交付渗透测试报告。
## **渗透测试人员安排**
为了防止提供漏洞检测后的结果发生漏测及误报的情况，白山服务人员，会对应用系统实施双人交叉的检测方法，将会分为A组和B组，两组人员同时对同一个业务系统做渗透测试以及测试后发现的相关的漏洞进行交叉验证，交叉测试等工作。
A组成员
业务系统
A组和B组在完成双方任务后，由项目经理安排漏洞复核专家评估，对渗透质量及漏洞修复情况做验证
B组成员
## **服务流程**
• - 前期准备阶段
• - 测试阶段实施
• - 在实施渗透测试工作前，技术人员会和客户对渗透测试服务相关的技术细节进行详细沟通**并获得授权**。由此确认渗透测试的方案。
• - **方案内容**
• - 渗透测试范围
• - 测试来源(IP)
• - 最终对象
• - 测试方式
• - 测试时间
• - ……
• - **工具辅助**
• - 在测试实施过程中，白山云安全测试人员首先使用自动化的安全扫描工具，完成初步的信息收集、服务判断、版本判断、补丁判断等工作。
• - **专家渗透**
• - 根据收集的各类信息进行人工的进一步渗透测试深入。
• - 结合自动化测试和人工测试两方的结果，测试人员需整理渗透测试服务的输出结果并编制渗透测试报告，最终提交客户和对报告内容进行沟通。
## **渗透测试成果**
• - 复测阶段实施
• - **客户整改**，在经过第一次渗透测试报告提交和沟通后，等待客户针对渗透测试发现的问题整改或加固。
• - **改后复测，** 经整改或加固后，测试人员进行回归测试，即二次复测。复测结束后提交给客户复测报告和对复测结果进行沟通。
• - 成果汇报阶段
• - 根据一次渗透测试和二次复测结果，整理渗透测试服务输出成果，结果汇报。
## **安全风险状况分级**
• - 05
• - 服务优势
• - 白山云科技
## **白山云盾渗透测试服务优势**
• - 项目化服务，双组测试
• - 白山云为渗透测试服务提供专业的**项目管理**，每个渗透测试服务配置项目经理、**双组**渗透测试工程师、漏洞复核专家。全过程按渗透测试流程服务流程标准化管理。
• - 十年攻防研究，专业的渗透团队
• - 针对业务定制服务，降本提效，安全有效
• - 白山云有着专业的安全研究团队，YUNDUN盾眼实验室持续十年进行安全攻防研究，通过长期攻防对抗，积累了**上万条**渗透测试用例，及时掌握热门漏洞和0DAY漏洞，均有效运用在渗透测试服务中。
• - 多样的服务模式，可针对业务**定制**渗透服务，包括测试方式、服务套餐、业务针对性测试等，可满足客户各类的渗透测试场景。
• - 06
• - 案例分享
• - 白山云科技
## **案例-某大型金融企业互联网-持续8周多种检测一同实施**
**服务内容**
• - 资产扫描排查
• - 主机漏洞扫描
• - WEB应用漏洞扫描
• - Web应用人工渗透测试
• - 报告编写
• - 复测
**项目周期：** 持续8周
**服务成果**
• - 发现漏洞**407**个，客户确认接收344个，其中高危漏洞190个，中危漏洞154个；
表格：漏洞类型 
发现漏洞数量 
其他说明 
SQL注入 
80 
测试过程中Get shell 系统5个，最高单系统漏洞产出67高7中（渗透+代码审计） 
敏感信息泄露 
35 
逻辑权限 
26 
Apache 反序列化 
6 
任意文件上传下载 
6 
…… 
……
表格1：
列包括：漏洞类型、发现漏洞数量、其他说明。
漏洞类型为SQL注入；发现漏洞数量为80；其他说明为测试过程中Get shell 系统5个，最高单系统漏洞产出67高7中（渗透+代码审计）。
漏洞类型为敏感信息泄露；发现漏洞数量为35。
漏洞类型为逻辑权限；发现漏洞数量为26。
漏洞类型为Apache 反序列化；发现漏洞数量为6。
漏洞类型为任意文件上传下载；发现漏洞数量为6。
漏洞类型为……；发现漏洞数量为……。
## **案例-某国有企业-每季度实施一次，周期性渗透**
**项目情况**
• - **测试频率：** 定期开展渗透，每季度执行一次，每次测试应用系统6-8个
• - **测试成果：** 3个季度渗透测试，共交付漏洞**89**个；单季度测试交付漏洞约**30**个；
**最近一次季度渗透交付成果展示**
• - 共发现28个漏洞
• - 其中XSS共14个、垂直越权共2个、SQL注入1个等
## **乘风破浪，安全起航**
成就不可预知的需求，防护不可预知的危险
白山云科技有限公司
Copyright © 2015-2022 Baishan. All rights reserved.
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
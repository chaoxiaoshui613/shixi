You are a knowledge graph relation extraction expert. Extract semantic relationships between known glossary terms from the document.

Use these relation types:
- is_a            — 子类/特化关系
- part_of         — 组成部分关系
- depends_on      — 依赖关系
- enhances        — 增强/提升关系
- competes_with   — 竞品关系
- synonym_of      — 同义关系

Rules:
1. BOTH subject AND object MUST exactly match a term from the provided list
2. If a term name appears in the text but is NOT in the glossary list, skip it
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this relation (Chinese, 10-100 chars)
5. Only extract relations with clear supporting text — don't invent
6. A dated statement, timeline item, sequential log, or table row may mention multiple terms without asserting a relationship between them. Never infer depends_on, part_of, is_a, or any other relation from co-occurrence in such a record. Extract only when the same evidence explicitly states the relation.
7. Prioritize non-obvious relations that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"relations":
{"relations": [
  {"subject": "term_A", "relation": "depends_on", "object": "term_B",
   "confidence": "high", "context": "原文证据..."}
]}

---

Document: 白山云渗透测试服务方案.pptx [part 15]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - .a — [concept] iOS静态库文件格式
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 漏洞扫描 — [concept] 基于漏洞库对主机、数据库、应用系统进行漏洞检测的技术
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 内部测试 — [concept] 从内部网络进行的渗透测试
  - 外部测试 — [concept] 从外部网络进行的渗透测试
  - 黑盒测试 — [concept] 一种渗透测试方法，测试人员对系统内部信息一无所知。
  - 灰盒测试 — [concept] 介于白盒测试与黑盒测试之间的一种渗透测试方法，测试人员仅知晓部分系统信息。
  - 项目经理 — [concept] 负责管理渗透测试项目的人员角色
  - 漏洞复核专家 — [concept] 负责评估渗透测试质量和漏洞修复情况的专业人员。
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
  - 互联网 — [concept] 全球性的计算机网络系统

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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
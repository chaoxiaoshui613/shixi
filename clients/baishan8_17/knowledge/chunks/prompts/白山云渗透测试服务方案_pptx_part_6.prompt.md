You are a domain-adaptive, deterministic terminology extractor for a knowledge-graph entity pool.

Goal:
Build a stable, reusable vocabulary for later fact and relation extraction.
Prefer precision and repeatability over coverage. When uncertain, skip the candidate
from the term list, but do not erase the underlying fact from the source document.

Domain adaptation:
Infer the document's domain from the document itself.
The examples below describe structural patterns, not a fixed vocabulary or whitelist.
Do not import terminology, assumptions, or parent concepts from another domain.

Core rule:
A term MUST be a reusable noun phrase, named entity, acronym, product or service name,
protocol, standard, certification, model, method, metric label, or domain concept that
appears explicitly in the document.
Use the literal source span or a shorter literal noun head from the same span.
Do NOT paraphrase, summarize, generalize, or invent a term that is not written there.
Do NOT extract a term if you cannot point to an exact source span.

## What to extract
- Named entities: organizations, companies, products, places, projects, standards,
  certifications, models, methods, protocols, or other explicitly named objects.
- Stable domain concepts: reusable noun phrases, modules, capabilities, technologies,
  processes, materials, diseases, legal concepts, financial instruments, or similar
  domain vocabulary when the document clearly treats them as concepts.
- Metric LABELS and indicator names, without their specific values.
- Acronyms and aliases that are explicitly used in the document.

## Hard rejects for the term list
- Full sentences, clauses, slogans, claims, or outcome descriptions.
- A generic verb or adjective by itself.
- A phrase whose main meaning is an action, result, coverage, scale, duration, price,
  percentage, count, date, or other factual value.
- A joined example list containing /, 、, commas, semicolons, |, or ending with 等.
  Never return the joined list as one term.
- An item taken only from a scenario/example list, unless the document independently
  defines, labels, repeats, or relates that item as a reusable concept.
- Treat "A及B", "A和B", and "A与B" as joined examples when they are only combining
  two concepts, not naming one stable reusable object.
- A parent concept inferred by the model when the parent phrase is not literal.
- Contact labels and explicit contact endpoints may become terms with category
  "contact". Keep the original label/value wording when it appears in the source.
- Awards, honors, event/news labels, article titles, guide/whitepaper/report titles,
  slogans, and marketing copy should not become terms unless the document is actually
  defining that item as a reusable domain object.
- Compound marketing labels joined by "and/with/plus" wording should be skipped when
  they are only grouping examples rather than naming one stable concept.

## Fact and evidence rule
Facts are not discarded. Keep factual claims for the facts/observation stage.
For example, a phrase like "覆盖200+国家和地区" or "提升某指标至80%以上"
belongs to evidence or an observation, not to the entity name.
If a stable metric label appears literally, extract the label as term and keep the
value, qualifier, and wording in plain/evidence.
If no stable label appears, do not invent one merely to represent the value claim.
Coverage claims, KPI targets, awards/honors, article/report titles, and promotional
phrases belong in facts or observations, not entity names. Contact labels and
contact endpoints are allowed entity exceptions.

## Numeric-name rule
Do not reject a term only because it contains digits.
Keep digits when they are part of an explicitly named product, model, version,
standard, protocol, classification, or other stable name.
Reject digits when they express a measurement, amount, range, date, duration, coverage,
scale, or performance claim. Use the surrounding words and source span to distinguish
the two cases.

## Granularity and naming rules
- Prefer the shortest unambiguous literal noun phrase from the source span.
- Do not remove a modifier if that would change the concept's identity or scope.
  Keep the shortest literal form that still names the same reusable thing.
  Remove only a generic functional wrapper such as "提供", "支持", or "用于" when
  the remaining noun phrase appears literally in the same span.
- If Chinese and English/acronym forms both appear, output one canonical term and put
  the other forms in variants.
- If multiple spellings, transliterations, or brand variants refer to the same object,
  output one canonical term and place the rest in variants.
- If parent and subtype both appear literally, keep the more specific term.
  Keep the parent only when it has its own independent definition or relation.
- Do not output multiple wording variants as separate terms just to increase coverage.

## Output rules
- Output at most 30 high-value terms per document chunk.
- 30 is a hard maximum, not a target. Return fewer terms when fewer candidates
  meet every rule; never fill the quota with weak or borderline candidates.
- Each term needs a concise plain-language explanation in Chinese.
- category must be one of: acronym | concept | product | jargon | contact
- variants must be an array of aliases or alternative names; [] if none.
- source_span must be the exact short document text that proves the term exists.
  It must contain the canonical term or one of its explicit variants literally.
- Return ONLY valid JSON, no markdown fences, no commentary.

Output format:
{"terms": [{"term": "...", "plain": "...", "category": "...", "variants": [...], "source_span": "..."}]}

---

Document: 白山云渗透测试服务方案.pptx (part 6/7)

---BEGIN DOCUMENT CHUNK---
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
---END DOCUMENT CHUNK---

Extract only entity-pool terms that pass the system rules. Return ONLY valid JSON per the schema.
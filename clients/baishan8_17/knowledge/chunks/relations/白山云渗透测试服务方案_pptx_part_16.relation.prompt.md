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

Document: 白山云渗透测试服务方案.pptx [part 16]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - .a — [concept] iOS静态库文件格式
  - 0day漏洞 — [concept] aliases=零日漏洞 0Day漏洞，指尚未公开的软件漏洞。
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - 源IP — [concept] 源站的 IP 地址
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 盾眼 — [product] 云盾推出的安全产品
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 安全扫描 — [concept] 包括Web扫描、主机扫描、端口探测的安全检测手段
  - 测试方式 — [concept] 测试的具体方法或手段
  - 项目经理 — [concept] 负责管理渗透测试项目的人员角色
  - 渗透测试工程师 — [concept] 执行渗透测试的技术人员
  - 漏洞复核专家 — [concept] 负责评估渗透测试质量和漏洞修复情况的专业人员。
  - YUNDUN盾眼实验室 — [product] aliases=盾眼实验室 白山云的安全研究实验室，持续进行安全攻防研究。
  - 渗透测试用例 — [concept] 用于渗透测试的测试案例集合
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

---BEGIN DOCUMENT---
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
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: 白山云渗透测试服务技术白皮书.pdf [part 12]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源IP — [concept] 源站的 IP 地址
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 安全扫描 — [concept] 包括Web扫描、主机扫描、端口探测的安全检测手段
  - 测试方式 — [concept] 测试的具体方法或手段
  - 单次服务 — [concept] 一次性提供的服务
  - 年度服务 — [concept] 按年度提供的服务
  - 单次服务和年度服务 — [concept] 按服务周期划分的服务类型
  - 灰盒测试 — [concept] 介于白盒测试与黑盒测试之间的一种渗透测试方法，测试人员仅知晓部分系统信息。
  - 前期准备阶段 — [concept] 渗透测试服务流程中的准备阶段，包括沟通和授权。
  - 测试阶段实施 — [concept] 渗透测试服务流程中的实施阶段，包括工具辅助和专家渗透。
  - 复测阶段实施 — [concept] 客户整改后进行的回归测试阶段。
  - 成果汇报阶段 — [concept] 整理渗透测试服务输出成果并进行汇报的阶段。

---BEGIN DOCUMENT---
##  灰盒测试
灰盒测试也叫作隐秘测试，隐秘测试是对被测单位而言的，通常情况下，接受渗透测试的单位网络管理部门会收到通知：在某些时段进行测试。因此能够监测网络中出现的变化。但隐秘测试则被测单位也仅有极少数人知晓测试的存在，因此能够有效地检验单位中的信息安全事件监控、响应、恢复是否符合预期应急响应效果。
## 3.2.3 单次服务和年度服务
单次服务是指白山云一次性为客户的被测系统提供渗透测试服务，服务完成后提交测试报告并指导客户进行问题修复。单次服务仅能够就目前可能存在的各种安全问题展开测试，对于一些将来可能会暴露出来的安全问题无能为力。
年度服务是指白山云以一定的时长（可以是半年、年等）为单位向客户提供有限次数（每月/双月/季度/半年）的渗透测试服务，每次测试均会提供详细的渗透报告。年度服务能够持续跟进系统的安全情况，在服务期限内最大限度保证系统的安全。
## 3.3 服务流程
白山云渗透测试服务主要分为四个阶段，包括测试前期准备阶段、测试阶段实施、复测阶段实施以及成果汇报阶段：
##  前期准备阶段
在实施渗透测试工作前，技术人员会和客户对渗透测试服务相关的技术细节进行详细沟通。由此确认渗透测试的方案，方案内容主要包括确认的渗透测试范围、测试来源(IP)、最终对象、测试方式、测试要求的时间等内容。同时，客户签署渗透测试授权书。
##  测试阶段实施
在测试实施过程中，白山云测试人员首先使用自动化的安全扫描工具，完成初步的信息收集、服务判断、版本判断、补丁判断等工作。
然后由人工的方式对安全扫描的结果进行人工的确认和分析。并且根据收集的各类信息进行人工的进一步渗透测试深入。
结合自动化测试和人工测试两方的结果，并且提供双组人员进行测试，测试人员需汇总整理渗透测试服务的输出结果并编制渗透测试报告，最终提交客户和对报告内容进行沟通。
##  复测阶段实施
在经过第一次渗透测试报告提交和沟通后，等待客户针对渗透测试发现的问题整改或加固。经整改或加固后，测试人员进行回归测试，即二次复测。复测结束后提交给客户复测报告和对复测结果进行沟通。
##  成果汇报阶段
根据一次渗透测试和二次复测结果，整理渗透测试服务输出成果，最后汇报项目领导
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
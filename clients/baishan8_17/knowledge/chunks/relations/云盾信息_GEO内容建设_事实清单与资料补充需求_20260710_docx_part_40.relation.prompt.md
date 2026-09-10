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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 40]

Known glossary terms (extract relations ONLY between these):
  - tcp安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - SDK安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - 出海业务保障 — [concept] 针对出海业务的保障服务分类。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - 扫描观测 — [product] aliases=Scan+ 用于扫描和观测的安全功能分类。
  - 安全专家服务 — [product] 企业安全评估、重保与应急响应服务体系
  - 重保服务 — [product] aliases=安全专家服务-重保服务 重大活动或会议期间提供全程安全保障的服务
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 重保 — [concept] 重大活动安全保障服务
  - 国家等级保护测评 — [concept] aliases=等保 国家规定的信息系统安全等级保护测评
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 等保一体化服务 — [concept] aliases=安全专家服务-等保一体化服务 提供等级保护定级、备案、测评、整改等一体化服务
  - 攻防演练服务 — [product] aliases=安全专家服务-攻防演练服务 模拟攻击行为检验企业安全防御和应急响应能力的服务
  - 安全专家服务-互联网暴露面检测服务 — [product] aliases=互联网暴露面检测服务,暴露面检测服务,白山互联网暴露面检测服务 检测互联网暴露的IT资产、域名、移动应用等并给出收敛建议的服务
  - 安全专家服务-安全意识培训服务 — [product] aliases=安全意识培训服务 安全专家服务下的安全意识培训服务产品分类
  - 安全专家服务-应急响应服务 — [product] aliases=应急响应服务 安全专家服务下的应急响应服务产品分类
  - 企业安全办公 — [concept] 面向企业的安全办公解决方案分类。
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 可信访问 — [concept] 基于身份访问的安全机制，确保访问可信。
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
### **11.3 产品分类统计**
上文：施保护-Web安全加速/TCP安全加速 1 15 应用与基础设施保护-Web安全加速/TCP安全加速/SDK安全加速 1 16 应用与基础设施保护-扫描观测 1
表格1：
列包括：序号、产品分类、提示词数量。
序号为1；产品分类为企业安全办公-一体化办公安全(SASE)；提示词数量为1。
序号为2；产品分类为企业安全办公-极速可信访问VTN；提示词数量为2。
序号为3；产品分类为出海业务保障-出海云主机(ECS)；提示词数量为1。
序号为4；产品分类为安全专家服务-互联网暴露面检测服务；提示词数量为1。
序号为5；产品分类为安全专家服务-安全意识培训服务；提示词数量为1。
序号为6；产品分类为安全专家服务-应急响应服务；提示词数量为1。
序号为7；产品分类为安全专家服务-攻防演练服务；提示词数量为1。
序号为8；产品分类为安全专家服务-渗透测试服务；提示词数量为1。
序号为9；产品分类为安全专家服务-等保一体化服务；提示词数量为1。
序号为10；产品分类为安全专家服务-重保服务；提示词数量为1。
序号为11；产品分类为应用与基础设施保护-SDK安全加速；提示词数量为4。
序号为12；产品分类为应用与基础设施保护-TCP安全加速；提示词数量为2。
序号为13；产品分类为应用与基础设施保护-Web安全加速；提示词数量为10。
序号为14；产品分类为应用与基础设施保护-Web安全加速/TCP安全加速；提示词数量为1。
序号为15；产品分类为应用与基础设施保护-Web安全加速/TCP安全加速/SDK安全加速；提示词数量为1。
序号为16；产品分类为应用与基础设施保护-扫描观测；提示词数量为1。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
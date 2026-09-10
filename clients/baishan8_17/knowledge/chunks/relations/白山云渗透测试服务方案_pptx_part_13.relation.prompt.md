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

Document: 白山云渗透测试服务方案.pptx [part 13]

Known glossary terms (extract relations ONLY between these):
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 远程代码执行漏洞 — [concept] 允许攻击者在目标系统上执行任意代码的漏洞类型
  - Oracle — [product] 甲骨文公司开发的数据库管理系统
  - Apache — [product] 一种广泛使用的开源Web服务器软件
  - 短信轰炸 — [concept] 利用短信接口漏洞向目标手机发送大量垃圾短信的攻击方式
  - 账号可同时登陆 — [concept] 同一账号允许多个会话同时登录，可能增加安全风险
  - 未启用会话超时功能 — [concept] 系统未设置会话超时，导致会话长期有效的安全问题
  - 安全功能设计不健全 — [concept] 安全功能设计存在缺陷，不够完善
  - Struts2S2-032任意代码执行 — [concept] aliases=S2-032 Struts2框架的S2-032漏洞，可导致任意代码执行
  - Struts2S2-019远程代码执行 — [concept] aliases=S2-019 Struts2框架的S2-019漏洞，可导致远程代码执行
  - 远程代码执行 — [concept] 一种允许攻击者在目标系统上执行任意代码的攻击方式
  - cookie属性安全 — [concept] cookie的安全属性（如HttpOnly、Secure）设置不当
  - APP类-渗透测试检查项 — [concept] 针对移动应用APP的渗透测试检查项目
  - Weblogic — [contact] Oracle公司的Java应用服务器
  - OracleWebLogicServer远程代码执行漏洞 — [contact] Oracle WebLogic Server存在的远程代码执行漏洞

---BEGIN DOCUMENT---
## **APP类-渗透测试检查项**
上文：功能设计不健全为账号可同时登陆；短信轰炸为中。
安全功能设计不健全为未启用会话超时功能；短信轰炸为中。
安全功能设计不健全为cookie属性安全；短信轰炸为中。
安全功能设计不健全为其他；短信轰炸为Apache Struts 2 S2-045远程代码执行漏洞；高为高。
安全功能设计不健全为Struts2 S2-032任意代码执行；短信轰炸为高。
安全功能设计不健全为Struts2 S2-019 远程代码执行；短信轰炸为高。
安全功能设计不健全为Oracle WebLogic Server远程代码执行漏洞；短信轰炸为高。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
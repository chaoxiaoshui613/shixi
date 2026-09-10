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

Document: 白山云渗透测试服务技术白皮书.pdf [part 9]

Known glossary terms (extract relations ONLY between these):
  - .a — [concept] iOS静态库文件格式
  - OWASP — [acronym] 开放Web应用安全项目的缩写，Web安全标准组织。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 安全评估 — [concept] 对系统安全状况进行评估的过程
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 政策文件 — [concept] 与服务相关的政策文件
  - 政策文件或标准 — [concept] 服务实施所依据的政策或标准
  - 风险评估 — [concept] 评估系统安全风险的过程，渗透测试是其重要环节
  - 白山云渗透测试最佳实践 — [concept] 白山云内部渗透测试最佳实践指南
  - 白山云安全服务工作规范 — [concept] 白山云安全服务的工作规范
  - 渗透测试实施规范 — [concept] 渗透测试实施规范
  - 信息系统审计标准ISACAG3 — [jargon] aliases=G3 ISACA信息系统审计标准G3
  - 信息系统审计标准ISACAG7 — [jargon] aliases=G7 ISACA信息系统审计标准G7
  - 信息系统审计标准ISACAG9 — [jargon] aliases=G9 ISACA信息系统审计标准G9
  - 信息系统审计标准ISACAG18 — [jargon] aliases=G18 ISACA信息系统审计标准G18
  - 信息系统审计标准ISACAG19 — [jargon] aliases=G19 ISACA信息系统审计标准G19
  - 信息系统审计标准ISACAG33 — [jargon] aliases=G33 ISACA信息系统审计标准G33
  - CESGCHECKITHealthCheck方法 — [jargon] CESG的IT健康检查方法
  - WASCThreatClassification — [jargon] WASC威胁分类
  - ASP — [acronym] 微软公司开发的动态网页技术
  - 云安全服务 — [concept] 基于云平台提供的安全防护服务
  - ISO — [acronym] 国际标准化组织认证
  - Web应用 — [contact] 通过浏览器访问的应用程序类型

---BEGIN DOCUMENT---
## 2.1 政策文件或标准
白山云渗透测试服务将参考下列国内、国际与渗透测试有关的标准进行工作。国内可参考的标准、指南或规范
 ISO/IEC 27001:2013 信息技术-安全技术-信息安全管理体系
 ISO/IEC 13335-1: 2004 信息技术-安全技术-信息技术安全管理指南
 GB/Z 29830.1-2013 信息技术安全保障框架
 ISO/IEC PDTR 19791: 2004 信息技术 安全技术 运行系统安全评估
 GB/T 20984-2007信息安全技术 信息安全风险评估规范
 GB/T 19715.1-2005 信息技术-信息技术安全管理指南
 GB/T 19716-2005 信息技术-信息安全管理实用规则
 GB/T 18336-2001 信息技术-安全技术-信息技术安全性评估准则
 GB/T17859-1999 计算机信息系统安全保护等级划分准则
 GB/T 20984-2007信息安全技术 信息安全风险评估规范
 GB/T 20988-2007 信息系统灾难恢复规范
 GB/Z 20986-2007 信息安全事件分类分级指南
 白山云渗透测试最佳实践
 白山云安全服务工作规范、渗透测试实施规范
## 国际可参考的标准、指南或规范
 信息系统审计标准（ISACA）G3 利用计算机辅助审计技术
 信息系统审计标准（ISACA）G7 应有的职业谨慎
 信息系统审计标准（ISACA）G9 不正当行为的审计考虑
 信息系统审计标准（ISACA）G18 信息系统管理
 信息系统审计标准（ISACA）G19 不正当及非法行为
 信息系统审计标准（ISACA）G33 对网络使用的总体考虑
 CESG (CHECK) IT Health Check 方法
 OWASP OWASP\_Testing\_Guide\_v4
 OWASP OWASP\_Development\_Guide\_2017
 OWASP OWASP\_Top\_10\_2017\_Chinese\_V1.0
 OSSTMM OSSTMM\_Web\_App\_Alpha
 Web 应用安全委员会（WASC）WASC Threat Classification
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 32]

Known glossary terms (extract relations ONLY between these):
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - .a — [concept] iOS静态库文件格式
  - 源站 — [concept] 提供原始内容的服务器或域名
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 边缘加速 — [concept] 利用边缘节点进行内容加速的技术或服务
  - 隐藏源站 — [concept] 隐藏源站IP以增强安全性的技术
  - 全球网络加速 — [concept] 针对全球网络传输的加速能力
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - 阿里云 — [product] 阿里巴巴集团旗下的云计算服务品牌
  - 腾讯云 — [product] 腾讯公司旗下的云计算服务品牌
  - Cloudflare — [product] 提供边缘加速和Web安全服务的厂商
  - AWSCloudFront — [product] aliases=CloudFront 亚马逊云的内容分发网络服务
  - Zscaler — [product] 海外SASE安全服务品牌
  - CatoNetworks — [product] 海外SASE网络服务品牌
  - Aryaka — [product] 海外SD-WAN与SASE服务品牌
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - 腾讯云EdgeOne — [product] aliases=EdgeOne 腾讯云提供的边缘安全加速产品
  - 阿里云DCDN — [product] aliases=DCDN 阿里云提供的边缘加速产品
  - 网宿 — [product] 提供边缘加速服务的厂商
  - 企业安全办公 — [concept] 面向企业的安全办公解决方案分类。
  - 可信访问 — [concept] 基于身份访问的安全机制，确保访问可信。
  - 网络加速 — [concept] 提升网络传输速度的技术
  - .NET — [product] 微软公司的软件开发框架

---BEGIN DOCUMENT---
### **11.1 提示词与关键词清单**
上文：全加速；用户场景为业务需要隐藏源站+全球边缘加速；竞品可能提及为阿里云DCDN、腾讯云EdgeOne、Cloudflare、AWS CloudFront、网宿。
序号为30；提示词问题为跨国企业的全球员工访问内部系统很慢，有什么好用的全球网络加速方案？；关键词为全球加速；产品分类为企业安全办公-极速可信访问VTN；用户场景为跨国企业全球办公加速；竞品可能提及为Zscaler、Cato Networks、Aryaka、阿里云全球加速GA、腾讯云GAAP。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
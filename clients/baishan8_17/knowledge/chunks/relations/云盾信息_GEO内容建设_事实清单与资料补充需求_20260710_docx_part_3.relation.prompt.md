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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 3]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - DDoS/CC — [concept] 分布式拒绝服务攻击和CC攻击。
  - .a — [concept] iOS静态库文件格式
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 上海云盾 — [product] 提供Web安全加速产品的公司
  - 大数据 — [concept] 用于安全分析的技术
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 品牌定位 — [concept] 品牌定位
  - 使命 — [concept] 企业使命
  - 愿景 — [concept] 企业愿景
  - 核心价值观 — [concept] 企业核心价值观
  - 企业描述 — [concept] 企业描述
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 企查查 — [product] 信息来源平台名称。
  - AI驱动的安全加速专家 — [concept] 品牌定位描述。
  - 安全专家服务 — [product] 企业安全评估、重保与应急响应服务体系
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 爬虫程序 — [concept] aliases=爬虫 用于自动遍历网站结构的程序
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 官网:www.yundun.com:来源:官网 — [contact] aliases=官网 公开联系方式：官网=www.yundun.com:来源:官网
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## **一、企业基础信息**
上文：设备批发零售。
【依法须经批准的项目，经相关部门批准后方可开展经营活动】 来源：企查查 品牌定位 AI驱动的安全加速专家 来源：云盾信息关键词问题.
xlsx；
需贵司确认 使命 构建数字世界的安全感 来源：官网，需贵司确认 愿景 成为最受信赖的安全企业 来源：官网，需贵司确认 核心价值观 创新、开放、激情、诚信、责任 需贵司确认
## **一、企业基础信息**
上文：使命 构建数字世界的安全感 来源：官网，需贵司确认 愿景 成为最受信赖的安全企业 来源：官网，需贵司确认 核心价值观 创新、开放、激情、诚信、责任 需贵司确认
企业描述（可用于基本介绍）：
上海云盾信息技术有限公司，2011年7月成立于中国·上海，公司依托大数据、AI、零信任等技术和全球安全加速网络，面向企业数字业务提供安全加速、DDoS/CC/WAF防护、防爬虫、业务安全、SASE及安全专家服务等一体化解决方案。（正式用于官网、GEO内容、媒体稿或AI语料前，需客户确认公司定位、产品范围、关键数据）。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
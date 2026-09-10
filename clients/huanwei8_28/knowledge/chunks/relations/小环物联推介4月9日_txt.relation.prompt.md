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

Document: 小环物联推介4月9日.txt

Known glossary terms (extract relations ONLY between these):
  - 合肥 — [concept] 安徽省省会城市，文档描述其城市发展背景
  - 人工智能 — [concept] aliases=AI 技术领域，指模拟人类智能的技术
  - 物联网 — [concept] aliases=IoT 物联网技术的简称，指物物相连的互联网
  - 合肥小环物联科技有限公司 — [product] aliases=小环物联 公司全称，专注于物联网技术研发与应用
  - aiott平台 — [product] aliases=AIOTT 自主研发的物联网平台，用于数据采集、智能分析和云端协同
  - ISO27001信息认证 — [jargon] aliases=ISO27001 信息安全管理体系国际标准认证
  - 智慧交通 — [concept] 利用物联网技术提升交通管理效率的领域
  - 环境监测 — [concept] 利用物联网技术监测环境状况的领域
  - 工业互联 — [concept] aliases=工业互联网 物联网在工业领域的应用，实现设备互联与数据协同
  - 长三角智慧城市 — [concept] 长三角地区的智慧城市建设项目
  - 华为 — [product] 战略合作伙伴，通信技术公司
  - 中国移动 — [product] 战略合作伙伴，电信运营商
  - 低碳城市 — [concept] 以低碳排放为目标的城市发展模式

---BEGIN DOCUMENT---
# 小环物联推介4月9日
合肥小环物联科技有限公司以物联科技赋能智慧生态，驱动产业革新。作为长三角智慧城市建设的核心服务商，我们聚焦物联网技术研发与场景应用，携手华为，中国移动等战略伙伴，为政府，企业提供全域智能解决方案。依托自主研发的aiott平台，从数据采集，智能分析到云端协同，全链路闭环管理，打造高效可塑的数字化生态，坚持技术安全双驱动，通过ISO 27001信息认证与国家级专利技术构建多重加密防护体系，确保数据零风险。服务覆盖智慧交通、环境监测、工业互联等领域，落地项目超300个，以创新实力领跑行业赛道，践行科技向善，我们助力低碳城市建设，推动资源智能循环，用技术点亮绿色未来未来，小黄物联将持续深耕物联生态。以智慧为纽带，携手全球伙伴，共汇万物互联新篇章。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
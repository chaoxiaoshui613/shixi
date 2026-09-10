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

Document: Web安全加速解决方案.pdf [part 2]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 三级 — [concept] 该资质认证的等级，表示三级
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 大数据 — [concept] 用于安全分析的技术
  - 一体化智能云安全平台 — [product] 白山云发布的智能云安全平台名称。
  - 边缘云Serverless容器平台技术能力要求 — [concept] 信通院制定的边缘云Serverless容器平台技术标准名称。
  - 可信开源合规能力要求 — [concept] 信通院制定的可信开源合规能力要求标准名称。
  - 专有云综合能力技术要求 — [concept] 信通院制定的专有云综合能力技术要求标准名称。
  - SD-WAN2.0技术与产业发展 — [concept] 中国通信标准化协会制定的SD-WAN 2.0技术与产业发展报告名称。
  - 零信任系统技术规范 — [concept] 中国产业互联网发展联盟制定的零信任系统技术规范名称。
  - 零信任系统接口技术要求 — [concept] 中国产业互联网发展联盟制定的零信任系统接口技术要求名称。
  - 零信任系统服务接口规范用户认证接口 — [concept] 中国产业互联网发展联盟制定的零信任系统服务接口规范用户认证接口名称。
  - 国家信息安全等级保护三级认证 — [concept] 中国国家信息安全等级保护的三级认证。
  - CS2信息系统建设和服务能力评估体系 — [concept] 信息系统建设和服务能力评估体系中的CS2等级。
  - ISO27001 — [acronym] aliases=信息安全管理体系认证 信息安全管理体系国际标准。
  - ISO27017 — [acronym] aliases=云服务信息安全控制实施指引 云服务信息安全控制实施指引国际标准。
  - ISO27701 — [acronym] aliases=隐私信息管理体系认证 隐私信息管理体系国际标准。
  - ISO20000 — [acronym] aliases=IT服务管理体系认证 信息技术服务管理体系国际标准
  - ISO22301 — [acronym] aliases=业务连续性管理体系认证 业务连续性管理体系国际标准。
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - ISO9001 — [concept] 质量管理体系国际标准
  - 高新技术企业 — [concept] 国家认定的高新技术企业资质
  - ISO27018 — [concept] 个人可识别信息安全管理体系认证标准
  - ISO37301 — [concept] 合规管理体系认证标准
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - SD-WAN — [concept] 软件定义广域网，用于优化分支网络连接
  - Serverless — [concept] 一种云计算执行模型，无需管理服务器。
  - ISO — [acronym] 国际标准化组织认证
  - 信通院 — [acronym] aliases=中国信息通信研究院 中国信息通信研究院的简称
  - 国家高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 互联网 — [concept] 全球性的计算机网络系统

---BEGIN DOCUMENT---
## 2023-2026
边缘云安全战略全面升级
• 一体化智能云安全平台正式发布
云资源全球化布局，拓展南美、中东、非洲、俄罗斯形成完整的全球化覆盖
• 大型政企行业及战略行业客户销售规模化增长
• 深入行业，工业互联网等领域形成突破
• 年目标收入突破 40亿元
• 安全+算力 9亿元
800
450
800+
87
已提交专利申请
450+
已获得专利
计算机软件
著作权
• 2017年，被认定为国家高新技术企业
• 2023年，入选国家知识产权优势企业
• 2024年，入选“民营企业发明专利500家”名单
## 参与行业机构、协会工作
亚洲视频行业协会
公共大数据国家重点实验室
## 推动行业标准制定
• 信通院-《边缘云Serverless容器平台技术能力要求》 | 《边缘函数应用场景与业务需求》 |《可信开源合规能力要求》 | 《专有云综合能力技术要求 》
• 中国通信标准化协会 -《算网融合产业运营管理体系研究报告》｜《SD-WAN 2.0技术与产业发展》
信通院、中国通信标准化协会-《SASE技术与应用场景白皮书》
• 中国产业互联网发展联盟-《零信任实战白皮书》 | 《零信任系统接口应用白皮书》 | 《零信任系统技术规范》 | 《零信任系统接口技术要求》
《零信任系统服务接口规范用户认证接口》
## 合规资质
• 国家信息安全等级保护三级认证
• CS2 信息系统建设和服务能力评估体系
• ISO 27001 信息安全管理体系认证
• ISO 27017云服务信息安全控制实施指引
• ISO 27701 隐私信息管理体系认证
• ISO 20000 IT服务管理体系认证
• ISO 22301 业务连续性管理体系认证
• ISO 9001 质量管理体系认证
• ISO 27018个人可识别(PII)信息安全管理体系认证
• ISO 37301 合规管理体系认证
• ISO 14001 环境管理体系认证
• 华为、麒麟软件、南大通用数据库、人大金仓、达梦数据、openEuler等兼容性认证
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
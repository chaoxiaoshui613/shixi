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

Document: 白山云零信任Access2.0.pdf [part 19]

Known glossary terms (extract relations ONLY between these):
  - 零信任安全 — [concept] aliases=零信任 一种安全模型，默认不信任任何用户或设备，需持续验证
  - 区域 — [concept] 地理区域，用于访问控制中的地域限制
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - SaaS — [acronym] aliases=软件即服务 软件即服务模式
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - VPN — [acronym] aliases=虚拟专用网络 虚拟专用网络，用于远程访问企业资源
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 安全专家团队 — [concept] 由安全专家组成的团队
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 多云 — [concept] 使用多个云服务提供商的环境
  - 访问加速 — [concept] 加速访问速度的功能
  - SD-WAN — [concept] 软件定义广域网，用于优化分支网络连接
  - 轻量级客户端 — [product] 轻量级的客户端软件，用于接入网络。
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统

---BEGIN DOCUMENT---
## 某集团公司无缝高效跨区域协作
由传统的自主维护模式，转换成由管理员在云端统一管控，高效便捷，提升员工远程办公体验。
## 背景与挑战：
• 全球十余个区域办公，部分员工经常在外业务，使用传统VPN方式远程办公，安全漏洞多，性能低，频繁升级、兼容性差，体验糟糕
几十个部门，建设应用及服务50+，且云上云下，各数据中心比较分散，业务使用由个人自行维护，标准不一
## 实现价值：
• 企业逐步摒弃传统VPN方式远程办公，使用Access进行无感远程办公，员工免升级、维护、零安全风险，效率提升3\~5倍
将企业内部资源由云端统一管控，即可实现云上云下等多数据中心协同，员工无需关注复杂的技术，无需手工
## 某集团公司无缝高效跨区域协作
由传统的自主维护模式，转换成由管理员在云端统一管控，高效便捷，提升员工远程办公体验。
## 某跨国企业无缝高效跨区域协作
办公无边界，安全零信任
## 某跨国企业无缝高效跨区域协作
轻量级客户端将流量牵引至全球边缘云网络，实现企业海内外应用的高效安全访问
覆盖六大洲、海内外 250+ 城市、1000+节点
## 某农业上市公司零信任整体方案
将企业各类边缘敏捷安全地连接到白山云SASE网络，统一进行智能连接、智能优化、网络控制管理
## 中立云安全
多网：支持与多厂家SD-WAN集成；
• 多云：支持对接多家公有云；
一体化安全：开放生态合作，多个领域合作联动，打造全链路一体化零信任安全体系；
## “管家式”安全服务
7\*24安全专家团队全方位立体护航，提供配置代维服务；
一线安服实战经验积累，服务千家政企客户，获高度认可；
## 定制化业务适配
• 敏捷定制：敏捷开发适配客户业务，保障各类业务接入零信任后的业务办公体验；
品牌呈现：支持定制化门户域名、客户端样式等，提供深度品牌化支持；
## 应用访问加速
总部/分支应用定向访问加速，效果提升50%以上；
全球互联网应用及SaaS服务访问加速，效果提升50%以上；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
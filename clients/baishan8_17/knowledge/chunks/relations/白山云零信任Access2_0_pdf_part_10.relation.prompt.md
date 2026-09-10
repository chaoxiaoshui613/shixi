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

Document: 白山云零信任Access2.0.pdf [part 10]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - .a — [concept] iOS静态库文件格式
  - CC攻击 — [concept] 针对APP的大流量CC攻击，一种应用层DDoS攻击。
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - SaaS — [acronym] aliases=软件即服务 软件即服务模式
  - SASE — [concept] aliases=一体化办公安全SASE,企业安全办公-一体化办公安全SASE,安全访问服务边缘 企业安全办公下的一体化办公安全(SASE)产品分类
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - SSH — [acronym] 安全外壳协议，用于远程登录服务器
  - NC — [product] 一个网络连接工具，用于渗透测试中的网络调试与连接操作
  - 白山云Access — [product] aliases=Access,白山Access 白山云提供的零信任安全访问产品
  - 数据可视化 — [concept] 提供以用户和应用为中心的可视化报表和日志记录的功能
  - 活跃数据分布总览 — [concept] 展示登录次数、活跃用户和活跃应用等数据分布的总览视图
  - 登录日志 — [concept] 记录用户登录时间、用户名、IP等信息的日志
  - 云AD — [concept] 云上的活动目录服务，用于身份认证和权限管理
  - 撤销令牌 — [concept] 安全机制中用于撤销访问令牌的操作
  - Access — [product] 白山云零信任产品名称，用于统一门户访问和混合办公场景
  - 边缘云 — [concept] 覆盖全球节点的云基础设施，用于解决全球访问最后一公里问题
  - 统一门户 — [concept] 作为访问入口的统一界面，集成身份认证
  - 城域网 — [concept] 覆盖城市范围的网络，边缘节点下沉于此
  - 混合办公 — [concept] 结合远程和现场办公的工作模式
  - VNC — [acronym] 虚拟网络计算协议，用于远程桌面控制
  - RDP — [acronym] 远程桌面协议，用于远程桌面连接
  - Web应用 — [contact] 通过浏览器访问的应用程序类型

---BEGIN DOCUMENT---
## 数据可视化
上文：列为非客户端 zhaoyajing@yundun.com；第7列为36.112.105.152 应用门户；第10列为云AD；第11列为允许；第12列为撤销令牌。
第3列为2022-09-08 19:51:58；第4列为gfds；第5列为zhaoyajing@yundun.com；第6列为非客户端；第7列为36.112.105.152；第8列为dummy_application；第9列为0426test.Ivluoyun.com/dummy_application_test；第10列为云AD；第11列为允许；第12列为撤销令牌。
活跃数据分布总览为0；第3列为2022-09-08 19:51:25 gfds；第5列为zhaoyajing@yundun.com 非客户端；第7列为36.112.105.152；第8列为dummy_application；第9列为0426test.Ivluoyun.com/dummy_application_test；第10列为云AD；第11列为允许；第12列为撤销令牌。
活跃数据分布总览为10月25日0:00 10月25日 4:15 10月25日 8:30；登录日志为10月25日12；第3列为2022-09-08 19:51:25；第4列为gfds；第5列为非客户端 zhaoyajing@yundun.com；第7列为36.112.105.152 应用门户；第10列为云AD；第11列为允许；第12列为撤销令牌。
## Access助力便捷混合办公随时随地开展混合办公
以浏览器模式访问服务。Web应用、SaaS应用、RDP、SSH、VNC等
按照原来的服务访问模式。只需提前连接客户端，形成私有通道链路。
## SASE的基石，统一管控：安全+加速
覆盖全球的节点是边缘云的基石，已下沉到城域网，解决全球访问“最后一公里”的问题
1000+全球边缘节点
## 50+Tbps
网络容量
250+
城市
100+
海外运营商
5000亿+ 次 每日处理全球请求数
5000万+ 次 每日阻断CC攻击
## 统一门户精细化集中管控
千人千面：从混乱的个人管理应用，升级为在云端统一门户授权管理。管理方式的升级，从个人管理，转换成由企业统一集中管控。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
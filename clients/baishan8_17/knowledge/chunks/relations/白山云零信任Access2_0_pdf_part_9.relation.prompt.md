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

Document: 白山云零信任Access2.0.pdf [part 9]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 数据可视化 — [concept] 提供以用户和应用为中心的可视化报表和日志记录的功能
  - 活跃数据分布总览 — [concept] 展示登录次数、活跃用户和活跃应用等数据分布的总览视图
  - 登录日志 — [concept] 记录用户登录时间、用户名、IP等信息的日志
  - 操作日志 — [concept] 记录用户操作行为的日志
  - 访问日志 — [concept] 记录用户访问应用和资源情况的日志
  - 云AD — [concept] 云上的活动目录服务，用于身份认证和权限管理
  - 撤销令牌 — [concept] 安全机制中用于撤销访问令牌的操作
  - 身份认证方式 — [concept] 用于验证用户身份的方法

---BEGIN DOCUMENT---
## 数据可视化
上文：-08 19:51:25 gfds 非客户端 zhaoyajing@yundun.
com 36.
112.
105.
152 应用门户 云AD 允许 撤销令牌
表格1：
列包括：活跃数据分布总览、登录日志。
活跃数据分布总览为-○- 登录次数 -○- 活跃用户 -- 活跃应用；登录日志为操作日志 访问日志 登录日志。
活跃数据分布总览为2；登录日志为日 开始日期 结束日期 非客户端 V 应用名称 日志关键词。
登录日志为登录时间 用户名；第4列为用户信息；第5列为访问来源；第6列为登录IP；第7列为应用名称 应用资源；第9列为身份认证方式；第10列为结果；第11列为操作。
活跃数据分布总览为1.5；第3列为2022-09-0819:52:59 gfds；第5列为zhaoyajing@yundun.com 非客户端；第6列为36.112.105.152；第7列为应用门户；第10列为云AD；第11列为允许；第12列为撤销令牌。
第3列为2022-09-0819:52:59 gfds；第5列为zhaoyajing@yundun.com 非客户端；第6列为36.112.105.152；第7列为dummy_application；第9列为0426test.Ivluoyun.com/dummy_application_test；第10列为云AD；第11列为允许；第12列为撤销令牌。
活跃数据分布总览为1；第3列为2022-09-08 19:52:48；第4列为gfds；第5列为zhaoyajing@yundun.com 非客户端；第6列为36.112.105.152；第7列为dummy_application；第9列为0426test.Ivluoyun.com/dummy_application_test；第10列为云AD；第11列为允许；第12列为撤销令牌。
活跃数据分布总览为0.5；第3列为2022-09-08 19:52:06 gfds；第5列为zhaoyajing@yundun.com 非客户端；第6列为36.112.105.152；第7列为dummy_application；第10列为云AD；第11列为允许；第12列为撤销令牌。
第3列为2022-09-08 19:52:06；第4列为gfds；第5列为非客户端 zhaoyajing@yundun.com；第7列为36.112.105.152 应用门户；第10列为云AD；第11列为允许；第12列为撤销令牌。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: Web安全加速操作手册.pdf [part 2]

Known glossary terms (extract relations ONLY between these):
  - 精细化访问控制 — [concept] aliases=精准访问控制 一种访问控制能力，基于多种条件进行精确的访问控制。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 源配置 — [concept] 配置回源IP及对应回源端口
  - 证书管理 — [concept] 管理SSL/TLS证书的功能
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 回源配置 — [concept] 配置回源地址、端口等参数的设置项
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 性能优化 — [concept] 产品功能模块，包括前端优化和链路优化
  - 添加网站 — [concept] 将网站接入Web安全加速的操作
  - 加速域名 — [concept] 用于加速的域名，支持泛域名
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - 源站配置 — [concept] 配置源站信息的页面
  - 域名审核 — [concept] 对添加的域名进行人工审核的过程
  - 接入方式 — [concept] 网站接入Web安全加速的方式
  - 显隐性转发 — [concept] 一种将请求自动重定向到指定 URL 的功能
  - 高级缓存 — [concept] 针对不同资源进行服务器缓存设置的配置项
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 内容安全 — [concept] Web安全加速中的一个功能模块，用于内容层面的安全防护。
  - 业务安全 — [concept] 保护业务免受欺诈、外挂等威胁的安全能力
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 分组 — [concept] 网站分组
  - 批量配置 — [concept] 对多个网站进行批量配置的功能
  - 缓存 — [concept] 缓存数据
  - 源站信息 — [concept] 源站的相关信息
  - 分组管理 — [concept] 对域名分组进行管理的功能
  - 分组批量配置 — [concept] 按分组进行批量配置的功能
  - 分组清理缓存 — [concept] 按分组清理缓存的功能
  - 清理缓存 — [concept] 清除缓存的操作
  - 删除分组 — [concept] 删除分组的功能
  - 预热刷新 — [concept] 预热和刷新缓存的功能
  - 缓存预热 — [concept] 一种预先将内容缓存到节点以提升访问速度的功能
  - 统计报表 — [concept] 用于查看各项监控指标和数据的报表功能
  - 操作记录 — [concept] 查看和查询Web安全加速操作日志的功能

---BEGIN DOCUMENT---
## 目录
产品说明.. . 5
二、 产品定位 .. . 5
三、 产品特色 . 5
四、 快速接入 . 6
4.1. 添加网站 . . 6
4.1.1. 添加网站 . . 6
4.1.2. 加速域名说明
4.2. 设置源站配置.
4.2.1. 配置源站信息
4.2.2. 源站配置说明 . 8
4.3. 开启加速开关 .. 9
4.3.1. 域名审核 . .. 9
4.3.2. 接入方式 . .. 9
4.4. 开启加速开关. .. 11
五、 功能详解 .. 11
5.1. 业务列表 .. 11
5.1.1. 显隐性转发. ... 11
5.1.2. 回源配置 ... 12
5.1.3. 性能优化 . ... 14
5.1.4. 高级缓存 . ... 17
5.1.5. 应用安全 . ... 20
5.1.6. 内容安全 .22
5.1.7. 业务安全 . ... 25
5.1.8. 精准访问控制 .. 27
5.1.9. 网络安全 . ... 32
5.1.10. 批量操作 . .. 33
5.2. 分组管理 . .. 48
5.2.1. 分组管理 . ... 48
5.2.2. 分组批量配置 . ... 48
5.2.3. 分组清理缓存 . ... 49
5.2.4. 分组管理 . ... 49
5.2.5. 删除分组 . ... 50
5.3. 预热刷新 .. ... 50
5.3.1. 清理缓存 . ... 51
5.3.2. 缓存预热 . ... 52
5.4. 配置模板 .. ...... 52
5.4.1. 新增/修改配置模板. ... 52
5.4.2. 绑定至业务. ... 53
5.5. 证书管理 . ... 54
5.5.1. 申购证书 . ... 54
5.5.2. 上传证书 . .. 54
5.5.3. 下载证书 . ... 55
5.5.4. 证书关联 .. .. 55
5.5.5. 编辑证书 ... 56
5.5.6. 删除证书 . ... 56
5.6. 任务列表 . ... 57
5.6.1. 批量任务 . ... 57
5.6.2. 清理缓存 . ... 58
5.6.3. 缓存预热 ... 58
5.7. 统计报表 . ... 58
5.8. 操作记录 . ... 60
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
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

Document: Web安全加速操作手册.pdf [part 24]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - 控制台 — [concept] 管理SDK配置的Web界面
  - .a — [concept] iOS静态库文件格式
  - CNAME — [concept] 域名解析中的一种记录类型，用于将域名指向另一个域名。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - CNAME记录 — [concept] 域名解析中的 CNAME 记录类型
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 主域名 — [concept] 域名体系中的顶级域名
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - 云安全加速 — [product] 上海云盾控制台中的产品分类
  - 协议类型 — [concept] 网站加速所使用的协议类型
  - 监听端口 — [concept] Web安全加速节点上开启的端口
  - 取源协议 — [concept] 从源站获取内容时使用的协议
  - 负载均衡方式 — [concept] 多源站取源时的负载均衡策略
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - 缓存命中率 — [concept] 缓存命中的比例
  - 分组 — [concept] 网站分组
  - 批量配置 — [concept] 对多个网站进行批量配置的功能
  - 缓存 — [concept] 缓存数据
  - 批量导出域名 — [concept] 批量导出域名列表的功能
  - 导出字段 — [concept] 导出操作中包含的数据字段
  - 所属主域名 — [concept] 域名所属的主域名
  - 接入模式 — [concept] 域名接入的方式
  - CNAME记录值 — [concept] CNAME记录的值
  - 回源类型 — [concept] 回源的类型
  - 源站信息 — [concept] 源站的相关信息
  - 分组管理 — [concept] 对域名分组进行管理的功能
  - 云盾控制台 — [product] 云盾产品的管理控制台
  - 域名分组 — [concept] 将域名进行分组管理
  - 分组批量配置 — [concept] 按分组进行批量配置的功能
  - 分组清理缓存 — [concept] 按分组清理缓存的功能
  - 清理缓存 — [concept] 清除缓存的操作
  - 整站刷新 — [concept] 刷新整个网站缓存的操作
  - 删除分组 — [concept] 删除分组的功能
  - 预热刷新 — [concept] 预热和刷新缓存的功能
  - 缓存预热 — [concept] 一种预先将内容缓存到节点以提升访问速度的功能
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 5.1.10.4. 批量导出域名
导出字段包括：域名、所属主域名、接入模式、CNAME记录值、协议类型、监听端口、协议类型、监听端口、取源协议、负载均衡方式、回源类型、源站信息；
批量导出域名默认导出全部域名，并支持选中勾选、证书绑定、分组、域名节点状态、输入域名模糊查询的筛选导出；
## 5.2. 分组管理
登录云盾控制台，选择【云安全加速—Web 安全加速—业务列表】，点击进入【分组管理】
## 5.2.1. 分组管理
用户根据自己业务需要，新增域名分组；
## 5.2.2. 分组批量配置
用户可以按照分组对组内域名进行批量配置，点击【批量配置】后会跳转到
批量配置按分组配置的页面。
## 5.2.3. 分组清理缓存
用户可以按照分组对组内域名进行缓存清理，点击【清理缓存】后针对分组中域名提交清理缓存认证。（因分组只能添加域名，所提交的清理缓存任务均为整站刷新。）
## 5.2.4. 分组管理
用户可对已有分组进行编辑，可以修改组名、备注及增删组内域名；组外域名可通过【手动输入】或【选择框】来进行选中，选中的域名可以通过穿梭按钮添加进组；组内域名选中后可以通过穿梭按钮移出分组。
## 5.2.5. 删除分组
删除分组时，会进行二次确认，且分组中已有域名时，不允许用户删除；
## 5.3. 预热刷新
登录云盾控制台，选择【云安全加速—Web 安全加速—预热刷新】
## 5.3.1. 清理缓存
强制取源拉取更新的文件，并更新 Web 安全加速节点上的指定文件。支持对指定域名整站、指定 URL 及指定目录刷新。
## 5.3.1.1.整站刷新
单账号每分钟仅支持添加 2 次整站刷新任务，单次最多支持提交 200 条，每天最多支持2000 条整站刷新任务。
## 5.3.1.2.指定 URL 刷新
单账号每分钟仅支持添加 2 次指定 URL 刷新任务，单次最多支持提交 200条，每天最多支持 2000 条指定 URL 刷新任务。
## 5.3.1.3.指定目录刷新
单账号每分钟仅支持添加2次指定目录刷新任务，单次最多支持提交200条，每天最多支持2000 条指定目录刷新任务。
## 5.3.2. 缓存预热
提前将需要缓存的资源预热到节点上，提升缓存命中率和请求速度；
## 5.4. 配置模板
登录云盾控制台，选择【云安全加速—Web 安全加速—配置模板】
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
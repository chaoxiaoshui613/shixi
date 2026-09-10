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

Document: Web安全加速操作手册.pdf [part 9]

Known glossary terms (extract relations ONLY between these):
  - CDN — [acronym] aliases=内容分发网络 内容分发网络，白山云早期业务切入的技术。
  - 网站快照 — [concept] 分区域、分时间对外提供快照访问控制的功能。
  - URL — [concept] aliases=统一资源定位符 访问请求的URL地址，作为匹配字段用于设置访问控制策略
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 请求头 — [concept] HTTP请求的头部信息，用于访问控制
  - 阻断 — [concept] 阻止请求通过的处置动作
  - 重定向 — [concept] 将请求转发至其他地址的处置动作
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 控制台 — [concept] 管理SDK配置的Web界面
  - TCP — [acronym] 传输控制协议，一种网络传输协议。
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - 大数据 — [concept] 用于安全分析的技术
  - 业务列表 — [concept] 管理已添加网站业务的界面
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - 高级缓存 — [concept] 针对不同资源进行服务器缓存设置的配置项
  - 页面压缩 — [concept] 对静态文件进行压缩的功能
  - Gzip — [concept] 一种网页资源压缩格式
  - 异步加载 — [concept] 使页面渲染不被长时间运行的脚本阻断的功能
  - 全链路优化 — [concept] 优化网站访问链路，提升访问性能的功能
  - 移动端跳转 — [concept] 将来自移动端的请求自动重定向到指定URL的功能
  - 永远在线 — [concept] 源站宕机时提供网站快照内容的功能
  - 浏览器缓存优化 — [concept] 通过移除请求头中Entity Tags优化前端性能的功能
  - EntityTags — [concept] HTTP实体标签，用于缓存验证
  - 快照使用 — [concept] 使用网站快照的相关功能或流程。
  - 缓存 — [concept] 缓存数据
  - Gzip压缩 — [concept] Gzip压缩，一种文件压缩技术，用于减少传输数据量。
  - CDN加速 — [product] aliases=CDN 通过CDN技术提升内容分发速度的服务
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 智能调度模块 — [concept] aliases=智能调度 融合边缘平台中用于为终端分配服务节点的模块
  - SSH — [acronym] 安全外壳协议，用于远程登录服务器
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - WebP自适应 — [contact] WebP自适应，指根据客户端支持情况自动提供WebP格式图片。
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 5.1.3.2.页面压缩
支持对静态文件进行压缩，有效减小用户传输内容大小，优化内容分发效率，目前支持缓存JS、CSS、HTML文件类型。
页面压缩 Gzip压缩网页资源，节约传输内容，提高访问速度，有效改善动态页面的加速支持
à JS css HTML
## 5.1.3.3.WebP 自适应
默认关闭，Web 安全加速节点智能判断浏览器是否支持 WebP，来决定返回
WebP 格式图片还是原图，从而减少网络传输消耗，加速图片渲染速度。
WebP自适应 CDN节点智能判断浏览器是否支持 WebP，来决定返回 WebP格式图片还是原图，从而减少网络传输消耗，加速图片渲染速度，此功能需要相应的资源启用了缓存
## 5.1.3.4.异步加载
默认开启并锁定异步加载功能，该功能使得页面渲染不再因为加载长时间而被阻断。
异步加载使页面的渲染不再因为加载长时间运行的脚本而被阻断
## 5.1.3.5.全链路优化
默认开启并锁定全链路优化功能，该功能优化网站访问链路，提升网站访问 性能。
全链路优化通过大数据网络感知智能调度、TCP优化、路由优化、保障访客--CDN网络--源站最佳链路
## 5.1.3.6.移动端跳转
将来自移动端的请求自动重新定向到指定的 URL，输入带协议头的 URL并开启开关，则可实现移动端跳转功能。
移动端跳转 
将来自移动终端的请求自动重定向到指定的URL 
输入跳转后的URL，以http(https)开头
## 5.1.3.7.永远在线
该功能需配合网站快照使用，该功能开启后，当检测到源站宕机，则立即将网站快照里爬取的网站静态内容对外提供展示，保证网站永远在线。
永远在线 当源站出现宕机，将已存在的网站快照内容提供访客访问。 
请联系商务创建相应快照后，开启本功能
创建网站快照后开启永远在线功能；
## 5.1.3.8.浏览器缓存优化
当网站部署在多台服务器上，建议开启该功能，提升前端性能。
浏览器缓存优化 通过移除请求头中 Entity Tags优化前端性能
## 5.1.4. 高级缓存
【Web安全加速-业务列表】点击【控制台】按钮，进入【高级配置】；
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
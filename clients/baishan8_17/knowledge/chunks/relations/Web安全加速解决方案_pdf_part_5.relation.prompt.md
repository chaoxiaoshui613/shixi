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

Document: Web安全加速解决方案.pdf [part 5]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - .a — [concept] iOS静态库文件格式
  - 内容替换 — [concept] 一种安全功能，通过抓取源站内容进行敏感内容分析并修复，保证源站内容一致性。
  - ADS — [acronym] 抗DDoS攻击系统，提供全链路流量防御
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - BGP — [acronym] 边界网关协议，用于路由通告
  - 边缘节点 — [concept] 边缘计算网络中的节点，用于提供全球访问一致性体验。
  - 缓存策略 — [concept] 配置缓存行为的策略，包括缓存类型和缓存时间等
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - SSL&TLS — [concept] aliases=SSL,TLS 用于加密HTTPS通信的协议
  - IPv4 — [acronym] 互联网协议第四版
  - IPv6 — [acronym] 互联网协议第六版
  - HTTP — [acronym] 超文本传输协议，一种网络应用协议。
  - HTTPS — [acronym] HTTPS，超文本传输安全协议，用于安全通信。
  - COOKIE粘住 — [concept] COOKIE粘住，一种会话保持策略，基于Cookie将请求定向到同一服务器。
  - 回源健康检查 — [concept] 对多个源 IP 进行健康检查，失败次数超限时禁用该源 IP
  - 高级缓存 — [concept] 针对不同资源进行服务器缓存设置的配置项
  - 回源 — [concept] 安全节点向源站请求数据的过程
  - Gzip — [concept] 一种网页资源压缩格式
  - SNI — [acronym] SNI，服务器名称指示，用于在TLS握手时指定主机名。
  - OCSP — [acronym] OCSP，在线证书状态协议，用于检查证书状态。
  - 混合模式 — [concept] aliases=温合模式 敏感词取YUNDUN默认词库与用户自定义敏感词并集的模式
  - 缓存 — [concept] 缓存数据
  - TLS — [acronym] aliases=TransportLayerSecurity 一种加密协议，用于在网络通信中提供安全性。
  - 内容缓存加速 — [concept] 通过边缘节点缓存静态文件以提高访问速度的功能。
  - IPv6授权体系 — [concept] IPv6授权体系，指支持IPv6地址授权管理的体系。
  - 多协议支持 — [concept] 多协议支持，指支持多种网络协议的能力。
  - HTSP — [acronym] HTSP，可能为HTTPS的某种扩展或变体，具体含义需上下文。
  - 非标端口 — [concept] 非标端口，指非默认的端口号。
  - 回源策略 — [concept] 回源策略，指决定如何从源站获取内容的策略。
  - 轮询 — [concept] 轮询，一种负载均衡策略，依次分配请求。
  - IP哈希 — [concept] IP哈希，一种负载均衡策略，根据IP地址哈希分配请求。
  - 回源长连接 — [concept] 回源长连接，指与源站保持长连接以减少连接开销。
  - Gzip压缩 — [concept] Gzip压缩，一种文件压缩技术，用于减少传输数据量。
  - 页面智能优化 — [concept] 页面智能优化，指对网页进行自动优化以提升性能。
  - 错误状态码优化 — [concept] 错误状态码优化，指对HTTP错误状态码进行优化处理。
  - 售后服务 — [concept] 售后服务，指产品售后的支持服务。
  - 产品托管 — [concept] 产品托管，指将产品托管给服务商管理。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 重保护航 — [concept] 重保护航，指重要活动期间的安全保障服务。
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 重保 — [concept] 重大活动安全保障服务
  - 防护策略 — [concept] 用于配置防护行为的策略
  - 高防 — [jargon] 高防IP或高防服务
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 抗DDoS — [concept] 分布式拒绝服务攻击防护能力
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - websocket — [contact] WebSocket，一种全双工通信协议。
  - WebP自适应 — [contact] WebP自适应，指根据客户端支持情况自动提供WebP格式图片。
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类

---BEGIN DOCUMENT---
## 内容替换
• 检测和替换敏感信息、反动言论和淫秽内容
• 支持定期专人维护更新的默认词库
• 支持定制专属词库及混合模式检测
01
防护能力
02
防护资源
03
防护类型
04
防护承诺
自研ADS清洗技术，联动运营商级防护策略，实现单节点抗DDoS能力不低于800G
高防清洗节点包含电信、联通、移动三大运营商以及BGP资源和海外资源，覆盖全球
支持四层、七层DDoS防护，可防护类型包括各类洪水攻击、反射类攻击、连接耗尽等
承诺提供全力不计量防护，不按攻击量级额外收费，客户不会产生额外升级成本
## 内容缓存加速
• 通过静态文件在边缘节点缓存以提高网站访问速度
• 支持文件预取、推送刷新等缓存管理功能
• 支持按文件类型缓存、共用缓存、去参数缓存等多种高级缓存策略配置
## IPv6升级
• 支持IPv4/IPv6双栈接入流量加速和防护，同时支持双栈回源
• 支持IPv6授权体系和IPv6天窗改造，实现全面IPv6升级
## 多协议支持
支持HTTP、HTTPS、WebSocket等多种协议，其中HTTPS支持HTSP、OCSP机制，支持TLS多版本兼容和SNI回源能力
## 非标端口支持
除了默认的80、443、8080、8443以及平台预留端口外，可以根据客户业务需求支持其它非标端口
## 回源优化
• 支持轮询、IP哈希、COOKIE粘住等多种回源策略
• 支持回源长连接，减轻高并发请求回源压力
• 支持回源健康检查，根据监控策略自动屏蔽异常源站
## 页面智能优化
• 支持Gzip压缩和页面智能优化，减少传输内容，提高网页访问速度
• 支持WebP自适应，缩小图片大小，提高图片渲染速度
• 支持错误状态码优化，响应定制友好页面，提升用户体验
汇聚白山顶尖安全专家，作为值守团队上升响应通道。为客户提供7\*24小时的售后服务、产品托管、渗透测试、应急响应、重保护航等专家级安全服务。拥有10年一线安服实战经验积累，服务千家政企客户，获得高度认可，包括：两会、国庆、HW、重大活动、安全运营等。
售后服务
产品托管
渗透测试
X重保护航
应急响应
责任共担、联合运营
Web安全加速实践篇
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
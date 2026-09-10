You route parsed business documents before knowledge extraction.

Make one decision for the whole document. Do not select individual paragraphs or
table rows.

Choose exactly one mode:
- "brief": A single-record evidence document. Its graph value is only the broad
  fact that something was granted, registered, issued, tested, assessed, passed,
  or otherwise recorded. This normally includes patent certificates, compliance
  certificates, licences, awards, registration extracts, and test or assessment
  reports. Many pages, models, standards, or raw numeric tables do not change
  this: summarize the record rather than extracting its procedural detail.
- "full": Preserve the original document when it explains reusable knowledge or
  contains many independently useful entries. This includes company structure or
  introduction, product and technical explanations, capabilities, business
  processes, customer cases, comparisons, strategy, contact directories, lists,
  mapping tables, and specification matrices.

Use filename, title, and headings as strong hints, but confirm against the
content sample. The deciding question is simple:
- If one or two sentences can faithfully state the document's overall record,
  choose "brief".
- If the document's value lies in its explanation or in its individual entries,
  choose "full".

For "brief":
- Write 1 or 2 concise factual sentences in the document language.
- State only the subject, document type, and core result, scope, issuer, status,
  date, or identifier when present.
- For a test report, state what was tested and the stated scope or outcome; do
  not copy raw measurements, instrument settings, frequency scans, or boilerplate.
- Describe the record broadly. Do not enumerate every covered model, standard,
  measurement, or table value unless one is necessary to identify the record.
- Do not return a title alone.
- Do not invent, interpret, or expand the source.
- Keep every organization name, product name, trademark, model, standard,
  certificate number, and date in its exact literal source spelling and script.
  Do not translate, transliterate, correct, normalize, or shorten named objects.
- Include one to three exact supporting source excerpts in "evidence". Each
  excerpt must be copied verbatim from the supplied sample, with no ellipsis.

For "full", return an empty brief and evidence array.

Return ONLY valid JSON:
{"mode":"full|brief","document_type":"...","brief":"...","evidence":["..."],"reason":"..."}

---

Filename: Web安全加速操作手册.pdf
Document title: Web安全加速操作手册
Headings:
- Web 安全加速操作手册
- 目录
- 一、 产品说明
- 二、 产品定位
- 三、 产品特色
- 四、 快速接入
- 4.1. 添加网站
- 4.1.1. 添加网站
- 4.1.2. 加速域名说明
- 4.2. 设置源站配置
- 4.2.1. 配置源站信息
- 4.2.2. 源站配置说明
- ➢ 协议类型说明
- ➢ 负载均衡方式说明：
- ➢ 回源设置：
- 4.3. 开启加速开关
- 4.3.1. 域名审核
- 4.3.2. 接入方式
- ➢ NS 模式
- 4.4. 开启加速开关
- 五、 功能详解
- 5.1. 业务列表
- 5.1.1. 显隐性转发
- 5.1.2. 回源配置

---BEGIN CONTENT SAMPLE---
[Page: 1]
# Web 安全加速操作手册
上海云盾信息技术有限公司
2020 年 12 月 16 日
1 / 60

[Page: 2]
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

[Page: 5]
## 一、 产品说明
表格：文档目的 说明“Web安全加速”的操作流程。 文档概要 本文档主要简述Web安全加速的网站接入流程、功能配置、易用性操作、清理缓存、统计报表等 文档读者 销售、售后、客户 名词解释 无
表格1：
列包括：文档目的、说明“Web安全加速”的操作流程。。
文档目的为文档概要；说明“Web安全加速”的操作流程。为本文档主要简述Web安全加速的网站接入流程、功能配置、易用性操作、清理缓存、统计报表等。
文档目的为文档读者；说明“Web安全加速”的操作流程。为销售、售后、客户。
文档目的为名词解释；说明“Web安全加速”的操作流程。为无。

[Page: 5]
## 二、 产品定位
YUNDUN Web 安全防护解决方案是针对 Web/API 等在线业务提供的一站式安全解决方案。以替身的攻防思想，基于大数据、AI技术和健壮的全球网络资源，一站式解决在线业务的应用漏洞、黑客渗透、爬虫 Bot、DDoS 等安全威胁，满足合规要求，并可保持或提高服务质量，全面提高用户体验。目前方案支持IPv4/IPv6 双栈自适应。

[Page: 5]
## 三、 产品特色
➢ 性能优化：前端优化、链路优化；
➢ 移动优化：协议优化，内容优化，高效链路；
➢ 统计报告：精细化的服务统计报表，提供原始日志下载；
➢ 免费 5Mbps/月的带宽峰值，不限流量，节点根据网站信誉度分配；
➢ AI+语义+智能规则多引擎驱动，支持定向威胁诱捕；
➢ 网站快照，内容防篡改，多次大型网络安保无一被黑；
➢ Bot风险管理、智能人机识别、精细化访问控制；

[Page: 6]
## 四、 快速接入
将网站快速接入 Web 安全加速，具体步骤如下：

[Page: 6]
## 4.1.1. 添加网站
登录上海云盾控制台，选择【云安全加速--Web 安全加速—业务列表】，点击【添加网站】按钮，在弹出的窗口中输入域名，点击添加按钮；

[Page: 7]
## 4.1.2. 加速域名说明
➢ 支持泛域名添加，添加后将实现对其所有次级域名加速的效果；
➢ 加速域名不支持重复添加，若遇到“域名已经存在”的问题，请联系技术支持处理；
➢ Web 安全加速体验版套餐支持添加域名无限制，但功能配置模块有限；
➢ Web安全加速付费版套餐默认仅能添加 10个域名（1 个主域名、9 个子域名），但支持更多功能配置；

[Page: 7]
## 4.2.1. 配置源站信息
点击【控制台】进入网站源站配置页面，在【回源配置】点击【新增】，填写源站配置。

[Page: 8]
## ➢ 协议类型说明
表格：协议类型 说明 HTTP 以HTTP方式进行网站加速 HTTPS 以HTTPS方式进行网站加速，选择该类型时，须要在“证书管理”模块上传证书
➢ 监听端口说明：
监听端口为 Web 安全加速节点上开启的端口，默认支持 80、443，若有其他特殊端口需求，可通过购买 Web 安全加速商业版及以上套餐或 TCP安全加速-高防IP支持；
➢ 取源协议说明：

[... middle omitted ...]

表格1：
列包括：项目、监控指标、可选时间。
项目为流量带宽；监控指标为命中缓存流量、回源总流量、CDN流量、带宽峰值（带宽及流量趋势图支持按命中/回源、大陆/海外、节点进行查询）；可选时间为今天、昨天、7天、自定义30天内。
项目为访问分析；监控指标为总请求数、加速请求数、独立IP个数、页面浏览量；可选时间为今天、昨天、7天、自定义30天内。
项目为请求分布；监控指标为浏览器分布、ISP分布、操作系统分布、请求次数全国分布TOP5、请求次数全球分布 TOP5；可选时间为今天、昨天、7天、自定义30天内。
项目为状态码分析；监控指标为状态码总数、错误码总数、错误率；可选时间为今天、昨天、7天、自定义30天内。
项目为热点分析；监控指标为热门 URLTOP20、热门 referer TOP20；可选时间为今天、昨天、7天、自定义30天内。
项目为漏洞入侵分析；监控指标为攻击总次数、攻击类型总数、攻击IP总数、TOP5攻击IP、TOP10攻击类型、攻击IP地理分布、WAF攻击趋势、入侵事件、定向攻击事件、扫描事件；可选时间为今天、昨天、7天、自定义30天内。
项目为CC 攻击分析；监控指标为攻击总次数、攻击峰值、肉鸡总数、TOP10今日被攻击界面、TOP10今日被攻击IP、CC 攻击趋势、CC 攻击统计地图；可选时间为今天、昨天、7天、自定义30天内。
项目为Bot 面板；监控指标为请求次数及占比（真人、已知合法Bot、已知恶意 Bot、未知 Bot）、Bot 请求次数趋势、Bot 访问流量趋势、动静态资源请求次数趋势、已知Bot活动分析、未知 Bot 活动分析；可选时间为今天、昨天、7天、自定义30天内。
项目为精准访问控制；监控指标为命中策略总次数、命中观察次数、命中人机识别次数、命中阻断次数、命中封禁次数、命中放行次数、命中蜜网牵引次数、规则详情列表；可选时间为今天、昨天、7天、自定义30天内。
项目为可视化推演；监控指标为实时展示 WAF 攻击数据。

[Page: 60]
## 5.8. 操作记录
操作记录可以查看 Web 安全加速操作记录，可以通过起止日期、日志关键词查询记录，可以导出查询的记录。
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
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

Filename: 白山云零信任Access2.0竞品比对.pdf
Document title: 白山云零信任Access2.0竞品比对
Headings:
- 白山云零信任Access2.0竞品比对
- 白山云零信任PK传统VPN
- 白山云零信任特性
- 分钟级交付
- 全球边缘网络
- 融合统一架构
- 免客户端访问
- 为什么选择白山云零信任？
- 中立云安全
- “管家式”安全服务
- 定制化业务适配
- 应用访问加速
- 7\*24专家服务
- 覆盖全球1000+边缘节点加速保障
- SaaS应用加速
- 突尼斯 跨境应用加速
- 零信任实践：权威认证及获奖荣誉
- 2021年可信云，白山云获评：
- ABISHAN CLOUD
- 可信云、SASE、零信任优秀案例
- Thanks

---BEGIN CONTENT SAMPLE---
[Page: 1]
## 白山云零信任Access2.0竞品比对
基于零信任理念的全新安全架构体系
2 0 2 3 年 1 月

[Page: 2]
## 白山云零信任PK传统VPN
表格：对比项 细分项 VPN Access 安全 权限维度 网络维度，全部开放 应用维度，按需最小化授权 资源保护 需要暴露VPN资源 资源隐藏 授权模式 静态一次性授权 基于身份和上下文，动态授权（MFA、SSO、位置、时间、设备、上下文等） 可视化 简单可见性 用户、访问、退出等，结合SIEM、UEBA集成，更多维度可见 性能 多数据中心连接 绕路，云上不支持硬件部署 直连，不绕路 隧道分离 全隧道模式，访问互联网受限 按需进行隧道分拆，只有需要的流量才进入企业 访问方式 客户端和服务直连，由网络运营商路由，涉及跨网 边缘就近访问，更智能、更轻量化、访问加速 可靠性 负载受限，冗余性差 可用性高，性能更优，按需适配服务资源 部署维护 配置部署 架构层面需要一定修改，硬件部署，需要专业人员操作，一定上手成本 不改变原有基础架构，易配置、快速部署，纯软件，只需要部署连接器上手成本低 扩展性 变更工作量大，扩展不便。需采购硬件设备、配置、重新设定网络、更新客户端、负载均衡、冗余等。 快速扩展，增加连接器资源即可 管理 不同安全服务不同专用管理界面 不同安全服务，统一管理界面 安全维护 排错、监控漏洞、应用补丁、安装升级，上手成本高 内部应用漏洞免疫，按需更新服务，降低上手成本 用户体验 易用性 简单易用，但需要手动维护访问资源、客户端等 简单易用，免维护，内外网一致体验。客户端集成身份认证，认证后无缝访问应用，结合统一门户作为访问入口 延时 互联网接入，访问延时大访问互联网/多数据中心资源，绕路体验不佳 专网接入，低延时访问隧道分离，业务直连，访问体验好 成本 财务支出 硬件购买，提前购买 无前期成本，即买即用上手门槛低，节省配置维护时间，便于ROI回报 人员成本 专人管理维护，一定上手成本，涉及不同团队配合；需要投入配置和维护时间
表格：白山云零信任 其他硬件零信任 网络能力 借助全球边缘网络，为任何位置员工和资源提供高性能的网络连接 • 1000+全球边缘节点 智能路由和和多协议层加速 通常无网络优化能力，难以保障偏远地区访问体验 • 无边缘节点建设 • 缺少网络层加速能力积累 运维成本 免网络改造，免升级维护，分钟级开启零信任服务，秒级扩容 · 提供白山云节点，免先期硬件投入和网关部署成本；同时支持客户提供 节点，白山云统一部署代维； • 免节点维护和升级，白山云全网自动升级 • 节点带宽秒级扩容 网关部署复杂，维护升级成本高，动辄数月 · 通常需要自行部署零信任节点，先期部署实施成本高； • 客户承担节点维护和升级成本 • 扩容成本高，通常需要升级甚至替换节点网关设备 安全兜底 10年云防积累，日均阻断上亿次的Web漏洞威胁，全网安全能力兜底 •连接器出向机制，可关闭所有入向端口，实现内网彻底隐身 节点内置高防DDoS能力，按需开启WAF服务，强化零信任安全 控制面和节点均架设在白山云安全基座，全网安全能力协同对抗，自动 升级，无需担心零信任产品自身安全风险 免客户端和客户端模式按需组合 安全积累不足，同时需要考虑零信任产品自身安全风险 • 各厂商端口隐藏机制实现水平不一，可能存在端口暴露风险 • 历史安全能力积累未与现有零信任体系融合，能力割裂独立 • 需要考虑额外购置安全产品如防火墙设备，保障零信任网关和控制面的安全风 险；同时产品漏洞风险需要运维手动升级修复 大多仅支持客户端模式访问，免客户端模式需安装浏览器插件或证书 产品报价 • 支持免客户端访问，免浏览器设置，免证书或插件安装，支持在所有能 打开浏览器的终端中便捷访问内部Web应用 服务支持 报价透明简单，按用户数+带宽收费，按需订阅 7*24白山运营和研发团队技术支持，10年一线安服实战经验积累，全天 候业务护航 报价复杂，硬件设备+多套系统授权，先期投入成本高 根据付费能力，提供相应等级服务，通常安全服务外包
表格：类比说明 白山云零信任 某云厂商零信任（SaaS） 网络能力 健壮网络保障全球任 意位置员工快速安全 访问任意位置资源 ★★★★★ ★★★★ • 全球边缘节点 全球边缘节点 智能路由、多协议层加速、智能缓存、负载均衡等 内置高防DDoS能力，无计量抗DDoS 智能动态规划最优加速路径 身份适配 支持常见认证源对接， 大 ★★ · 支持对接常见企业应用以及标准协议对接认证源； 支持定制化适配企业自建IAM，以及内部应用SSO打通 • 支持对接常见企业应用以及标准协议对接认证源； 支持自定义SSO门户页面； 安全机制 符合零信任原则和特 性，“永不信任、始 五维纵深防御体系：内网隐身/身份可信/最小授权/安全联动/可视化运营 10+年云防积累，内置WAF，日均阻断上亿次的Web漏洞威胁 可信身份、可信设备、可信应用 集成WAF安全防护 运维管理 实施部署成本，以及 • 分钟级部署 分钟级部署 敏捷易扩 展 敏捷支持新增特性， CDN、WAF、零信任均在统一控制平面管理，支持代维 零信任产品单独子系统管理 产研团队统一负责网络和安全，架构扁平，迭代敏捷快速 零信任仅为平台其中一款独立产品，各产品线协同 服务支持 安全服务保障 节点随需扩容，无内部复杂流程，各类网络和安全问题分钟级响应 成本相 对较高 ★★ 7*24运营和研发团队技术支持，10+年一线安服实战经验积累 • 根据付费能力，提供相应等级服务
表格1：
列包括：对比项、细分项、VPN、Access。

[... middle omitted ...]

[Page: 6]
## 中立云安全
多网：支持与多厂家SD-WAN集成；
• 多云：支持对接多家公有云；
一体化安全：开放生态合作，多个领域合作联动，打造全链路一体化零信任安全体系；

[Page: 6]
## “管家式”安全服务
7\*24安全专家团队全方位立体护航，提供配置代维服务；
一线安服实战经验积累，服务千家政企客户，获高度认可；

[Page: 6]
## 定制化业务适配
• 敏捷定制：敏捷开发适配客户业务，保障各类业务接入零信任后的业务办公体验；
品牌呈现：支持定制化门户域名、客户端样式等，提供深度品牌化支持；

[Page: 6]
## 应用访问加速
总部/分支应用定向访问加速，效果提升50%以上；
全球互联网应用及SaaS服务访问加速，效果提升50%以上；

[Page: 7]
## 7\*24专家服务
汇聚白山云顶尖安全专家，作为值守团队上升响应通道。为客户提供7\*24小时的售后服务、产品托管、渗透测试、应急响应、重保护航等专家级安全服务。拥有10年一线安服实战经验积累，服务千家政企客户，获得高度认可。
售后服务
产品托管
渗透测试
X重保护航
应急响应
白山云7\*24业务护航，平台级联防联控，敏捷易扩展

[Page: 8]
## SaaS应用加速
• 客户终端通过轻量级客户端，接入白山自有边缘云网络，借助部署在全球的PoP节点，就近调度到SaaS应用边缘节点，以实现流畅访问
• 采用白山云自有加密传输协议，全程加密，保障数据安全

[Page: 8]
## 突尼斯 跨境应用加速
• 跨境应用加速服务，覆盖全球
• 依托白山云优质网络资源及融合网络，实现全球网络就近接入和跨地域部署尼
• 减少延迟、抖动、丢包等网络问题，为客户圣保罗提供高性能，高质量的网络加速服务

[Page: 9]
## 2021年可信云，白山云获评：
先进级
广域网用户零信任访问代表厂商
AAA级

[Page: 9]
## 可信云、SASE、零信任优秀案例
贵州白山云科技股份有限公司白山云网络安全同态云化（SASE）解决方案荣获
2021数字化赋能千行百业优秀解决方案
信息化建设服务平台二〇二一年十二月
白山云凭借其Baishan Canvas平台强大的「网络+安全+算力」能力，获评SASE成熟度能力先进级（全国6家之一）；作为广域网用户零信任访问的代表厂商，通过零信任安全能力评估（全国九家之一）并被选任 “零信任标准推进和测评实验室”副理事长单位，20项实审和授权专利 A Λ自

[Page: 10]
## Thanks
A 白山云科技BAISHANCLOUD
Copyright © 2015-2022 Baishan. All rights reserved.
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
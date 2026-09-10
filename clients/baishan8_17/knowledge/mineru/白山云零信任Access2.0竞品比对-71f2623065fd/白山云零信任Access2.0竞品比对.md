## 白山云零信任Access2.0竞品比对

基于零信任理念的全新安全架构体系

2 0 2 3 年 1 月

## 白山云零信任PK传统VPN

<table><tr><td rowspan=1 colspan=1>对比项</td><td rowspan=1 colspan=1>细分项</td><td rowspan=1 colspan=1>VPN</td><td rowspan=1 colspan=1>Access</td></tr><tr><td rowspan=4 colspan=1>安全</td><td rowspan=1 colspan=1>权限维度</td><td rowspan=1 colspan=1>网络维度，全部开放</td><td rowspan=1 colspan=1>应用维度，按需最小化授权</td></tr><tr><td rowspan=1 colspan=1>资源保护</td><td rowspan=1 colspan=1>需要暴露VPN资源</td><td rowspan=1 colspan=1>资源隐藏</td></tr><tr><td rowspan=1 colspan=1>授权模式</td><td rowspan=1 colspan=1>静态一次性授权</td><td rowspan=1 colspan=1>基于身份和上下文，动态授权（MFA、SSO、位置、时间、设备、上下文等）</td></tr><tr><td rowspan=1 colspan=1>可视化</td><td rowspan=1 colspan=1>简单可见性</td><td rowspan=1 colspan=1>用户、访问、退出等，结合SIEM、UEBA集成，更多维度可见</td></tr><tr><td rowspan=4 colspan=1>性能</td><td rowspan=1 colspan=1>多数据中心连接</td><td rowspan=1 colspan=1>绕路，云上不支持硬件部署</td><td rowspan=1 colspan=1>直连，不绕路</td></tr><tr><td rowspan=1 colspan=1>隧道分离</td><td rowspan=1 colspan=1>全隧道模式，访问互联网受限</td><td rowspan=1 colspan=1>按需进行隧道分拆，只有需要的流量才进入企业</td></tr><tr><td rowspan=1 colspan=1>访问方式</td><td rowspan=1 colspan=1>客户端和服务直连，由网络运营商路由，涉及跨网</td><td rowspan=1 colspan=1>边缘就近访问，更智能、更轻量化、访问加速</td></tr><tr><td rowspan=1 colspan=1>可靠性</td><td rowspan=1 colspan=1>负载受限，冗余性差</td><td rowspan=1 colspan=1>可用性高，性能更优，按需适配服务资源</td></tr><tr><td rowspan=4 colspan=1>部署维护</td><td rowspan=1 colspan=1>配置部署</td><td rowspan=1 colspan=1>架构层面需要一定修改，硬件部署，需要专业人员操作，一定上手成本</td><td rowspan=1 colspan=1>不改变原有基础架构，易配置、快速部署，纯软件，只需要部署连接器上手成本低</td></tr><tr><td rowspan=1 colspan=1>扩展性</td><td rowspan=1 colspan=1>变更工作量大，扩展不便。需采购硬件设备、配置、重新设定网络、更新客户端、负载均衡、冗余等。</td><td rowspan=1 colspan=1>快速扩展，增加连接器资源即可</td></tr><tr><td rowspan=1 colspan=1>管理</td><td rowspan=1 colspan=1>不同安全服务不同专用管理界面</td><td rowspan=1 colspan=1>不同安全服务，统一管理界面</td></tr><tr><td rowspan=1 colspan=1>安全维护</td><td rowspan=1 colspan=1>排错、监控漏洞、应用补丁、安装升级，上手成本高</td><td rowspan=1 colspan=1>内部应用漏洞免疫，按需更新服务，降低上手成本</td></tr><tr><td rowspan=2 colspan=1>用户体验</td><td rowspan=1 colspan=1>易用性</td><td rowspan=1 colspan=1>简单易用，但需要手动维护访问资源、客户端等</td><td rowspan=1 colspan=1>简单易用，免维护，内外网一致体验。客户端集成身份认证，认证后无缝访问应用，结合统一门户作为访问入口</td></tr><tr><td rowspan=1 colspan=1>延时</td><td rowspan=1 colspan=1>互联网接入，访问延时大访问互联网/多数据中心资源，绕路体验不佳</td><td rowspan=1 colspan=1>专网接入，低延时访问隧道分离，业务直连，访问体验好</td></tr><tr><td rowspan=2 colspan=1>成本</td><td rowspan=1 colspan=1>财务支出</td><td rowspan=1 colspan=1>硬件购买，提前购买</td><td rowspan=2 colspan=1>无前期成本，即买即用上手门槛低，节省配置维护时间，便于ROI回报</td></tr><tr><td rowspan=1 colspan=1>人员成本</td><td rowspan=1 colspan=1>专人管理维护，一定上手成本，涉及不同团队配合；需要投入配置和维护时间</td></tr></table>

白山云零信任PK硬件部署零信任
<table><tr><td>白山云零信任</td><td></td><td>其他硬件零信任</td></tr><tr><td>网络能力</td><td>借助全球边缘网络，为任何位置员工和资源提供高性能的网络连接 • 1000+全球边缘节点 智能路由和和多协议层加速</td><td>通常无网络优化能力，难以保障偏远地区访问体验 • 无边缘节点建设 • 缺少网络层加速能力积累</td></tr><tr><td>运维成本</td><td>免网络改造，免升级维护，分钟级开启零信任服务，秒级扩容 · 提供白山云节点，免先期硬件投入和网关部署成本；同时支持客户提供 节点，白山云统一部署代维； • 免节点维护和升级，白山云全网自动升级 • 节点带宽秒级扩容</td><td>网关部署复杂，维护升级成本高，动辄数月 · 通常需要自行部署零信任节点，先期部署实施成本高； • 客户承担节点维护和升级成本 • 扩容成本高，通常需要升级甚至替换节点网关设备</td></tr><tr><td>安全兜底</td><td>10年云防积累，日均阻断上亿次的Web漏洞威胁，全网安全能力兜底 •连接器出向机制，可关闭所有入向端口，实现内网彻底隐身 节点内置高防DDoS能力，按需开启WAF服务，强化零信任安全 控制面和节点均架设在白山云安全基座，全网安全能力协同对抗，自动 升级，无需担心零信任产品自身安全风险 免客户端和客户端模式按需组合</td><td>安全积累不足，同时需要考虑零信任产品自身安全风险 • 各厂商端口隐藏机制实现水平不一，可能存在端口暴露风险 • 历史安全能力积累未与现有零信任体系融合，能力割裂独立 • 需要考虑额外购置安全产品如防火墙设备，保障零信任网关和控制面的安全风 险；同时产品漏洞风险需要运维手动升级修复 大多仅支持客户端模式访问，免客户端模式需安装浏览器插件或证书</td></tr><tr><td>产品报价</td><td>• 支持免客户端访问，免浏览器设置，免证书或插件安装，支持在所有能 打开浏览器的终端中便捷访问内部Web应用</td><td></td></tr><tr><td>服务支持</td><td>报价透明简单，按用户数+带宽收费，按需订阅 7*24白山运营和研发团队技术支持，10年一线安服实战经验积累，全天 候业务护航</td><td>报价复杂，硬件设备+多套系统授权，先期投入成本高 根据付费能力，提供相应等级服务，通常安全服务外包</td></tr></table>

白山云零信任PK某云厂商零信任
<table><tr><td></td><td>类比说明</td><td>白山云零信任</td><td>某云厂商零信任（SaaS）</td></tr><tr><td rowspan="3">网络能力</td><td rowspan="3">健壮网络保障全球任 意位置员工快速安全 访问任意位置资源</td><td>★★★★★</td><td>★★★★</td></tr><tr><td>• 全球边缘节点</td><td>全球边缘节点</td></tr><tr><td>智能路由、多协议层加速、智能缓存、负载均衡等 内置高防DDoS能力，无计量抗DDoS</td><td>智能动态规划最优加速路径</td></tr><tr><td rowspan="3">身份适配</td><td rowspan="3">支持常见认证源对接，</td><td></td><td></td></tr><tr><td>大</td><td>★★</td></tr><tr><td>· 支持对接常见企业应用以及标准协议对接认证源； 支持定制化适配企业自建IAM，以及内部应用SSO打通</td><td>• 支持对接常见企业应用以及标准协议对接认证源； 支持自定义SSO门户页面；</td></tr><tr><td rowspan="3">安全机制</td><td rowspan="3">符合零信任原则和特 性，“永不信任、始</td><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td>五维纵深防御体系：内网隐身/身份可信/最小授权/安全联动/可视化运营 10+年云防积累，内置WAF，日均阻断上亿次的Web漏洞威胁</td><td>可信身份、可信设备、可信应用 集成WAF安全防护</td></tr><tr><td rowspan="3">运维管理</td><td rowspan="3">实施部署成本，以及</td><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td>• 分钟级部署</td><td>分钟级部署</td></tr><tr><td rowspan="3">敏捷易扩 展</td><td rowspan="3">敏捷支持新增特性，</td><td>CDN、WAF、零信任均在统一控制平面管理，支持代维</td><td>零信任产品单独子系统管理</td></tr><tr><td>产研团队统一负责网络和安全，架构扁平，迭代敏捷快速</td><td></td></tr><tr><td></td><td>零信任仅为平台其中一款独立产品，各产品线协同</td></tr><tr><td rowspan="3">服务支持</td><td rowspan="3">安全服务保障</td><td>节点随需扩容，无内部复杂流程，各类网络和安全问题分钟级响应</td><td>成本相 对较高</td></tr><tr><td>★★</td><td></td></tr><tr><td>7*24运营和研发团队技术支持，10+年一线安服实战经验积累</td><td>• 根据付费能力，提供相应等级服务</td></tr></table>

## 白山云零信任特性

10年云防积累  
10年+安全攻防实战积累，无需担心零信任网关本身安全风险，同时增强安全兜底能力

彻底隐藏攻击面零信任连接器出向连接机制彻底隐藏内网端口，使得外界找不到攻击对象，收敛攻击面

## 分钟级交付

分钟级开启零信任之旅，免硬件部署、免网络改造、免复杂配置、免升级维护，即开即用，灵活扩容

## 全球边缘网络

基于1000+全球边缘节点，为全球任何位置的员工和资源提供可靠和高性能的网络连接

## 融合统一架构

每个边缘节点具备对称的网络和安全能力，一次接入即可开启多种网络、安全服务，统一配置和运营

## 免客户端访问

免客户端访问，无需进行任何浏览器设置，免安装任何证书或插件，支持在所有能打开浏览器的终端中便捷访问内部Web应用

## 为什么选择白山云零信任？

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

## 7\*24专家服务

汇聚白山云顶尖安全专家，作为值守团队上升响应通道。为客户提供7\*24小时的售后服务、产品托管、渗透测试、应急响应、重保护航等专家级安全服务。拥有10年一线安服实战经验积累，服务千家政企客户，获得高度认可。

售后服务

产品托管

渗透测试

X重保护航

应急响应

白山云7\*24业务护航，平台级联防联控，敏捷易扩展

## 覆盖全球1000+边缘节点加速保障

## SaaS应用加速

• 客户终端通过轻量级客户端，接入白山自有边缘云网络，借助部署在全球的PoP节点，就近调度到SaaS应用边缘节点，以实现流畅访问

• 采用白山云自有加密传输协议，全程加密，保障数据安全

## 突尼斯 跨境应用加速

• 跨境应用加速服务，覆盖全球

• 依托白山云优质网络资源及融合网络，实现全球网络就近接入和跨地域部署尼

• 减少延迟、抖动、丢包等网络问题，为客户圣保罗提供高性能，高质量的网络加速服务

![](images/8c5405896a9aadebbf0a3622e9d3a466744d2503519b53f74836a7e75b6db058.jpg)

## 零信任实践：权威认证及获奖荣誉

![](images/c3a569fe47312037ca490a0908178da81f490430dcb67bfd27109c5a19995dec.jpg)

## 2021年可信云，白山云获评：

![](images/710b3a1d4be9ab940cbe62064f14b28bd99d756ba8a3bf09fdb9cc54264465dc.jpg)

先进级

![](images/31adc90aa6d9445df9adc710cc89978a137074d61671033e231d7acaad14d6a7.jpg)

广域网用户零信任访问代表厂商

![](images/023fd5aed33429fe4db75c5d84c12ed6f979940bac1eddd9a165e481727086c1.jpg)

AAA级

![](images/3f854b7ad85c2b1aaaf9d792708b3db1630154fbe0296f57f991c0419915b67f.jpg)

![](images/45d7ee010a19e6bbf3347e12dfda91b0d12f5f40bccfdfe44993de76a83cd036.jpg)

![](images/06ab769c6019f71bc8c50ee09d06d82887d8e69ee442c4542eae8282f5809620.jpg)

![](images/188accf1a49492e68abe2ddbcfe885bef2b9f97159e20f8fd1243e7c2226bbd3.jpg)

![](images/0d1f555153533fc30e77e01f71d206687227f9079d04c20537e03c7f7db5e72b.jpg)

![](images/976ac178e13c890ddc2ab97d29ddf1b94edd7b181e0a8ec9de5e096d4d2b76e8.jpg)

## ABISHAN CLOUD

## 可信云、SASE、零信任优秀案例

贵州白山云科技股份有限公司白山云网络安全同态云化（SASE）解决方案荣获

2021数字化赋能千行百业优秀解决方案

信息化建设服务平台二〇二一年十二月

![](images/b11dcf8961865d601a0a72492a3c2ce6d863f0e4ab58f77a5333588c83d45ad1.jpg)

白山云凭借其Baishan Canvas平台强大的「网络+安全+算力」能力，获评SASE成熟度能力先进级（全国6家之一）；作为广域网用户零信任访问的代表厂商，通过零信任安全能力评估（全国九家之一）并被选任 “零信任标准推进和测评实验室”副理事长单位，20项实审和授权专利 A Λ自

## Thanks

A 白山云科技BAISHANCLOUD

Copyright © 2015-2022 Baishan. All rights reserved.
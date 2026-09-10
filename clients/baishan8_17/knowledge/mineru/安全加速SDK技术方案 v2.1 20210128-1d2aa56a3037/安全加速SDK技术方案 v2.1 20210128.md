# 安全加速SDK防护方案

![](images/c3c049c6520ed35b23ad6defdafe5472ac8f17f2c3952d1f076f75854d96ebc8.jpg)

上海云盾信息技术有限公司

日 期：2021年1月

## 目录

1.安全加速 SDK 简介<sup>..</sup>   
2.防护能力简介<sup>...</sup>   
2.1 终端安全<sup>..</sup> ..   
2.2 智能调度<sup>.</sup> 4   
2.3云端管理平台<sup>.</sup> 5   
2.4 智能分析<sup>...</sup> 5   
3.防护优势<sup>......</sup>   
3.1 与传统高防服务相比.   
3.2与友商能力相比<sup>..</sup> .   
4.应用场景<sup>........</sup> ...   
4.1 适用场景<sup>.</sup> <sup>..</sup>11   
4.2不适用场景<sup>.</sup> ..   
5.用户案例<sup>....</sup> ..   
5.1西南某大型棋牌游戏<sup>..</sup> <sup>.</sup> 12   
5.2某大型电商平台... ..   
6.接入流程<sup>...</sup> ..

## 1.安全加速SDK 简介

安全加速SDK是白山云盾集十年DDOS防护经验，以全新算法、大数据分析技术、海量分布式节点为基础，以智能防护和去中心化调度为特点，针对 APP应用推出的基于SDK流量接管和智能风控调度的下一代移动抗DDoS革命性产品，专业对抗大规模定向持续性DDoS攻击。基于身份访问，构建端、边、云一体化纵深安全加速，可解决PC客户端、移动、IOT新场景面临的各种安全问题。支持Android、iOS、Windows，通过集成安全SDK，APP将具备全方位的安全防护能力。

安全加速SDK打破了传统资源对抗式DDOS防御，将传统单一的硬件+硬件资源对抗转移到了多维度软件+弹性资源对抗。更加注重终端风险检测、风险隔离安全可信访问，全球1000+多云BGP分布式防护节点和自研调度系统，确保调度秒级生效，极大提升APP全网访问体验。DDOS兜底防护，具备极高性价比，且无任何漏防、误防，同时攻击事件关联将大大提升溯源的成功率，从根本上解决了攻防不对等的问题。

## 2.防护能力简介

传统防护主要依靠海量带宽堆积硬性抵御DDOS攻击，存在严重攻防资源不对等问题；依赖DNS进行域名解析和调度，节点调度生效时间缓慢，缓存机制引起域名解析异常；高防节点资源有限，应对大规模攻击时防护不稳定，存在误防、漏防现象，严重影响正常业务；按流量收取防护费用，价格高昂。

和传统防护不同，安全加速SDK不再单纯依靠高防IP死扛的方式抗DDoS攻击，而是通过智能调度系统为每个终端提供不同服务节点，防护节点是海量的，每个用户分配到的防护资源都不同且相对固定，黑客无法获知其他用户分配到的IP情况，即使黑客发起攻击其影响也局限在极少量P，不影响其他用户访问。并且因为每个终端分配的 IP 是确定的，如果被分配到IP 遭受了攻击，通过事件关联技术，系统可以快速定位攻击端及时隔离风险用户，极大提升了溯源能力。

整个防护体系包含四大模块，分别是SDK、融合边缘平台、智能分析及云端管理平台。

![](images/86ae57fb5e2863c2950d8b9a6c470a059a4cae8c5fcf80df89e28d0aa3d5234f.jpg)  
安全加速SDK技术架构

## 2.1终端安全

## 2.1.1环境安全检测

安全加速SDK是专门为原生APP应用开发的集防护加速为一体的安全产品，在使用时用户需要在自身APP 中嵌入AntiDDoS-SDK，SDK 全面覆盖iOS、Android、Windows。通过SDK可以精准识别每个终端当前运行环境风险（虚拟机、模拟器运行、加速器、系统root/越狱、修改器、多开运行、调试/注入/Hook/DUMP），网络环境信息（代理、4G/WIFI、链路质量、网络线路、网络延迟)。通过设备信誉模型智能评估设备风险等级，为智能调度、身份可信识别提供多维度参考数据，同时辅以智能入侵检测引擎，标记检测到的风险设备，结合精准访问控制可精准拦截识别出的可疑设备。

## 2.1.2应用安全管控

AntiDDoS-SDK可对应用自身风险进行检测，通过APP签名技术，对APP应用的每个文件分配唯一识别指纹，替换任何一个文件将导致应用无法运行，可有效识别应用风险，防止应用被广告病毒植入、二次打包、功能屏蔽、仿冒钓鱼等恶意破解。基于SASE架构，隐藏业务真实主机，黑客无法在互联网上发起扫描和定向入侵。

## 2.1.3业务安全防护

随着移动互联网的发展APP应用范围越来越广，其面临的业务安全威胁也日益严峻，安全加速SDK基于SASE架构，天生具备WAF和业务安全防护能力。依托设备风险识别和可信访问，杜绝一切未经认证的流量，可高效解决恶意注册、撞库、暴力破解、针对APP的大流量CC攻击、短信/验证码接口被刷、机器批量投票、灌水/恶意评论、渠道刷量作弊等业务问题。

## 2.1.4数据加密传输

APP在集成AntiDDoS-SDK后，终端在启用APP应用时，全部业务数据在发送前会通过自研加密算法对数据进行加密处理，每个终端均分配唯一秘钥，当数据传输至分布式节点后由节点进行数据解密及校验。未通过校验的连接会被丢弃，并且此次连接会被记录为非法连接并进入全局恶意IP信誉库，通过校验的数据会被转发至业务服务器。加密数据在网络中进行传播时可防止数据遭受监听、嗅探，黑客无法抓包获取域名、URL、API等业务相关内容数据，无法做任何伪造和重放攻击请求。即使通过破解应用包获取URL也无法直接访问，可有效防护系统漏洞、恶意爬虫、薅羊毛等业务场景。

## 2.1.5 可信访问

针对CC攻击，目前已有CC防护方案不论是针对比较规范的应用层协议（http、https、ws、wss、TCP）还是针对私有不常见的协议，常见防护模式基本上是通过限制单 IP 的总连接数和连接建立频率，或者通过数据报文的一些特征来配置防护策略，这种模式不仅存在大量的误防和漏防，还要根据攻击特征动态调整防护策略，对安全运维能力要求高，防护能力不理想。

安全加速SDK通过与防护节点建立加密隧道，接管客户端与服务器端网络连接，一链一密，对每一个TCP连接都会进行身份认证，可准确识别攻击者与正常访客。非正常访客发送的数据包由于无法通过TCP连接校验而被直接丢弃，黑客更无法攻击到应用层业务，肉鸡仅可以使用一次便被精准识别，结合精准访问访问控制可实现CC100%识别防御，从根本上解决CC攻击问题，做到零误防、零漏防，真正为用户业务保驾护航。

## 2.1.6 SDK安全加固

对AntiDDoS-SDK进行了高强度安全加固，防止黑客进行反编译、逆向分析，反调试技术可保障业务防护逻辑不被破解。

## 2.2 智能调度

融合边缘平台的核心为智能调度模块，智能调度模块用来替代DNS为终端分配资源，根据终端信誉值、攻击情况、链路情况，结合自研的调度算法为终端合理分配服务节点。通过1000+多云BGP加速节点资源可在彻底解决 DDOS防护问题的同时提升APP全网访问体验。

智能调度模块的优势主要体现在以下六个方面：

1、抗DDOS攻击：服务节点针对终端完全隐身，黑客无法获知攻击目标，无法直接针对服务节点发起攻击。针对每个终端，智能调度算法会根据设备信誉值分配服务IP，针对信誉优秀的设备分配 BGP 优质线路，信誉值一般的设备分配普通防护节点，针对信誉值低的设备分配高防资源，针对高危风险终端分配虚假节点。黑客即使使用真实设备采用抓包方式也仅可以获知分配给该终端的节点 IP，无法获知其他访客所使用的IP信息。当此IP被攻击瘫痪时，业务之间不会互相影响。通过灵活的调度算法，可以区别对待真实访客和黑客，将不同用户调度到不同服务节点或虚假节点，全力防御超大规模DDOS攻击的同时不影响任何一个真实用户的访问体验。

2、全网访问加速：通过终端环境信息检测和设备信誉评估，从分布式节点中每一个终端调度分配最优节点，智能选择最优解析线路，实现就近节点接入，结合UDP多路传输、跨国跨境加速等技术，提高全网用户访问速度，确保访问超低延迟和高可靠性，有效提升访客体验。

3、取代DNS解析：智能调度系统替代了传统以DNS解析方式进行服务节点分配的方式，通过调度算法进行节点分配，秒级生效。因此可从根本上解决DNS解析带来的风险和不足，如针对DNS的攻击、高防IP中更换节点后因DNS 缓存问题和生效延迟问题无法及时生效，可有效避免DNS解析被劫持、被投毒。

4、多维度全面监控：实现对海量防护节点多维度、细颗粒度的全面监控，当监控到节点有异常时可及时剥离异常节点，实现故障自动隔离和业务风险隔离。

5、节点资源弹性可扩展：节点池可根据业务场景灵活配置和弹性伸缩，秒级生效。

6、攻击溯源：可自动关联攻击事件和风险终端，自动隔离风险终端，隔离攻击风险，提升溯源准确性。

## 2.3 云端管理平台

云端管理平台用来为每个APP提供配置管理和节点资源管理，支持七层及四层配置。可对业务实现分组精确管理和智能调度配置，针对业务端口多的情景，提供批量操作，降低配置难度。

## 2.4 智能分析

## 2.4.1大数据分析

用户的访问及防护日志会实时上传至大数据平台，结合多年的互联网防护安全日志沉淀，对访问及防护日志进行大数据分析，从日志中挖掘威胁情报、进行安全数据分析、运营数据分析，主动完善防护策略，不断提高防护能力、攻击溯源能力、全景运营报告数据支持能力。

同时，大数据分析可获取每个玩家的活跃度、终端到防护节点的网络链路、设备信誉等级等信息，给智能分析决策提供了重要参考。海量的数据分析和攻击事件关联能力还能根据节点受攻击情况，进一步确定黑客抓包设备，精准隔离攻击设备，并为攻击溯源提供重要情报。

## 2.4.2攻击溯源

智能调度系统详细记录节点调度信息，因每个 IP节点属于每个终端独用资源，因此若被分配到的IP遭受攻击，根据调度信息可快速定位攻击设备，实时分析僵尸网络、C2控制端（C2家族、C2域名、C2IP），同时依靠威胁数据分析可以极大提升攻击溯源成功机率。

## 2.4.3运营报告

安全加速SDK不仅可展示防护数据，还具备运营数据分析能力，可提供全场景运营报告。报告内容涵盖DDoS/CC攻击数据、访问分析（独立用户信息、玩家活跃度、用户在线时长、操作系统信息、TCP会话趋势、访客分布、运营商信息）业务安全分析（攻击事件、设备信誉信息、终端风险信息）等运营数据帮助用户实现精准运营。

CC攻击统计地图  
CC攻击趋势  
![](images/a3c74c796f82fc18faff59bb07e48454832d2cf2e5ed7fc6c45fc85272725cb5.jpg)

![](images/44db05480ea29020ded640e8a22a92f51c32e45048c4c90ee3ba0ff154f1c10f.jpg)

<table><tr><td>省份</td><td>攻击次数占比</td><td></td></tr><tr><td>1 甘肃</td><td></td><td>1,275次 41.00%</td></tr><tr><td>2 上海</td><td></td><td>1,016次 32.70%</td></tr><tr><td>3 浙江</td><td></td><td>151次 4.90%</td></tr><tr><td>4 广东</td><td></td><td>144次 4.60%</td></tr><tr><td>5 河南</td><td></td><td>141次 4.50%</td></tr><tr><td>6 福建</td><td></td><td>122次 3.90%</td></tr><tr><td>7 中国</td><td></td><td>94 次 3.00%</td></tr><tr><td>8 北京</td><td></td><td>46 次 1.50%</td></tr><tr><td>9 四川</td><td></td><td>33次1.10% 。</td></tr><tr><td>10 新疆</td><td>26次</td><td>0.80%</td></tr></table>

![](images/10352a205ab9fc8499e8f46531bff9bf5e8ccecd36c50a731080c4b0712d7481.jpg)

![](images/b16dc089baac3092a4248ff3ade1e85e41796eb78b97afbd167849ad79d2de7e.jpg)

访客分布

![](images/f978fe3295e61958b07b9a1913af9df8e5d85ea2c88245b1623d9f61e14007dc.jpg)

![](images/70297308bbe223cf8fb603b9726f19a03f3ee6051230b2a3ec7c573e0e624b0a.jpg)

<table><tr><td>省份</td><td></td><td>访客个数占比</td></tr><tr><td>1</td><td>广东</td><td>12个 8.80%</td></tr><tr><td>2</td><td>新疆</td><td>9个 6.60%</td></tr><tr><td>3</td><td>江苏</td><td>8个 5.80%</td></tr><tr><td>4</td><td></td><td>8个 5.80%</td></tr><tr><td>5</td><td></td><td>7个 5.10%</td></tr><tr><td>6 江西</td><td></td><td>7个 5.10%</td></tr><tr><td>7 上海</td><td></td><td>6个 4.40%</td></tr><tr><td>8 中国</td><td></td><td>6个 4.40%</td></tr><tr><td>9</td><td></td><td>6个 4.40%</td></tr><tr><td>10 河北</td><td></td><td>6个 4.40%</td></tr></table>

![](images/f04b49df40bd15cb84fc0a5f8eb44d14eea9cfb207aff0513b8aa418a695b28c.jpg)

<table><tr><td>设备信誉</td><td>数量占比</td></tr><tr><td>普通</td><td>5个 4.40%</td></tr><tr><td>优质</td><td>103个 91.20%</td></tr><tr><td>风险</td><td>5个 4.40%</td></tr></table>

## 3.防护优势

## 3.1与传统高防服务相比

与传统高防 IP 产品相比，上海云盾安全加速SDK优势如下：

<table><tr><td colspan="1" rowspan="1">参数</td><td colspan="1" rowspan="1">传统方案</td><td colspan="1" rowspan="1">APP版</td></tr><tr><td colspan="1" rowspan="1">防护能力</td><td colspan="1" rowspan="1">中心化防护，抗攻击能力有限</td><td colspan="1" rowspan="1">去中心化防护，理论上无上限的抗攻击能力</td></tr><tr><td colspan="1" rowspan="1">稳定性</td><td colspan="1" rowspan="1">海量攻击情况下，非常容易卡顿、掉线，稳定性无法保证</td><td colspan="1" rowspan="1">海量攻击情况下不掉线、不卡顿，稳定性有保障</td></tr><tr><td colspan="1" rowspan="1">节点个数</td><td colspan="1" rowspan="1">节点数量有限，容易被逐一打死</td><td colspan="1" rowspan="1">1000+多云BGP节点，秒级调度切换，即使有攻击影响也非常有限</td></tr><tr><td colspan="1" rowspan="1">网络链路</td><td colspan="1" rowspan="1">高防一般为电信、联通线路，防护IP有限，链路无保证</td><td colspan="1" rowspan="1">大量节点，完善的链路监控，客户端最快链路调度，网络加速</td></tr><tr><td colspan="1" rowspan="1">CC防护</td><td colspan="1" rowspan="1">防护不佳，大量漏杀和误杀，严重影响业务</td><td colspan="1" rowspan="1">100%CC防护能力，0误杀漏杀</td></tr><tr><td colspan="1" rowspan="1">启动防护</td><td colspan="1" rowspan="1">识别攻击行为需要一个过程</td><td colspan="1" rowspan="1">即刻识别攻击行为</td></tr><tr><td colspan="1" rowspan="1">攻击成本</td><td colspan="1" rowspan="1">黑客轻易打出几百 Gbps的攻击</td><td colspan="1" rowspan="1">找不到攻击目标，黑客成本很高</td></tr><tr><td colspan="1" rowspan="1">防护成本</td><td colspan="1" rowspan="1">防护成本很高</td><td colspan="1" rowspan="1">防护成本较低，极具性价比</td></tr><tr><td colspan="1" rowspan="1">接入方式</td><td colspan="1" rowspan="1">需要 DNS 解析</td><td colspan="1" rowspan="1">无需 DNS 解析</td></tr><tr><td colspan="1" rowspan="1">弹性防护</td><td colspan="1" rowspan="1">弹性防护有限度，成本高昂</td><td colspan="1" rowspan="1">弹性扩展，成本很低</td></tr><tr><td colspan="1" rowspan="1">调度能力</td><td colspan="1" rowspan="1">调度时间很长</td><td colspan="1" rowspan="1">秒级调度，快速切换节点</td></tr><tr><td colspan="1" rowspan="1">调度策略</td><td colspan="1" rowspan="1">调度策略很简单</td><td colspan="1" rowspan="1">多维度，调度策略很灵活，风险隔离，攻击隔离</td></tr><tr><td colspan="1" rowspan="1">节点使用</td><td colspan="1" rowspan="1">用户集中到少数几个防护节点上</td><td colspan="1" rowspan="1">用户分散到不同节点上，每个客户分配的节点都不通</td></tr><tr><td colspan="1" rowspan="1">隐秘性</td><td colspan="1" rowspan="1">黑客很容易找到攻击目标</td><td colspan="1" rowspan="1">黑客很难找到攻击目标</td></tr><tr><td colspan="1" rowspan="1">防护配置</td><td colspan="1" rowspan="1">需配置防护策略</td><td colspan="1" rowspan="1">无需配置防护策略</td></tr><tr><td colspan="1" rowspan="1">策略制定</td><td colspan="1" rowspan="1">需根据攻击特征调整防护策略，安全运维压力大</td><td colspan="1" rowspan="1">无需防护策略，一次接入，终身免疫</td></tr><tr><td colspan="1" rowspan="1">防护范围</td><td colspan="1" rowspan="1">容易被黑客找到攻击URL</td><td colspan="1" rowspan="1">链路加密，黑客找不到攻击URL</td></tr><tr><td colspan="1" rowspan="1">业务安全</td><td colspan="1" rowspan="1">需单独购买业务安全服务</td><td colspan="1" rowspan="1">天生具有防外挂、欺诈作弊等业务安全能力</td></tr><tr><td colspan="1" rowspan="1">WAF防护</td><td colspan="1" rowspan="1">需单独配置 WAF 策略</td><td colspan="1" rowspan="1">天生具有WAF能力，无需配置WAF规则</td></tr><tr><td colspan="1" rowspan="1">运营数据</td><td colspan="1" rowspan="1">难以精确统计用户数量等运营数据</td><td colspan="1" rowspan="1">可精确统计用户数量、分布区域、历史在线，实现精准运营</td></tr><tr><td colspan="1" rowspan="1">攻击溯源</td><td colspan="1" rowspan="1">溯源困难</td><td colspan="1" rowspan="1">溯源成功率将大大提升</td></tr></table>

## 3.2与友商能力相比

一些友商，基于相同的理念，推出了类似的产品。这些产品（尤其是一些小安全公司）无论是产品成熟度、稳定性、可扩展性等方面都存在一些问题，也没有经过大量客户的使用验证。上海云盾安全加速SDK产品自上线以来，成功为多个棋牌游戏客户完美防护，为业务保驾护航。以下为和某国内知名友商对比情况，安全加速SDK在价格、定价策略灵活性、防护能力、客户服务等方面有显著优势：

<table><tr><td colspan="1" rowspan="1">参数</td><td colspan="1" rowspan="1">某云厂商</td><td colspan="1" rowspan="1">安全加速 SDK</td></tr><tr><td colspan="1" rowspan="1">防护价格</td><td colspan="1" rowspan="1">比较昂贵，90万一年起，最高版本2000万一年左右，按年付费，门槛高</td><td colspan="1" rowspan="1">性价比更高，按DAU计费</td></tr><tr><td colspan="1" rowspan="1">节点数量</td><td colspan="1" rowspan="1">10个（90万一年）到400个（2000万一年）之间，节点越多，价格越贵；基本上是云厂商自己的BGP和高防，无法保证玩家就近接入</td><td colspan="1" rowspan="1">全国大量防护节点，1000个以上，极具性价比；玩家就近接入保证低延迟；自建多个高防机房加多云厂商混合资源，结合设备信誉分级，不同玩家调度到不同节点</td></tr><tr><td colspan="1" rowspan="1">节点资源</td><td colspan="1" rowspan="1">不支持弹性扩容</td><td colspan="1" rowspan="1">支持弹性扩容，秒级生效</td></tr><tr><td colspan="1" rowspan="1">防护能力</td><td colspan="1" rowspan="1">需搭配高防IP使用（额外收费），高防IP只有300G防护能力，有黑洞风险</td><td colspan="1" rowspan="1">无上限的防护能力，稳定性更高；自动无限扩缩，云节点秒级生效</td></tr><tr><td colspan="1" rowspan="1">CC防护</td><td colspan="1" rowspan="1">需单独购买，最多支持到100万QPS</td><td colspan="1" rowspan="1">不需单独购买，支持无上限的CC防护</td></tr><tr><td colspan="1" rowspan="1">转发规则</td><td colspan="1" rowspan="1">一个套餐只有50条规则(只支持50个端口)</td><td colspan="1" rowspan="1">转发规则无限制</td></tr><tr><td colspan="1" rowspan="1">支持业务</td><td colspan="1" rowspan="1">支持业务有限</td><td colspan="1" rowspan="1">支持 TCP、HTTP、HTTPS、H5等业务，非常灵活</td></tr><tr><td colspan="1" rowspan="1">业务带宽</td><td colspan="1" rowspan="1">最低100M</td><td colspan="1" rowspan="1">最低 200M</td></tr><tr><td colspan="1" rowspan="1">数据报表</td><td colspan="1" rowspan="1">游戏运营的数据不够丰富</td><td colspan="1" rowspan="1">多维度的游戏运营数据，如日活、在线时长、端分布、地域分布、玩家活跃度、留存度，受攻击大小、时间、类型等，全景数据统计</td></tr><tr><td colspan="1" rowspan="1">对HTTP/HTTPS支持</td><td colspan="1" rowspan="1">不支持 HTTP</td><td colspan="1" rowspan="1">完美支持HTTP/HTTPS</td></tr><tr><td colspan="1" rowspan="1">联合 CDN</td><td colspan="1" rowspan="1">不支持</td><td colspan="1" rowspan="1">支持和CDN联合，全应用防护，支持缓存等CDN功能，全业务加速</td></tr><tr><td colspan="1" rowspan="1">节点监控</td><td colspan="1" rowspan="1">未知</td><td colspan="1" rowspan="1">全方位节点监控能力，全方位监控节点状况，自动关联剥离不稳定节点</td></tr><tr><td colspan="1" rowspan="1">节点池分级</td><td colspan="1" rowspan="1">按用户信誉分级，信誉低用户分配节点池抗攻击能力有限</td><td colspan="1" rowspan="1">精细化的用户信誉模型，将风险用户隔离，高风险用户分配到的节点抗攻击能力强</td></tr><tr><td colspan="1" rowspan="1">SDK 初始化</td><td colspan="1" rowspan="1">需要去配置中心获取配置数据，存在单点风险；初始化时间长</td><td colspan="1" rowspan="1">基于动态令牌和延迟加载技术，无单点风险，初始化时间很短</td></tr><tr><td colspan="1" rowspan="1">终端风控</td><td colspan="1" rowspan="1">未知</td><td colspan="1" rowspan="1">自动检测模拟机、代理、VPN、抓包等风险，将风险设备自动隔离，保证正常用户不受影响</td></tr><tr><td colspan="1" rowspan="1">终端混淆</td><td colspan="1" rowspan="1">未知</td><td colspan="1" rowspan="1">发送虚假报文，混淆黑客，使之抓不到防护节点IP</td></tr><tr><td colspan="1" rowspan="1">防重打包</td><td colspan="1" rowspan="1">未知</td><td colspan="1" rowspan="1">仅允许合法APP接入</td></tr><tr><td colspan="1" rowspan="1">调度能力</td><td colspan="1" rowspan="1">中心化，调度被攻击风险大，存在调度单点故障</td><td colspan="1" rowspan="1">完全的去中心化，防护能力最強更稳定</td></tr><tr><td colspan="1" rowspan="1">调度回源</td><td colspan="1" rowspan="1">不支持回源</td><td colspan="1" rowspan="1">支持调度回源，对用户更友好</td></tr><tr><td colspan="1" rowspan="1">调度策略</td><td colspan="1" rowspan="1">通用的调度策略，不支持定制</td><td colspan="1" rowspan="1">灵活的调度策略，可根据用户需求做精细定制</td></tr><tr><td colspan="1" rowspan="1">接入成本</td><td colspan="1" rowspan="1">游戏APP需要做较大改造，成本较高</td><td colspan="1" rowspan="1">接口更少，接入改造较小，成本较低</td></tr><tr><td colspan="1" rowspan="1">攻击溯源</td><td colspan="1" rowspan="1">不提供</td><td colspan="1" rowspan="1">免费提供一次攻击溯源</td></tr><tr><td colspan="1" rowspan="1">成功案例</td><td colspan="1" rowspan="1">未知</td><td colspan="1" rowspan="1">正式上线一年多，已为多个棋牌游戏客户提供稳定防护；除抗D场景，在WAF、可信网络等方面有多次成功实施经验</td></tr><tr><td colspan="1" rowspan="1">售后服务</td><td colspan="1" rowspan="1">基本走工单，响应慢</td><td colspan="1" rowspan="1">提供7*24小时售后技术支持，专属安全专家第一时间响应</td></tr></table>

## 4.应用场景

## 4.1适用场景

一切 TCP 协议的原生应用，如原生游戏、电商、金融、物联网等原生APP。

## 4.2不适用场景

不适用于浏览器应用、H5应用、小程序，如需针对此类应用进行DDoS攻击防护，建议使用AntiDDoS(太极抗D)产品链中“高防IP”及安全加速（红网卫士）产品链中“AppWall”产品，进行贴合业务需求的专家定制防护策略。

## 5.用户案例

安全加速SDK产品在攻防对抗中不断打磨，产品越来越成熟，成功地为越来越多的应用保驾护航。

## 5.1西南某大型棋牌游戏

西南某大型棋牌游戏，接入前，遭受超大DDoS攻击，使用传统高防，防护成本高昂，防御效果差，CC攻击几乎无解。游戏域名解析服务被攻击导致玩家进不了游戏，玩家大量流失，损失惨重。

寻找多家友商均无法解决，接入云盾安全SDK后，成功抵御黑客长达一个月的DDoS和CC攻击，峰值分别达800Gbps和200万QPS以上，防御非常稳定。

黑客在多番攻击无效后最终放弃，游戏至今稳定运营。多维度的数据报表，帮助用户实现游戏精准运营。

结合云盾威胁情报，成功溯源到C2端，极大打击了黑客的嚣张气焰。

## 5.2某大型电商平台

某大型电商平台，有网站和APP应用，接入前遭受大量DDoS和CC攻击，传统安全厂商在防护CC攻击时，对APP造成严重误杀。因历史原因，APP中的API 都是http，很容易被抓包破解API接口，黑客针对API接口进行过多次攻击，客户设置多种安全防护策略（频率限制、黑白名单、客户端验证）效果都不好，对正常业务影响严重。

针对客户业务痛点，云盾为客户定制解决方案，将网站和APP分开防护。网站采用智能CC防护引擎完美防护，APP在接入安全加速SDK后，基于链路加密和数据校验，无需配置任何防护策略，即可对攻击完美防护，有力保障了客户业务的正常开展。同时安全SDK对通信数据进行端到端加密，让模拟用户行为的小流量攻击也能精确识别。

接入安全加速SDK后，APP能上报网络链路情况，通过上海云盾智能调度，始终将客户端调度到最佳节点。智能缓存和加速保证应用快速响应，显著增强了用户体验。

## 6.接入流程

1、获取AccessKey。集成安全加速SDK之前，首先需要在安全加速SDK管理控制台中添加新套餐，获得AccessKey。

2、添加端口转发规则，添加游戏端口和源服务器IP。

3、下载SDK并解压缩（目前暂不提供线上下载，需联系上海云盾技术人员提供）。

4、客户端集成SDK。

5、测试、上线。
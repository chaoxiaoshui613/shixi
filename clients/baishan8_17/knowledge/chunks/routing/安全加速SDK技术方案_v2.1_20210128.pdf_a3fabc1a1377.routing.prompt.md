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

Filename: 安全加速SDK技术方案 v2.1 20210128.pdf
Document title: 安全加速SDK技术方案 v2.1 20210128
Headings:
- 安全加速SDK防护方案
- 目录
- 1.安全加速SDK 简介
- 2.防护能力简介
- 2.1终端安全
- 2.1.1环境安全检测
- 2.1.2应用安全管控
- 2.1.3业务安全防护
- 2.1.4数据加密传输
- 2.1.5 可信访问
- 2.1.6 SDK安全加固
- 2.2 智能调度
- 2.3 云端管理平台
- 2.4 智能分析
- 2.4.1大数据分析
- 2.4.2攻击溯源
- 2.4.3运营报告
- 3.防护优势
- 3.1与传统高防服务相比
- 3.2与友商能力相比
- 4.应用场景
- 4.1适用场景
- 4.2不适用场景
- 5.用户案例

---BEGIN CONTENT SAMPLE---
[Page: 1]
# 安全加速SDK防护方案
上海云盾信息技术有限公司
日 期：2021年1月

[Page: 2]
## 目录
1.安全加速 SDK 简介 .. 
2.防护能力简介 ... 
2.1 终端安全 .. .. 
2.2 智能调度 . 4 
2.3云端管理平台 . 5 
2.4 智能分析 ... 5 
3.防护优势 ...... 
3.1 与传统高防服务相比. 
3.2与友商能力相比 .. . 
4.应用场景 ........ ... 
4.1 适用场景 . .. 11 
4.2不适用场景 . .. 
5.用户案例 .... .. 
5.1西南某大型棋牌游戏 .. . 12 
5.2某大型电商平台... .. 
6.接入流程 ... ..

[Page: 3]
## 1.安全加速SDK 简介
安全加速SDK是白山云盾集十年DDOS防护经验，以全新算法、大数据分析技术、海量分布式节点为基础，以智能防护和去中心化调度为特点，针对 APP应用推出的基于SDK流量接管和智能风控调度的下一代移动抗DDoS革命性产品，专业对抗大规模定向持续性DDoS攻击。基于身份访问，构建端、边、云一体化纵深安全加速，可解决PC客户端、移动、IOT新场景面临的各种安全问题。支持Android、iOS、Windows，通过集成安全SDK，APP将具备全方位的安全防护能力。
安全加速SDK打破了传统资源对抗式DDOS防御，将传统单一的硬件+硬件资源对抗转移到了多维度软件+弹性资源对抗。更加注重终端风险检测、风险隔离安全可信访问，全球1000+多云BGP分布式防护节点和自研调度系统，确保调度秒级生效，极大提升APP全网访问体验。DDOS兜底防护，具备极高性价比，且无任何漏防、误防，同时攻击事件关联将大大提升溯源的成功率，从根本上解决了攻防不对等的问题。

[Page: 3]
## 2.防护能力简介
传统防护主要依靠海量带宽堆积硬性抵御DDOS攻击，存在严重攻防资源不对等问题；依赖DNS进行域名解析和调度，节点调度生效时间缓慢，缓存机制引起域名解析异常；高防节点资源有限，应对大规模攻击时防护不稳定，存在误防、漏防现象，严重影响正常业务；按流量收取防护费用，价格高昂。
和传统防护不同，安全加速SDK不再单纯依靠高防IP死扛的方式抗DDoS攻击，而是通过智能调度系统为每个终端提供不同服务节点，防护节点是海量的，每个用户分配到的防护资源都不同且相对固定，黑客无法获知其他用户分配到的IP情况，即使黑客发起攻击其影响也局限在极少量P，不影响其他用户访问。并且因为每个终端分配的 IP 是确定的，如果被分配到IP 遭受了攻击，通过事件关联技术，系统可以快速定位攻击端及时隔离风险用户，极大提升了溯源能力。
整个防护体系包含四大模块，分别是SDK、融合边缘平台、智能分析及云端管理平台。

[Page: 4]
## 2.1.1环境安全检测
安全加速SDK是专门为原生APP应用开发的集防护加速为一体的安全产品，在使用时用户需要在自身APP 中嵌入AntiDDoS-SDK，SDK 全面覆盖iOS、Android、Windows。通过SDK可以精准识别每个终端当前运行环境风险（虚拟机、模拟器运行、加速器、系统root/越狱、修改器、多开运行、调试/注入/Hook/DUMP），网络环境信息（代理、4G/WIFI、链路质量、网络线路、网络延迟)。通过设备信誉模型智能评估设备风险等级，为智能调度、身份可信识别提供多维度参考数据，同时辅以智能入侵检测引擎，标记检测到的风险设备，结合精准访问控制可精准拦截识别出的可疑设备。

[Page: 4]
## 2.1.2应用安全管控
AntiDDoS-SDK可对应用自身风险进行检测，通过APP签名技术，对APP应用的每个文件分配唯一识别指纹，替换任何一个文件将导致应用无法运行，可有效识别应用风险，防止应用被广告病毒植入、二次打包、功能屏蔽、仿冒钓鱼等恶意破解。基于SASE架构，隐藏业务真实主机，黑客无法在互联网上发起扫描和定向入侵。

[Page: 4]
## 2.1.3业务安全防护
随着移动互联网的发展APP应用范围越来越广，其面临的业务安全威胁也日益严峻，安全加速SDK基于SASE架构，天生具备WAF和业务安全防护能力。依托设备风险识别和可信访问，杜绝一切未经认证的流量，可高效解决恶意注册、撞库、暴力破解、针对APP的大流量CC攻击、短信/验证码接口被刷、机器批量投票、灌水/恶意评论、渠道刷量作弊等业务问题。

[Page: 5]
## 2.1.4数据加密传输
APP在集成AntiDDoS-SDK后，终端在启用APP应用时，全部业务数据在发送前会通过自研加密算法对数据进行加密处理，每个终端均分配唯一秘钥，当数据传输至分布式节点后由节点进行数据解密及校验。未通过校验的连接会被丢弃，并且此次连接会被记录为非法连接并进入全局恶意IP信誉库，通过校验的数据会被转发至业务服务器。加密数据在网络中进行传播时可防止数据遭受监听、嗅探，黑客无法抓包获取域名、URL、API等业务相关内容数据，无法做任何伪造和重放攻击请求。即使通过破解应用包获取URL也无法直接访问，可有效防护系统漏洞、恶意爬虫、薅羊毛等业务场景。

[Page: 5]
## 2.1.5 可信访问
针对CC攻击，目前已有CC防护方案不论是针对比较规范的应用层协议（http、https、ws、wss、TCP）还是针对私有不常见的协议，常见防护模式基本上是通过限制单 IP 的总连接数和连接建立频率，或者通过数据报文的一些特征来配置防护策略，这种模式不仅存在大量的误防和漏防，还要根据攻击特征动态调整防护策略，对安全运维能力要求高，防护能力不理想。

[... middle omitted ...]

参数为售后服务；某云厂商为基本走工单，响应慢；安全加速 SDK为提供7*24小时售后技术支持，专属安全专家第一时间响应。

[Page: 13]
## 4.1适用场景
一切 TCP 协议的原生应用，如原生游戏、电商、金融、物联网等原生APP。

[Page: 13]
## 4.2不适用场景
不适用于浏览器应用、H5应用、小程序，如需针对此类应用进行DDoS攻击防护，建议使用AntiDDoS(太极抗D)产品链中“高防IP”及安全加速（红网卫士）产品链中“AppWall”产品，进行贴合业务需求的专家定制防护策略。

[Page: 14]
## 5.用户案例
安全加速SDK产品在攻防对抗中不断打磨，产品越来越成熟，成功地为越来越多的应用保驾护航。

[Page: 14]
## 5.1西南某大型棋牌游戏
西南某大型棋牌游戏，接入前，遭受超大DDoS攻击，使用传统高防，防护成本高昂，防御效果差，CC攻击几乎无解。游戏域名解析服务被攻击导致玩家进不了游戏，玩家大量流失，损失惨重。
寻找多家友商均无法解决，接入云盾安全SDK后，成功抵御黑客长达一个月的DDoS和CC攻击，峰值分别达800Gbps和200万QPS以上，防御非常稳定。
黑客在多番攻击无效后最终放弃，游戏至今稳定运营。多维度的数据报表，帮助用户实现游戏精准运营。
结合云盾威胁情报，成功溯源到C2端，极大打击了黑客的嚣张气焰。

[Page: 14]
## 5.2某大型电商平台
某大型电商平台，有网站和APP应用，接入前遭受大量DDoS和CC攻击，传统安全厂商在防护CC攻击时，对APP造成严重误杀。因历史原因，APP中的API 都是http，很容易被抓包破解API接口，黑客针对API接口进行过多次攻击，客户设置多种安全防护策略（频率限制、黑白名单、客户端验证）效果都不好，对正常业务影响严重。
针对客户业务痛点，云盾为客户定制解决方案，将网站和APP分开防护。网站采用智能CC防护引擎完美防护，APP在接入安全加速SDK后，基于链路加密和数据校验，无需配置任何防护策略，即可对攻击完美防护，有力保障了客户业务的正常开展。同时安全SDK对通信数据进行端到端加密，让模拟用户行为的小流量攻击也能精确识别。
接入安全加速SDK后，APP能上报网络链路情况，通过上海云盾智能调度，始终将客户端调度到最佳节点。智能缓存和加速保证应用快速响应，显著增强了用户体验。

[Page: 15]
## 6.接入流程
1、获取AccessKey。集成安全加速SDK之前，首先需要在安全加速SDK管理控制台中添加新套餐，获得AccessKey。
2、添加端口转发规则，添加游戏端口和源服务器IP。
3、下载SDK并解压缩（目前暂不提供线上下载，需联系上海云盾技术人员提供）。
4、客户端集成SDK。
5、测试、上线。
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
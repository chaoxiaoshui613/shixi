# XX公司XX系统渗透测试报告

<table><tr><td rowspan=1 colspan=1>文件类型</td><td rowspan=1 colspan=1>项目文档</td><td rowspan=1 colspan=1>密级</td><td rowspan=1 colspan=1>1商业秘密</td></tr><tr><td rowspan=1 colspan=1>编制人</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>版本  </td><td rowspan=1 colspan=1>V1.0</td></tr><tr><td rowspan=1 colspan=1>批准人</td><td rowspan=1 colspan=1>涂子荣</td><td rowspan=1 colspan=1>批准日期</td><td rowspan=1 colspan=1>2023年03月15日</td></tr></table>

贵州白山云科技有限公司2023 年 xx 月 xx 日

## 版权说明

本文中出现的任何文字叙述、文档格式、插图、图片、方法、过程等内容，除另有特别注明，版权均为XX 公司和白山云所有，受到有关产权及版权法保护。任何个人、机构未经XX 公司和白山云的书面授权许可，不得以任何方式复制或引用本文的任何片段。

本文件包含了来自白山云科技的可靠、权威的信息，以及被检测单位信息系统的敏感信息，接受这份文件表示同意未经白山云书面请求和书面认可，不得复制，泄露或散布这份文件。如果你不是有意接受者，请注意对这份文件内容的任何形式的泄露、复制或散布都是被禁止的。

## 目录

1.渗透测试申明 ..  
1.1 保密申明 .  
1.2 报告局限性  
2.渗透测试概述 ..  
2.1 摘要 .  
2.2 测试目的 5  
2.3 测试信息 5  
2.4 渗透测试人员 5  
2.5 参考标准 . 6  
2.6 渗透测试方式 . C  
2.7 渗透测试的必要性 . 6  
3.渗透测试步骤 ...  
3.1 渗透测试工具 7  
3.2 渗透测试流程  
3.3 渗透测试方法 . 8  
3.3.1 前期交互 . .8  
3.3.2 信息收集  
3.3.3 漏洞分析 . .8  
3.3.4 漏洞利用 .8  
3.3.5 报告输出 .8  
4.漏洞详情 ...... 9  
4.1XXXXX 官网 9  
（一）任意目录遍历. .9  
4.2XXXXX 系统 . 10  
（二）平行越权漏洞 .10  
5.综合分析 .... . 11  
5.1 整体安全建议 . 12  
6.致谢 ........ . 13  
附录.漏洞等级说明 .. 13

## 1.渗透测试申明

## 1.1 保密申明

本报告由白山云科技编写，文档内容包含了xxx 渗透测试项目相关的秘密信息。查阅本报告表示阅读者同意对其内容保密，未经甲方或白山云科技书面授权，不得复制、泄露或散布此报告的全部或部分内容。

## 1.2 报告局限性

本次针对 xxx 官网 xx 端的渗透测试工作是自2023年xx月xx日正式启动，于xx 月xx日完成。渗透测试是针对当前已知安全漏洞进行的测试，测试结果主要以测试过程中收集的资料为依据，测试结果具有一定时效性，随着时间的推移，技术的更新，应用系统的修改或升级，此报告测试结果将逐渐失去参考性。

## 2.渗透测试概述

## 2.1 摘要

本次针对 xxx官网xx端进行渗透测试，白山云科技渗透测试小组于xxxx年xx月xx 日-xxxx年xx 月xx日，对 XX 系统进行了渗透测试工作，发现安全漏洞共计xxx个，高风险漏洞x个，中风险漏洞x个，低风险漏洞x个。

<table><tr><td colspan="1" rowspan="1">测试对象</td><td colspan="1" rowspan="1">问题等级</td><td colspan="1" rowspan="1">种类</td><td colspan="1" rowspan="1">数量</td><td colspan="1" rowspan="1">安全问题名称</td></tr><tr><td colspan="1" rowspan="4">XX系统</td><td colspan="1" rowspan="1">严重问题</td><td colspan="1" rowspan="1">1种</td><td colspan="1" rowspan="1">1个</td><td colspan="1" rowspan="1">SQL 注入</td></tr><tr><td colspan="1" rowspan="2">中等问题</td><td colspan="1" rowspan="1">1种</td><td colspan="1" rowspan="1">1个</td><td colspan="1" rowspan="1">反射型跨站腳本攻击</td></tr><tr><td colspan="1" rowspan="1">1种</td><td colspan="1" rowspan="1">1个</td><td colspan="1" rowspan="1">暴力破解</td></tr><tr><td colspan="1" rowspan="1">轻度问题</td><td colspan="1" rowspan="1">1种</td><td colspan="1" rowspan="1">1个</td><td colspan="1" rowspan="1">明文传输</td></tr><tr><td colspan="1" rowspan="1"></td><td colspan="1" rowspan="1">风险提示</td><td colspan="1" rowspan="1">1种</td><td colspan="1" rowspan="1">1个</td><td colspan="1" rowspan="1">绝对路径泄漏</td></tr></table>

## 2.2 测试目的

渗透测试是由安全专家模拟黑客攻击行为，在远端或本地对应用系统实施的一种非破坏性入侵测试。渗透测试可以发现逻辑性更强、更深层次的安全隐患，并直观反映漏洞的潜在危害，为制定相应的安全措施与解决方案提供实际的依据。

## 2.3 测试信息

本次渗透测试服务范围如下：

<table><tr><td rowspan=1 colspan=1>编号</td><td rowspan=1 colspan=1>应用系统名称</td><td rowspan=1 colspan=1>应用系统URL</td><td rowspan=1 colspan=1>应用系统运行环境</td></tr><tr><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>生产II测试</td></tr></table>

本次渗透测试方式（甲方提供）：

<table><tr><td rowspan=1 colspan=1>测试账号权限</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>测试类型:</td><td rowspan=1 colspan=1>灰盒ll黑盒</td></tr><tr><td rowspan=1 colspan=1>测试途径：</td><td rowspan=1 colspan=1>现场Il远程</td><td rowspan=1 colspan=1>已有防御：</td><td rowspan=1 colspan=1>无llwaf</td></tr></table>

## 2.4 渗透测试人员

<table><tr><td rowspan=1 colspan=1>各阶段负责人</td><td rowspan=1 colspan=1>姓名</td><td rowspan=1 colspan=1>人员部门/厂商</td><td rowspan=1 colspan=1>各阶段负责人职责</td></tr><tr><td rowspan=1 colspan=1>渗透测试人</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>白山云</td><td rowspan=1 colspan=1>渗透测试</td></tr><tr><td rowspan=1 colspan=1>渗透测试人</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>白山云</td><td rowspan=1 colspan=1>渗透测试</td></tr><tr><td rowspan=1 colspan=1>报告编写人</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>白山云</td><td rowspan=1 colspan=1>渗透测试报告撰写</td></tr><tr><td rowspan=1 colspan=1>报告审核人</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>白山云</td><td rowspan=1 colspan=1>渗透测试报告审核</td></tr></table>

## 2.5 参考标准

 OWASP Testing Guide

 OWASP OWASP\_Top\_10\_2010\_Chinese\_V1.0

 OWASP OWASP\_Top\_10\_2013-Chinese-V1.2

 OWASP OWASP\_Top\_10\_2017\_RC1\_V1.0

 GB/T 19716-2005 信息技术-信息安全管理实用规则

 GB/T 18336-2001 信息技术-安全技术-信息技术安全性评估准则

 GB/T17859-1999 计算机信息系统安全保护等级划分准则

 GB/T 20984-2007 信息安全技术 信息安全风险评估规范

 Penetration Testing Execution Standard

 Common Vulnerability Scoring System Version 3.0

 ISO/IEC 27001:2005 信息技术-安全技术-信息系统规范与使用指南

 ISO/IEC 13335-1: 2004 信息技术-安全技术-信息技术安全管理指南

 ISO/IEC 13335-1: 2004 信息技术-安全技术-信息技术安全管理指南

## 2.6 渗透测试方式

渗透测试主要依据白山云科技安全服务专家已经掌握的安全漏洞和安全检测工具，采用工具扫描与手工验证的方式。模拟黑客的攻击方法在客户的授权和监督下对客户的系统和网络进行非破坏性质的攻击性测试。

## 2.7 渗透测试的必要性

渗透测试利用网络安全扫描器、专用安全测试工具和富有经验的安全工程师的人工经验对授权测试环境中的核心服务器及重要的网络设备，包括服务器、防火墙等进行非破坏性质的模拟黑客攻击，目的是侵入系统并获取机密信息并将入侵的过程和细节产生报告给用户。

渗透测试和工具扫描可以很好的互相补充。工具扫描具有很好的效率和速度，但是存在一定的误报率和漏报率，并且不能发现高层次、复杂、并且相互关联的安全问题；渗透测试需要投入的人力资源较大、对测试者的专业技能要求很高（渗透测试报告的价值直接依赖于测试者的专业技能），但是非常准确，可以发现逻辑性更强、更深层次的弱点。

## 3.渗透测试步骤

## 3.1 渗透测试工具

<table><tr><td rowspan=1 colspan=1>工具类型</td><td rowspan=1 colspan=1>测试工具名称</td></tr><tr><td rowspan=1 colspan=1>信息收集工具</td><td rowspan=1 colspan=1>搜索引擎：Google、百度等        DNS 工具：DNSmap</td></tr><tr><td rowspan=1 colspan=1>漏洞扫描工具</td><td rowspan=1 colspan=1>Burpsuite、Nmap等</td></tr><tr><td rowspan=1 colspan=1>口令猜测工具</td><td rowspan=1 colspan=1>Hydra,超级口令检测等</td></tr><tr><td rowspan=1 colspan=1>脚本测试工具</td><td rowspan=1 colspan=1>JbroFuzz 等</td></tr><tr><td rowspan=1 colspan=1>端口扫描工具</td><td rowspan=1 colspan=1>Nmap，Zenmap等</td></tr><tr><td rowspan=1 colspan=1>白山渗透工具</td><td rowspan=1 colspan=1>白山自研渗透、漏洞挖掘工具等</td></tr></table>

## 3.2 渗透测试流程

前期交互

信息收集

漏洞分析

漏洞利用

报告输出

信息的收集和分析伴随着每一个渗透测试步骤，每一个步骤又有三个组成部分：操作、响应和结果分析。

## 3.3 渗透测试方法

## 3.3.1 前期交互

沟通确认渗透测试的范围、目标、限制条件以及服务合同细节。该阶段通常涉及收集客户需求、准备测试计划、签订授权书、定义测试范围和边界、定义业务目标、项目管理与规划等活动。

## 3.3.2 信息收集

利用各种信息来源与搜集技术方法，获取测试对象的基础信息和对外暴露的敏感信息，已有的系统和服务配置、安全措施等。信息收集来源主要包括各种威胁情报数据库、Github 类代码托管平台、Google/Baidu等高级搜索技术，社会工程学、扫描探测等。

## 3.3.3 漏洞分析

利用前一阶段收集到的信息挖掘可能存在的漏洞，搜索暴露的服务或API、应用程序、端口等可能存在的配置或代码型漏洞。

## 3.3.4 漏洞利用

在验证漏洞存在后，尝试绕过已有的安全措施来建立对系统或资源的访问深入利用发现的漏洞对目标进行攻击。包括获取服务器敏感信息、获取服务器权限、权限提升、横向渗透等。

## 3.3.5 报告输出

渗透测试小组根据测试的结果编写渗透测试报告。

## 4.漏洞详情

## 4.1xxxxx 官网

<table><tr><td rowspan=1 colspan=5>（一）任意目录遍历</td></tr><tr><td rowspan=1 colspan=1>威胁等级</td><td rowspan=1 colspan=4>高危</td></tr><tr><td rowspan=1 colspan=1>漏洞描述</td><td rowspan=1 colspan=4>通过访问 http://xxxxx/#/的子域名 xxx 找到了/file/目录</td></tr><tr><td rowspan=1 colspan=1>URL</td><td rowspan=1 colspan=4>http://xxxxxxxxx/file/</td></tr><tr><td rowspan=1 colspan=1>Payload</td><td rowspan=1 colspan=4>file/</td></tr><tr><td rowspan=18 colspan=1>详情</td><td rowspan=1 colspan=4>Index of /file/</td></tr><tr><td rowspan=1 colspan=4>2018/                                     30-Mar-2022 11:1820180919/                                  30-Mar-2022 11:1720180928/                                  30-Mar-2022 11:1720181011/                                  30-Mar-2022 11:1720181210/                                 30-Mar-2022 11:172019/                                    30-Mar-2022 11:1820190306/                                  30-Mar-2022 11:1720190416/                                  30-Mar-2022 11:17</td><td rowspan=17 colspan=1></td></tr><tr><td rowspan=2 colspan=1></td><td></td><td></td></tr><tr><td rowspan=1 colspan=3>20190418/                                 30-Mar-2022 11:1720190827/                                  30-Mar-2022 11:1720191016/                                  30-Mar-2022 11:17</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3>20191024/20191218/                                 30-Mar-2022 11:17</td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3>20191225/                                 30-Mar-2022 11:172020/                                     30-Mar-2022 11:19</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3>20200727/                                  30-Mar-2022 11:1720200729/                                  30-Mar-2022 11:17</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=3>20200731/                                  30-Mar-2022 11:1720200807/                                 30-Mar-2022 11:17</td></tr><tr><td rowspan=1 colspan=1></td><td></td><td></td></tr><tr><td></td><td></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>30-Mar-2022 11:18</td></tr><tr><td rowspan=2 colspan=1>2</td><td rowspan=2 colspan=1>0200987/</td><td rowspan=2 colspan=1></td></tr><tr><td rowspan=1 colspan=1>30-Mar-2022 11:1830-Mar-2022 11:2030-Mar-2022 11:18</td></tr><tr><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>0200909/20200910/</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>30-Mar-2022 11:1830-Mar-2022 11:18</td></tr><tr><td rowspan=2 colspan=1>22</td><td rowspan=1 colspan=1>20200911/0200914/</td><td rowspan=4 colspan=2>30-Mar-2022 11:1730-Mar-2022 11:1930-Mar-2022 11:1730-Mar-2022 11:1830-Mar-2022 11:1730-Mar-2022 11:1730-Mar-2022 11:1930-Mar-2022 11:21</td></tr><tr><td rowspan=1 colspan=1>20200915/0200917/</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>20200918/20200921/</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>20200922/20200923/</td></tr><tr><td rowspan=1 colspan=4>20200925/                                 30-Mar-2022 11:1820200927/                                  30-Mar-2022 11:1720200928/                                  30-Mar-2022 11:17202009291                                  30-Mar-2022 11:17</td></tr></table>

<table><tr><td rowspan="3"></td><td colspan="2"></td></tr><tr><td></td><td><img src="images/c2395ecd9462649a8332e3cc8ba2e07ffbad5333065981dfcc2029722676b353.jpg"/></td></tr><tr><td colspan="3">可以通过文件系统遍历访问敏感信息</td></tr><tr><td>修复建议</td><td colspan="3">对所有输入参数进行严格的验证和过滤，包括路径参数和文件名 参数。应该只允许合法的文件名和路径字符，并且限制文件路径的范 围。</td></tr></table>

## 4.2xxxxx 系统

<table><tr><td rowspan=1 colspan=2>1             二）平行越权漏洞</td></tr><tr><td rowspan=1 colspan=1>威胁等级</td><td rowspan=1 colspan=1>高危</td></tr><tr><td rowspan=1 colspan=1>漏洞描述</td><td rowspan=1 colspan=1>通过更改参数ID即可越权访问其他用户下的客户信息。</td></tr><tr><td rowspan=1 colspan=1>7URL</td><td rowspan=1 colspan=1>http:/xxxxxxxxxxxxx=xxxxType=personal(测试系统）</td></tr></table>

![](images/8a1f04e3848526a3f9d97cb1b02b65e2d31be481aa0fb42f5bee113e95d2896a.jpg)

## 5.综合分析

在测试过程中，通过对网站、应用的信息收集，风险分析和漏洞利用，发现xxxxx 系统目前的应用和管理存在着一些风险，对于发现的具体问题，已经在前面的相应章节进行了详细的描述，并针对具体问题提出了建议。

## 5.1 整体安全建议

## （1）加强访问控制

创建强密码、限制认证时间和尝试登陆次数。

## （2）保持web 更新

确保你的 web 应用打了最新补丁，并时常更新。保持更新主要是为了减小基于脚本的SQLi 和 XSS 攻击所造成的伤害。

## （3）安装web 应用防火墙WAF

WAF检查web流量，从而找出可疑活动、封锁非法流量（垃圾邮件发送者、恶

## （4）数据备份

按月或周对整个网站的数据进行备案。根据数据存储容量、更新频率以及日常网站流量来制定备份计划。你可以将网站数据手动备份到一部单独本地计算机或云上。也可以使用自动备份工具。

## （5）使用 SSL

安全套接层（SSL）安全协议利用加密来确保 web 浏览器和服务器之间的通讯安全，将 http 网站转换成https网站。

## （6）渗透测试

可以聘请白帽子，他们能在黑客利用漏洞前便发现漏洞。这是保证网站安全的必要做法，每年至少进行一次。

## （7）使用CDN 加速

使用 CDN加速可以使用户通过最近的节点访问网站内容，从而提升网站的相应速度，之所以在这里提及 CDN 加速，是因为通过 CDN 加速可以隐藏服务器的真实 IP，从一定程度上可以规避DDOS 攻击。

安全问题日新月异，业务在发展，网络在变化，技术在变化，人员在变化，攻击手段也在不断变化。网络安全没有“一招鲜”的方式，需要在日常工作中，不断积累不断创新，不断适应变化，持续地构建自身的安全能力，才能面对随时

可能威胁系统的各种攻击，必须立足根本、打好基础，加强安全建设和优化安全运营过程，并针对各种攻击事件采取重点防护才是根本。

## 6.致谢

在本次远程渗透测试过程中，白山云科技感谢XX公司相关人员和在渗透测试过程中进行沟通、协调的相关部门和人员的大力配合，使得我们的工作能够顺利完成。

## 附录.漏洞等级说明

<table><tr><td rowspan=1 colspan=2>安全风险状况说明</td></tr><tr><td rowspan=1 colspan=1>低危漏洞</td><td rowspan=1 colspan=1>安全漏洞一旦被利用，可能泄漏一些系统信息或有价值的信息，导致攻击者能够利用这些信息进行深入的攻击和探测，以获取大的权限和更多的信息</td></tr><tr><td rowspan=1 colspan=1>中危漏洞</td><td rowspan=1 colspan=1>安全漏洞一旦被利用，将直接导致攻击者获得一般的应用系统访问权限或敏感信息，或者能通过该漏洞进一步获取超级用户权限和机密信     M息。</td></tr><tr><td rowspan=1 colspan=1>高危漏洞</td><td rowspan=1 colspan=1>安全漏洞一旦被利用，将直接导致攻击者获得部分应用系统权限或重要敏感信息或较大经济损失。</td></tr></table>
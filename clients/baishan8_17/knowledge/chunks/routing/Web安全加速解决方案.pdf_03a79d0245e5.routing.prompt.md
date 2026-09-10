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

Filename: Web安全加速解决方案.pdf
Document title: Web安全加速解决方案
Headings:
- 白山云盾Web安全加速
- 关于白山云
- 全球布局的分支与员工
- 14地办公
- 白山云八年历程
- 2019-2022
- 2023-2026
- 科研合作
- 参与行业机构、协会工作
- 推动行业标准制定
- 合规资质
- 屡获权威认证
- Web安全加速整体介绍
- 功能：
- 场景：
- 价值：
- 业务安全防护
- 内容防盗链
- 区域屏蔽
- 源站保护
- CC防护
- IP行为分析
- 访客鉴权
- Bot行为管理

---BEGIN CONTENT SAMPLE---
[Page: 1]
## 白山云盾Web安全加速
全球互联|迅捷响应|安全可靠|敏捷创新
2024年12月
目录 TENTS 
白山云概况 
Web安全加速产品篇 
Web安全加速实践篇 
Web安全加速案例篇
白山云概况

[Page: 4]
## 关于白山云
白山云成立于2015年，作为创新的独立边缘云服务提供商，员工人数500+，技术人员占比65.8%，全球提供14地办公：贵阳(总部)、北京、厦门、上海、深圳、广州、成都、香港、迪拜、西雅图、新加坡、洛杉矶、伦敦、吉隆坡。
白山边缘云平台依托全球异构资源调度、全球高性能网络、边缘云原生技术和边缘安全技术四大核心技术，构建全球网络、安全、算力三位一体的边缘云平台。为企业提供全球网络基础设施服务、边缘算网一体化服务、内容和应用分发服务、网络安全服务、数字化转型API治理与安全服务。
目前，我们已建立了遍布全球的边缘网络，超过1700个边缘节点，储备带宽80T+，海外防御能力4.5T+，遍布海内外城市300+，每日处理全球请求数6000亿+，已覆盖政府以及能源、交通、金融、制造、医疗、地产、互联网、电商、游戏等众多行业，为1000+家企业客户提供安全可靠的高性能服务。

[Page: 5]
## 全球布局的分支与员工
500+
复合型创新人才
65.8%
技术人员占比

[Page: 5]
## 14地办公
贵阳（总部）、北京、厦门、上海、淮南、深圳、广州、香港
迪拜、西雅图、新加坡、洛杉矶、伦敦、吉隆坡

[Page: 6]
## 白山云八年历程
2015-2018
初创期CDN切入构建基础网络资源
抓住移动互联网及短视频行业红利切入头部 KA客户
• 通过CDN形成云资源的全国性布局
• 持续技术创新领跑行业
年收入突破 10亿元

[Page: 6]
## 2019-2022
发力安全，布局IoT产品矩阵化布局
云资源全球化扩张，重点覆盖东南亚
全资收购云盾安全，形成完整安全产品线
国家能源等IoT领域落地，形成完善垂直行业解决方案
年收入突破 20亿元

[Page: 6]
## 2023-2026
边缘云安全战略全面升级
• 一体化智能云安全平台正式发布
云资源全球化布局，拓展南美、中东、非洲、俄罗斯形成完整的全球化覆盖
• 大型政企行业及战略行业客户销售规模化增长
• 深入行业，工业互联网等领域形成突破
• 年目标收入突破 40亿元
• 安全+算力 9亿元
800
450
800+
87
已提交专利申请
450+
已获得专利
计算机软件
著作权
• 2017年，被认定为国家高新技术企业
• 2023年，入选国家知识产权优势企业
• 2024年，入选“民营企业发明专利500家”名单

[Page: 7]
## 参与行业机构、协会工作
亚洲视频行业协会
公共大数据国家重点实验室

[Page: 7]
## 推动行业标准制定
• 信通院-《边缘云Serverless容器平台技术能力要求》 | 《边缘函数应用场景与业务需求》 |《可信开源合规能力要求》 | 《专有云综合能力技术要求 》
• 中国通信标准化协会 -《算网融合产业运营管理体系研究报告》｜《SD-WAN 2.0技术与产业发展》
信通院、中国通信标准化协会-《SASE技术与应用场景白皮书》
• 中国产业互联网发展联盟-《零信任实战白皮书》 | 《零信任系统接口应用白皮书》 | 《零信任系统技术规范》 | 《零信任系统接口技术要求》
《零信任系统服务接口规范用户认证接口》

[Page: 8]
## 合规资质
• 国家信息安全等级保护三级认证
• CS2 信息系统建设和服务能力评估体系
• ISO 27001 信息安全管理体系认证
• ISO 27017云服务信息安全控制实施指引
• ISO 27701 隐私信息管理体系认证
• ISO 20000 IT服务管理体系认证
• ISO 22301 业务连续性管理体系认证
• ISO 9001 质量管理体系认证
• ISO 27018个人可识别(PII)信息安全管理体系认证
• ISO 37301 合规管理体系认证
• ISO 14001 环境管理体系认证
• 华为、麒麟软件、南大通用数据库、人大金仓、达梦数据、openEuler等兼容性认证

[Page: 9]
## 屡获权威认证
• 2024年，再度上榜 “中国互联网综合实力前百家企业”
• 入选 Gartner 《2024边缘分发平台市场指南》
• IDC 《中国边缘云市场跟踪研究，2023H2》显示，白山云市场占有率位居中国边缘公有云市场独立边缘云服务商第2
• IDC 《中国安全访问服务边缘（SASE）技术评估，2024》显示，白山云SASE在所有维度均超行业平均水平，其中网络、场景化、服务支撑能力获满分
• 2023，第四届 贵州省省长质量奖 提名奖
• 零信任产品获评信通院“可信云2021-2022年度技术最佳实践”奖
SD-WAN方案入选信通院 “2021年度SD-WAN优秀评选”方案奖
• 2021年，荣获信通院可信云 SASE成熟度（首批）先进级 认证
• 2019年起，连续6年获得工信部可信云 CDN AAA级 最高级别认证
• 2018年起，连续4年进入 Gartner 全球CDN服务市场指南报告
• 2018年起，连续3年获评 德勤 “亚太高科技高成长500强”
Web安全加速产品篇

[Page: 12]
## Web安全加速整体介绍
产品介绍：专注保护网站/APP/API等Web业务免遭Web攻击、漏洞利用、系统入侵、篡改、后门和DDoS攻击等威胁的安全防护产品。通过将流量引至边缘节点进行威胁检测和处置以保障源站的安全性和可用性。

[... middle omitted ...]

银联商务是国内领先的支付机构，累计服务包括大中型、知名企业在内的各类商户数量超过1,800万家，累计铺设终端超过2,900万台，实体服务网络覆盖中国大陆所有地级以上城市及港澳地区，并拓展至96%的县域，横跨零售批发、生活服务、金融地产、文旅教育、交通出行、医疗健康、政务公缴等多个行业。
2021年4月，白山基于自身充足的高防资源储备、优秀的调度算法、高效的回源优化以及定制平台级异构方案连续第四年中标了银联商务总公司互联网DDOS云防护综合接入服务采购项目。
相关产品：WAF、DDoS防护、全站加速、回源优化、定制化监控系统、平台级异构方案

[Page: 25]
## 关键实施成果
独享资源套餐
12组
涉及域名
500+
非标端口转发
450+
日均处理请求
1.3亿次
首页
新闻
产品
解决方案
关于我们
000 
01010
数据安全管理给敏感数据多上一把锁，对信息安全多上一份心
上海久事公共交通集团有限公司(原巴士公交集团)是一家国有独资专业从事城市公交客运的大型骨干企业，公司下辖5家区域性公交营运企业。一直以来，公交都在全面加强网站安全保护⼯作，加强网站安全监测、测评和检查，查找网站安全风险和技术隐患并及时整改，提高网站抵御攻击破坏的能力。
2022年10月，白山基于统一边缘云安全平台中标久事公交信息系统网络安全服务采购项目，在隐藏久事公交源站的同时，为HTTP、HTTPS、TCP等业务系统提供云防和态势感知安全防护，显著提高久事公交各业务系统的整体安全建设水平。
相关产品： WAF、DDoS防护、态势感知、重保驻场、应急演练、7\*24小时专家服务、运营可视化
关键实施成果
业务系统接入
50+
Ipv6规模化部署
0改造
在线高可用
99.9%
年度攻防演练
2次
上海久事公共交通集团有限公司SHANGHAI JIUSHI PUBLIC TRANSPORTATION GROUP CO.,LTD
新闻中心
乘客服务
乘客呼声
公交文化
招聘信息
安全为起点，服务无终点
All in one产品设计理念，丰富产品矩阵，简单易用且支持多租户下高性能、高可用、高扩展性
汇聚应用、网络、端点、大数据、AI、云原生、虚拟化等全栈人才，并形成统一管理矩阵
基础资源
专家服务
行业经验
核心产品
组织人才
1700+边缘节点，提供全球访问一致性的用户体验
提供7\*24小时专家运营服务，重大活动原厂驻场服务，以及深度定制开发能力
超1000+客户成功服务经验，聚焦三大领域，覆盖全行业

[Page: 29]
## 打造更高速、更安全、更经济的数字体验
A 白山云科技BAISHANCLOUD
白山云科技有限公司
Copyright © 2015-2024 Baishan. All rights reserved.
---END CONTENT SAMPLE---

Classify this document and return the required JSON.
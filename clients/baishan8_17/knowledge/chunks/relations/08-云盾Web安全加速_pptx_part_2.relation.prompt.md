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

Document: 08-云盾Web安全加速.pptx [part 2]

Known glossary terms (extract relations ONLY between these):
  - 上海云盾信息技术有限公司 — [product] aliases=YUNDUN,云盾,白山云盾 上海云盾信息技术有限公司的品牌名称，提供云安全服务。
  - 纵深安全加速 — [concept] YUNDUN的产品理念，融合安全与加速。
  - 抗DDoS服务 — [concept] 抵御分布式拒绝服务攻击的服务。
  - 公安部 — [concept] 中国的公安部门，负责网络安全等事务。
  - 世界互联网大会 — [concept] 国际性互联网大会，YUNDUN参与其网络安保。
  - G20峰会 — [concept] 二十国集团峰会，YUNDUN参与其网络安保。
  - 进口博览会 — [concept] 中国国际进口博览会，YUNDUN参与其网络安保。
  - YUNDUNV6.0 — [product] YUNDUN云平台的版本号。
  - YUNDUNV4.0 — [product] YUNDUN云平台的版本号。
  - 太极抗D — [product] YUNDUN发布的新一代云抗D产品。
  - 网站云安全防御产品销售许可证 — [concept] 销售网站云安全防御产品的许可证。
  - YUNDUNV2.0 — [product] YUNDUN云平台的版本号。
  - YUNDUNV5.0 — [product] YUNDUN云平台的版本号。
  - 高新技术企业认证 — [concept] 对高新技术企业的认证。
  - 增值电信业务经营许可证 — [concept] 经营增值电信业务所需的许可证
  - 信息系统安全等级保护三级认证 — [concept] 中国信息安全等级保护三级认证。
  - YUNDUNV3.0 — [product] YUNDUN云平台的版本号。
  - 红网卫士 — [product] YUNDUN发布的新一代云WAF产品。
  - 信息安全技术网站云安全防御产品安全检测条件 — [concept] YUNDUN参与起草的行业标准。
  - 云盾防火墙软件 — [product] aliases=主机安全卫士 云盾创始团队发布的免费防火墙软件。
  - YUNDUNV1.0 — [product] YUNDUN云平台的版本号。
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 三级 — [concept] 该资质认证的等级，表示三级
  - .a — [concept] iOS静态库文件格式
  - 云WAF — [product] 基于云的Web应用防火墙，用于检测和防御网络攻击
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 上海云盾 — [product] 提供Web安全加速产品的公司
  - IPv4 — [acronym] 互联网协议第四版
  - IPv6 — [acronym] 互联网协议第六版
  - 网络安全 — [concept] 基于DNS安全流量接管隐藏源服务器IP的安全功能
  - 白山云 — [product] aliases=BAISAANC,BAISHAN,BAISHANCLOUD,Baishan,BaishanCloud,白山YUNDUN,白山云科技,白山云科技有限公司,白山云科技股份有限公司,贵州白山云科技股份有限公司 白山云科技公司的简称，一家独立边缘云服务提供商。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 云盾信息 — [product] 公司或产品名称，出现在文档标题中。
  - ISO9001 — [concept] 质量管理体系国际标准
  - 高新技术企业 — [concept] 国家认定的高新技术企业资质
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 清洗能力 — [concept] 产品参数中描述流量清洗能力的指标
  - 安全服务 — [concept] 提供安全保障的各类服务的总称
  - 安全防御 — [concept] 防御网络攻击的能力
  - 云安全服务 — [concept] 基于云平台提供的安全防护服务
  - 抗DDoS — [concept] 分布式拒绝服务攻击防护能力
  - ISO — [acronym] 国际标准化组织认证
  - 互联网 — [concept] 全球性的计算机网络系统
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - Web/API — [contact] 在线业务类型，指Web应用和API接口
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - Web/API一站式安全加速服务 — [contact] 同时覆盖Web和API的一站式安全加速服务
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
## **发展历程大事记**
2019年 荣获公安部国家重大活动网络安全保卫技术支撑单位 贵州白山云科技股份有限公司全资收购上海云盾，双方强强联合，达成产品、销售、公司治理的战略合作。 融合白山云全球节点资源，发布新一代纵深安全加速产品矩阵-上线YUNDUN V6.0云平台 融合白山云全网30Tb带宽能力，全线产品不计量全力抗DDoS服务
### **2010至2019**
2016年 上线YUNDUN V4.0 发布新一代云抗D产品-太极抗D 首家获得《网站云安全防御产品销售许可证》 参与G20峰会网络安保，为数千家政府企事业单位提供服务，获得无数好评；
作为唯一的云安全厂商参与全球健康大会网络安保服务；
2013年 上线YUNDUN V2.0； 实现国内单点200G清洗能力，在华东建设数个清洗中心
2017年 上线YUNDUN V5.0 通过GB/T22080-2016/ISO/IEC27001:2013
获得高新技术企业认证
获得中华人民共和国增值电信业务经营许可证
YUNDUN云平台通过信息系统安全等级保护三级认证
荣获上海市网络安全等级保护工作先进单位
做为首届进口博览会唯一云安全服务商，圆满完成安保服务，荣获突出贡献奖
2015年 上线YUNDUN V3.0
发布新一代云WAF产品-红网卫士
通过GBT19001-2008/ISO9001:2008
参与起草《信息安全技术 网站云安全防御产品安全检测条件》行业标准
参与世界互联网大会网络安保，为智慧乌镇互联网业务提供服务
2010年 云盾创始团队发布免费云盾防火墙软件（主机安全卫士）； 梦想起航，2011年成立上海云盾信息技术有限公司； 上线YUNDUN V1.0，提供免费一站式网站安全加速云服务
## **目录**
**YUNDUN简介**
**Web安全加速**
**资质荣誉与客户案例**
### **Web安全加速**
Web/API一站式安全加速服务，IPv4/IPv6双栈自适应，赋能企业数字化转型建设，护航数字业务。
### **YUNDUN简介**
资质荣誉与客户案例
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
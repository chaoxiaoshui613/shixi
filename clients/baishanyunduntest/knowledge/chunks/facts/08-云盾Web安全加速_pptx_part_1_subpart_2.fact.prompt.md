You are a security domain fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples).

Use these predicate types:
- provides        — 提供某项能力或功能
- requires        — 需要前置条件或依赖
- prevents        — 防御某种攻击或威胁
- used_in         — 应用于某个场景
- complies_with   — 符合某个标准或认证
- supports        — 支持某项技术、协议或格式
- has_capability  — 具备某项能力
- certifies       — 获得某种资质或认证
- part_of         — 是某系统的组成部分
- deployed_in     — 部署在某个环境中
- uses            — 使用某种技术、工具或引擎

Rules:
1. subject MUST exactly match a term from the provided list — do not modify, combine, or invent terms
2. object can be a glossary term OR a short free-text description (max 30 chars)
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. Only extract facts with clear supporting text — don't invent
6. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive"}
]}

---

Document: 08-云盾Web安全加速.pptx [part 1] [subpart 2]

Known glossary terms (reference these as subjects):
  - YUNDUN — [product] 上海云盾信息技术有限公司推出的云安全服务平台，提供Web安全加速、DDoS防护、Bot管理等功能。
  - Web安全加速 — [concept] 一种将内容分发网络（CDN）加速与Web安全防护（如WAF、DDoS清洗）相结合的服务，在提升访问速度的同时保障业务安全。
  - 纵深安全加速 — [concept] 云盾提出的安全理念，融合纵深防御与CDN加速，在多个层面部署防护措施并优化访问体验。
  - DDoS — [acronym] 分布式拒绝服务攻击，攻击者控制大量机器向目标发送请求，使其资源耗尽而无法提供正常服务。
  - 抗DDoS — [concept] 用于抵御DDoS攻击的防护能力，通常通过流量检测和清洗实现。
  - 云WAF — [concept] 部署在云端的Web应用防火墙，通过DNS或反向代理接入，无需用户维护硬件，规则可实时更新。
  - IPv4/IPv6双栈 — [concept] 在同一网络设备上同时启用IPv4和IPv6协议，保证不同协议下的用户都能访问服务。
  - 清洗中心 — [concept] 专门对DDoS攻击流量进行识别和过滤的数据中心或机房，清洗后的洁净流量再返回源站。
  - 主机安全卫士 — [product] 云盾团队早期发布的免费主机安全防护软件，用于服务器层面的安全加固和防护。
  - 太极抗D — [product] 云盾发布的新一代云抗DDoS产品，用于应对大规模DDoS攻击。
  - 红网卫士 — [product] 云盾发布的新一代云WAF产品，通过云端规则和防护能力保护Web应用。
  - API — [acronym] 应用程序接口，软件系统之间交互的接口，常成为网络攻击的目标。
  - 安全加速 — [concept] 将安全防护能力（如WAF、DDoS清洗）与CDN加速服务结合，在加速的同时保障安全。
  - 云盾 — [product] 阿里云推出的云安全产品系列，涵盖DDoS防护、Web应用防火墙等多种安全能力，品牌名常直接用于指代其Web安全加速服务。

---BEGIN DOCUMENT---
2019年 荣获公安部国家重大活动网络安全保卫技术支撑单位 贵州白山云科技股份有限公司全资收购上海云盾，双方强强联合，达成产品、销售、公司治理的战略合作。 融合白山云全球节点资源，发布新一代纵深安全加速产品矩阵-上线YUNDUN V6.0云平台 融合白山云全网30Tb带宽能力，全线产品不计量全力抗DDoS服务

### **2010至2019**
2016年 上线YUNDUN V4.0 发布新一代云抗D产品-太极抗D 首家获得《网站云安全防御产品销售许可证》 参与G20峰会网络安保，为数千家政府企事业单位提供服务，获得无数好评； 作为唯一的云安全厂商参与全球健康大会网络安保服务； 2013年 上线YUNDUN V2.0； 实现国内单点200G清洗能力，在华东建设数个清洗中心 2017年 上线YUNDUN V5.0 通过GB/T22080-2016/ISO/IEC27001:2013 获得高新技术企业认证 获得中华人民共和国增值电信业务经营许可证 YUNDUN云平台通过信息系统安全等级保护三级认证 荣获上海市网络安全等级保护工作先进单位 做为首届进口博览会唯一云安全服务商，圆满完成安保服务，荣获突出贡献奖 2015年 上线YUNDUN V3.0 发布新一代云WAF产品-红网卫士 通过GBT19001-2008/ISO9001:2008 参与起草《信息安全技术 网站云安全防御产品安全检测条件》行业标准 参与世界互联网大会网络安保，为智慧乌镇互联网业务提供服务 2010年 云盾创始团队发布免费云盾防火墙软件（主机安全卫士）； 梦想起航，2011年成立上海云盾信息技术有限公司； 上线YUNDUN V1.0，提供免费一站式网站安全加速云服务

## **目录**
**YUNDUN简介** **Web安全加速** **资质荣誉与客户案例**

### **Web安全加速**
Web/API一站式安全加速服务，IPv4/IPv6双栈自适应，赋能企业数字化转型建设，护航数字业务。

### **YUNDUN简介**
资质荣誉与客户案例

## **云平台全景技术架构**
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
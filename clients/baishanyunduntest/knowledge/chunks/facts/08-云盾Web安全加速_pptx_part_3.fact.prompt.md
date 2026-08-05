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

Document: 08-云盾Web安全加速.pptx [part 3]

Known glossary terms (reference these as subjects):
  - YUNDUN — [product] 上海云盾信息技术有限公司推出的云安全服务平台，提供Web安全加速、DDoS防护、Bot管理等功能。
  - Web安全加速 — [concept] 一种将内容分发网络（CDN）加速与Web安全防护（如WAF、DDoS清洗）相结合的服务，在提升访问速度的同时保障业务安全。
  - 安全加速 — [concept] 将安全防护能力（如WAF、DDoS清洗）与CDN加速服务结合，在加速的同时保障安全。
  - 精准访问控制 — [concept] 根据源IP、Header、URL等多字段组合定制规则，实现对访问请求的精细化放行或拦截。
  - 处置动作 — [concept] 对命中访问控制规则的请求执行的安全处理操作，如阻断、放行、验证等。
  - 阻断 — [concept] 直接拒绝请求访问，是安全防护中最常见的拦截方式。
  - 封禁 — [concept] 在一定时间内禁止特定IP、会话或账号访问，用于对抗持续攻击。
  - 放行 — [concept] 允许请求正常通过防护系统，不做任何拦截处理。
  - 人机验证 — [concept] 通过验证码、滑块等方式区分真实用户与自动化脚本，防止机器流量攻击。
  - 蜜网牵引 — [concept] 将可疑请求定向转发到伪装业务系统的蜜网中，以观察和分析攻击行为。
  - 重定向 — [concept] 将请求转发到另一个URL或域名，常用于反爬或攻击诱导。
  - 加白 — [jargon] 将特定IP、UA或请求特征加入白名单，后续请求直接放行。
  - 来路域名 — [concept] 请求来源页面所属的域名，用于防盗链和来源合法性校验。
  - Referer — [acronym] HTTP头部字段，标识当前请求的来源地址，常用于防盗链和访问控制。
  - UA — [acronym] User-Agent的缩写，HTTP请求头中标识客户端类型、浏览器或爬虫的特征字符串。
  - URL请求参数 — [concept] URL地址中携带的查询参数，可用于匹配攻击特征。
  - POST请求参数 — [concept] HTTP POST请求正文中提交的参数，常作为Web攻击的载荷位置。
  - URL查询字符串 — [concept] URL中问号后的字符串部分，包含以&分隔的键值对参数。
  - 请求头 — [concept] HTTP请求中的头部字段集合，包含UA、Cookie、Referer等元信息。
  - 请求方法 — [concept] HTTP协议定义的请求类型，如GET、POST、PUT、DELETE等。
  - 请求协议 — [concept] 客户端与服务器通信所使用的HTTP/HTTPS协议版本。
  - 设备类型 — [concept] 识别请求来源的设备类别，如手机、PC、平板等，用于差异化防护。
  - IP类型 — [concept] 判断请求IP所属的网络类型，如数据中心、住宅、代理等。
  - 后缀 — [jargon] URL路径中的文件扩展名（如.php、.asp），用于识别特定类型的资源请求。
  - 源响应码 — [concept] 源站服务器返回的HTTP状态码，防护系统可据此触发限速或处置动作。
  - IP请求频率 — [concept] 单位时间内单个IP发起的请求次数，用于限速和防刷。

---BEGIN DOCUMENT---
支持URL、IP、来路域名、区域、Referer、UA、URL请求参数、POST请求参数、URL查询字符串、请求头、请求时间、请求方法、请求协议、设备类型、IP类型、后缀、IP请求频率、单IP请求频率、源响应码等进行精准访问控制

### **处置动作**
支持阻断、封禁、放行、人机验证、蜜网牵引、重定向\、加白等处置方式

## **目录**
**YUNDUN简介** **Web安全加速** **资质荣誉与客户案例**

## **客户案例**
**互联网** **金融** **医疗** **教育** **企业** **政府** **通信** **上海申康医院发展中心** **中国国际进口博览会** **福建省公安厅** **四川省公安厅** **国家国防科技工业局**

---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
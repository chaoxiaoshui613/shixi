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

Document: 白山互联网暴露面检测服务.pdf [part 4]

Known glossary terms (extract relations ONLY between these):
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - 端口 — [concept] SDK转发端口，用于区分不同业务
  - .a — [concept] iOS静态库文件格式
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全专家服务-互联网暴露面检测服务 — [product] aliases=互联网暴露面检测服务,暴露面检测服务,白山互联网暴露面检测服务 检测互联网暴露的IT资产、域名、移动应用等并给出收敛建议的服务
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - 社会工程攻击 — [concept] aliases=社会工程学攻击,社工攻击 利用人的心理弱点进行探测、分析和欺骗的攻击方式
  - 信息泄露 — [concept] 敏感信息被未授权访问或暴露的安全问题
  - 社会工程学 — [concept] 一种常见的渗透测试手段，利用人际交往获取信息。
  - 关键信息基础设施 — [concept] 国家网络安全法中的概念，指对国家安全、经济等至关重要的信息基础设施
  - 数据安全 — [concept] 确保数据处于有效保护和合法利用状态的概念
  - 法律责任 — [concept] 法律概念，指违反法律应承担的责任
  - IT资产 — [concept] 企业暴露在互联网上的信息技术资产
  - 移动应用 — [concept] 移动应用程序，作为暴露面检测对象
  - 平台代码 — [concept] 平台源代码，作为暴露面检测对象
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 云盘 — [concept] 云存储服务，作为暴露面检测对象
  - 社区 — [concept] 网络社区，作为暴露面检测对象
  - 暴露面收敛 — [concept] aliases=收敛暴露面 减少互联网和内网资产暴露面的安全措施
  - 关键信息基础设施安全保护要求 — [jargon] 针对关键信息基础设施的安全保护国家标准
  - 个人信息保护法 — [concept] 中国关于个人信息保护的法律
  - 数据安全法 — [concept] 中国关于数据安全的法律
  - 互联网协议地址 — [concept] aliases=IP地址 用于标识网络设备的地址
  - 代码托管平台 — [concept] 用于托管源代码的在线平台
  - 网络拓扑图 — [concept] 展示网络设备连接关系的图示
  - 互联网 — [concept] 全球性的计算机网络系统
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com

---BEGIN DOCUMENT---
## 信息安全技术关键信息基础设施安全保护要求
Information security technology— Cybersecurity requirements for critical information infrastructure protection
 最高处以1000万元罚款、吊销营业执照、追究法律责任
《中华人民共和国个人信息保护法》2021年11月1日起实施：
 履行部门具有保护职责，对信息泄露要有汇报、通知、应急、减轻危害等预案
 最高处以5000万元/上一年5%营业额罚款、吊销营业执照、追究法律责任
首页 | 宪选 | 人大机构 | 票战书委员长 | 代表大会会议 | 常要会会议 | 爱员长会议 | 权感发布 | 立法 | 监督 | 代表对外交往 | 选举任免 | 法律研究 | 理论 | 机关工作 | 地方人大 | 图片 | 视频 | 直婚 | 专题 | 资科库 | 国旗 | 国歌 | 国徽
当前位置：首页
中华人民共和国主席令
来源：中国人大网浏览字号：大中小
2021年06月10日17:42:04
第八十四号
《中华人民共和国数据安全法》已由中华人民共和国第十三届全国人民代表大会常务委员会第二十九次会议于2021年6月10日通过，现予公布，自2021年9月1日起施行。
中华人民共和国主席习近平2021年6月10日
## 《关键信息基础设施安全保护要求》2022年10月12日发布，2023年5月1日起实施：
第十章：主动防御，10.1节：收敛暴露面
##  收敛暴露面要求包括：
a） 应识别和减少互联网和内网资产的互联网协议地址、端口、应用服务等暴露面，压缩互联网出口数量
b） 应减少对外暴露组织架构、邮箱账号、组织通信录等内部信息，防范社会工程学攻击；
c） 不应在公共存储空间（例如∶代码托管平台、文库、网盘等）存储可能被攻击者利用的技术文档。例如∶网络拓扑图、源代码、互联网协议地址规划等。
## 互联网暴露面检测服务
对互联网暴露的IT资产、域名、移动应用、邮箱、平台代码、文档、云盘、社区、信息泄露进行检测，提供报告和收敛建议。
## 周期性进行进行暴露面检测服务
检测逻辑和流程
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
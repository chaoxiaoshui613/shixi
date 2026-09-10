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

Document: 白山YUNDUN安全服务整体介绍.pdf [part 6]

Known glossary terms (extract relations ONLY between these):
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 安全专家服务-互联网暴露面检测服务 — [product] aliases=互联网暴露面检测服务,暴露面检测服务,白山互联网暴露面检测服务 检测互联网暴露的IT资产、域名、移动应用等并给出收敛建议的服务
  - 安全专家服务-安全意识培训服务 — [product] aliases=安全意识培训服务 安全专家服务下的安全意识培训服务产品分类
  - 安全专家服务-应急响应服务 — [product] aliases=应急响应服务 安全专家服务下的应急响应服务产品分类
  - 模拟钓鱼 — [concept] 模拟钓鱼攻击以检验安全培训效果的方法
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - 安全加固 — [concept] 提升系统安全性的措施
  - 钓鱼演练 — [concept] 模拟钓鱼攻击以提升员工防范意识的演练
  - 暴露站点 — [concept] 暴露在互联网上的网站资产
  - 高危敏感资产 — [concept] 安全防护脆弱且敏感度高的资产
  - 影子资产 — [concept] 企业未管理的、可能带来安全隐患的数字资产
  - 边界资产 — [concept] 企业网络边界上的资产，可能成为安全隐患
  - 暴露代码 — [concept] 暴露在互联网上的源代码文档
  - 高危漏洞 — [concept] 风险等级高的漏洞
  - 中危漏洞 — [concept] 风险等级中等的漏洞
  - 低危漏洞 — [concept] 风险等级低的漏洞
  - 安全事件处理 — [concept] 对安全事件进行处理的环节
  - 客户收益 — [concept] 客户从服务中获得的益处
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 文档 — [concept] 文档文件，作为暴露面检测对象
  - 暴露面收敛 — [concept] aliases=收敛暴露面 减少互联网和内网资产暴露面的安全措施
  - 互联网 — [concept] 全球性的计算机网络系统
  - 邮箱:baidonglei@yundun.com — [contact] aliases=邮箱 公开联系方式：邮箱=baidonglei@yundun.com
  - 暴露邮箱 — [contact] 暴露在互联网上的员工邮箱账号

---BEGIN DOCUMENT---
## 事中 响应
 情况评估、攻击检测
 攻击抑制和根除
 系统恢复和取证
 事件定级和取证
## 事后加固
安全事件处理完毕后，根据汇总的信息进行总结复盘，输出《应急响应服务报告》，提出安全加固提升建议
安全事件发生的一个重要诱因就是员工缺少足够的信息安全意识和防范观念，通过一站式安全意识培训和钓鱼演练，提升员工自我安全意识认知能力
模拟钓鱼海报、手册安全宣传日、周、月活动流程
屏保易拉宝、鼠标垫按组织部门
活动思路
按职能类别
合作伙伴
供应商
钓鱼WiFi特种木马攻击演示
奇妙数据线
反偷拍绵羊墙
一体化、定制化、场景化安全意识培训服务
## 一、客户背景
客户为知名教育上市公司，创办有二十多年，数字资产较多，且较难全面摸清暴露资产，安全防护建设还处于比较基础阶段。发生安全事件，无法判定攻击来自哪个路径。
## 二、暴露面检测服务成果
1、共发现1000多个暴露站点资产，其中30多个高危敏感资产，且安全防护极为脆弱。同时还有近1000个历史遗留的边界资产和没有管理到的影子资产。
2、共发现200多个员工邮箱暴露。
3、共发现暴露涉及代码文档500多份。
## 三、客户收益
1、输出《互联网暴露面检测服务报告》，客户根据报告中暴露面收敛建议，进行分级收敛整改。
2、构建了常态化的互联网暴露面检测机制，每月一次检测，对新增的暴露点进行及时收敛处理。
1000+暴露站点
30+高危敏感站点
1000+影子资产、 边界资产
200+暴 露邮箱
500+暴露代码
## 渗透成果
• 高危漏洞：2个；中危漏洞9个；低危漏洞：37个
## 漏洞影响
• 可通过越权获取公民身份敏感信息
• 可通过暴露在公网的接口获取服务器权限
## 渗透成果
• 高危漏洞：4个；中危漏洞13个；低危漏洞：11个
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
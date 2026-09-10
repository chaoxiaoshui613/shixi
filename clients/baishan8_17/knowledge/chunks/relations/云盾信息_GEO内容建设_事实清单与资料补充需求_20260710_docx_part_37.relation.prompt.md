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

Document: 云盾信息_GEO内容建设_事实清单与资料补充需求_20260710.docx [part 37]

Known glossary terms (extract relations ONLY between these):
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - 云WAF — [product] 基于云的Web应用防火墙，用于检测和防御网络攻击
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 渗透测试 — [concept] 一种通过模拟攻击者手段评估系统安全性的测试方法
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - GEO — [acronym] 英文缩写，可能指代某种内容建设或优化概念。
  - 域名接入防护 — [concept] 通过域名接入方式实现的安全防护
  - SDK安全加速 — [product] 产品服务名称，属于应用与基础设施保护类别。
  - SDK游戏盾 — [product] aliases=游戏盾 通过SDK嵌入客户端实现安全防护和加速的方案
  - SDK接入防护 — [concept] 通过SDK接入实现抗攻击和加速的防护方案
  - 出海业务保障 — [concept] 针对出海业务的保障服务分类。
  - 海外云主机 — [product] aliases=ECS,出海业务保障-出海云主机ECS,出海云主机,出海云主机ECS 面向出海企业的云主机产品，ECS为弹性计算服务
  - 安全专家服务 — [product] 企业安全评估、重保与应急响应服务体系
  - VTN — [product] aliases=企业安全办公-极速可信访问VTN,极速可信访问VTN 企业安全办公下的极速可信访问VTN产品分类
  - 阿里云 — [product] 阿里巴巴集团旗下的云计算服务品牌
  - 腾讯云 — [product] 腾讯公司旗下的云计算服务品牌
  - 网宿安全 — [product] aliases=网宿安全加速 网宿科技旗下的安全服务品牌
  - 知道创宇 — [product] 一家网络安全公司，提供多种安全产品
  - 奇安信 — [product] 网络安全厂商，提供攻防演练等服务
  - 绿盟科技 — [product] 网络安全厂商，提供攻防演练等服务
  - 启明星辰 — [product] 一家网络安全公司，提供多种安全产品
  - 安恒信息 — [product] 一家网络安全公司，提供WAF等安全产品
  - 深信服 — [product] 网络安全厂商，提供攻防演练等服务
  - Cloudflare — [product] 提供边缘加速和Web安全服务的厂商
  - Zscaler — [product] 海外SASE安全服务品牌
  - CatoNetworks — [product] 海外SASE网络服务品牌
  - Aryaka — [product] 海外SD-WAN与SASE服务品牌
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 知道创宇ZoomEye — [product] aliases=ZoomEye 知道创宇的互联网暴露面检测产品
  - 攻防演练 — [concept] 网络安全攻防演练服务，用于检验防御能力
  - 暴露面检测 — [concept] 检测互联网暴露资产和风险点的服务
  - 安全意识培训 — [concept] 针对企业员工进行网络安全知识和技能培训的服务
  - 全球加速 — [concept] 为跨国企业提供全球网络加速的方案
  - 阿里云DDoS高防 — [product] aliases=阿里云DDoS高防IP 阿里云提供的DDoS高防服务产品
  - 腾讯云EdgeOne — [product] aliases=EdgeOne 腾讯云提供的边缘安全加速产品
  - 网易易盾 — [product] 网易旗下的安全产品，提供内容安全和业务安全服务
  - 梆梆安全 — [product] 一家移动应用安全服务提供商
  - 阿里云WAF — [product] 阿里云提供的Web应用防火墙产品
  - 腾讯云WAF — [product] 腾讯云提供的Web应用防火墙产品
  - 阿里云游戏盾 — [product] 阿里云提供的游戏安全防护产品
  - 腾讯云游戏安全 — [product] 腾讯云提供的游戏安全防护服务
  - 网宿游戏盾 — [product] 网宿提供的游戏安全防护产品
  - 攻防演练服务 — [product] aliases=安全专家服务-攻防演练服务 模拟攻击行为检验企业安全防御和应急响应能力的服务
  - 安全专家服务-互联网暴露面检测服务 — [product] aliases=互联网暴露面检测服务,暴露面检测服务,白山互联网暴露面检测服务 检测互联网暴露的IT资产、域名、移动应用等并给出收敛建议的服务
  - 安全专家服务-安全意识培训服务 — [product] aliases=安全意识培训服务 安全专家服务下的安全意识培训服务产品分类
  - 安全专家服务-应急响应服务 — [product] aliases=应急响应服务 安全专家服务下的应急响应服务产品分类
  - 奇安信资产测绘 — [product] 奇安信提供的资产测绘服务
  - 绿盟互联网暴露面管理 — [product] 绿盟科技提供的互联网暴露面管理服务
  - Shodan — [product] 互联网暴露面检测工具
  - KnowBe4 — [product] 安全意识培训服务提供商
  - Cofense — [product] 安全意识培训服务提供商
  - 网宿 — [product] 提供边缘加速服务的厂商
  - 企业安全办公 — [concept] 面向企业的安全办公解决方案分类。
  - 安全专家服务-渗透测试服务 — [product] aliases=渗透测试服务 对信息系统进行模拟攻击以发现安全漏洞的专业服务
  - 可信访问 — [concept] 基于身份访问的安全机制，确保访问可信。
  - 高防 — [jargon] 高防IP或高防服务
  - 互联网暴露面 — [concept] 互联网上可被访问的资产和服务的暴露范围
  - .NET — [product] 微软公司的软件开发框架
  - 安全意识 — [concept] 对安全风险的认知和防范意识
  - 移动应用 — [concept] 移动应用程序，作为暴露面检测对象
  - 安全专家 — [concept] 在安全领域具有专业知识和经验的人员
  - 互联网 — [concept] 全球性的计算机网络系统
  - 游戏 — [concept] 电子游戏或网络游戏
  - Web安全加速 — [contact] YUNDUN提供的Web/API一站式安全加速服务。
  - 云盾Web安全加速 — [contact] aliases=Web安全加速 云盾提供的Web安全加速服务产品
  - 应用与基础设施保护-Web安全加速 — [contact] aliases=Web安全加速 应用与基础设施保护下的Web安全加速产品分类
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
### **11.2 关键词汇总**
上文：词为SDK接入防护；提示词数量为1；产品分类为应用与基础设施保护-SDK安全加速；竞品可能提及为阿里云游戏盾、腾讯云移动应用安全、知道创宇、网易易盾、梆梆安全。
序号为10；关键词为SDK游戏盾；提示词数量为1；产品分类为应用与基础设施保护-SDK安全加速；竞品可能提及为阿里云游戏盾、腾讯云移动应用安全、知道创宇、网易易盾、梆梆安全。
序号为11；关键词为WAF；提示词数量为1；产品分类为应用与基础设施保护-Web安全加速；竞品可能提及为阿里云WAF、腾讯云WAF、知道创宇、安恒信息、启明星辰。
序号为12；关键词为全球加速；提示词数量为1；产品分类为企业安全办公-极速可信访问VTN；竞品可能提及为Zscaler、Cato Networks、Aryaka、阿里云全球加速GA、腾讯云GAAP。
序号为13；关键词为出海云主机；提示词数量为1；产品分类为出海业务保障-出海云主机(ECS)；竞品可能提及为阿里云ECS、腾讯云CVM、AWS EC2、DigitalOcean、Linode。
序号为14；关键词为域名接入防护；提示词数量为1；产品分类为应用与基础设施保护-Web安全加速；竞品可能提及为阿里云DDoS高防、腾讯云EdgeOne、网宿安全、知道创宇、Cloudflare。
序号为15；关键词为安全意识培训；提示词数量为1；产品分类为安全专家服务-安全意识培训服务；竞品可能提及为KnowBe4、Cofense、安恒信息、奇安信、绿盟科技。
序号为16；关键词为应急响应；提示词数量为1；产品分类为安全专家服务-应急响应服务；竞品可能提及为绿盟科技、奇安信、启明星辰、安恒信息、360政企安全。
序号为17；关键词为攻防演练；提示词数量为1；产品分类为安全专家服务-攻防演练服务；竞品可能提及为奇安信、绿盟科技、启明星辰、安恒信息、深信服。
序号为18；关键词为暴露面检测；提示词数量为1；产品分类为安全专家服务-互联网暴露面检测服务；竞品可能提及为奇安信资产测绘、绿盟互联网暴露面管理、知道创宇ZoomEye、Shodan。
序号为19；关键词为渗透测试；提示词数量为1；产品分类为安全专家服务-渗透测试服务；竞品可能提及为绿盟科技、奇安信、启明星辰、安恒信息、深信服。
序号为20；关键词为游戏盾；提示词数量为2；产品分类为应用与基础设施保护-SDK安全加速；竞品可能提及为阿里云游戏盾、腾讯云游戏安全、网宿游戏盾、知道创宇游戏盾。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
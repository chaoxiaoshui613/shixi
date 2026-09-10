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

Document: Web安全加速技术白皮书 v2.0 20200423.docx [part 7]

Known glossary terms (extract relations ONLY between these):
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 域名 — [concept] 互联网上的域名，作为暴露面检测对象
  - .a — [concept] iOS静态库文件格式
  - 日志收集模块 — [concept] 负责将相关数据传送到大数据中心的模块。
  - 大数据中心 — [concept] 用于存储防护数据、触发告警、数据报表展示和训练再利用的中心。
  - 全网实时下发 — [concept] 一种机制，保证全网安全防护策略更新在2-5分钟内完成。
  - 安全策略管理系统 — [concept] 承担安全防护策略总控角色的系统，包含多个功能模块。
  - 安全策略的自定义制定模块 — [concept] 用于快速构建自定义安全策略的模块，适用于应急响应场景。
  - 安全策略的测试验证模块 — [concept] 用于测试和验证安全策略的模块。
  - 安全策略的管理功能模块 — [concept] 用于管理安全策略的模块。
  - 安全策略的发布功能模块 — [concept] 用于发布安全策略到生产环境的模块。
  - 安全策略的运行情况查询模块 — [concept] 用于查询安全策略运行情况的模块。
  - 用户管理模块 — [concept] 用于管理用户的模块。
  - 配置集群 — [concept] 生产环境中用于发布安全策略的集群。
  - 定时器timer — [concept] aliases=TIMER 防护节点内部维护的定时器，定期向配置集群询问策略更新。
  - 云WAF — [product] 基于云的Web应用防火墙，用于检测和防御网络攻击
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 大数据 — [concept] 用于安全分析的技术
  - 严格 — [concept] 漏洞攻击防护的等级之一，严格检查，可能导致误防。
  - 应急响应 — [concept] 对安全事件进行紧急处理和响应的服务。
  - WAF — [product] aliases=Web应用防火墙 Web应用防火墙的英文缩写，安全加速SDK具备WAF能力。
  - 防护策略 — [concept] 用于配置防护行为的策略
  - 防护节点 — [concept] 提供防护功能的网络节点
  - 黑客攻击 — [concept] 黑客发起的网络攻击行为
  - Shell — [concept] 操作系统的命令行解释器
  - Webshell — [contact] 一种具备执行属性的脚本文件，攻击者用于远程控制服务器。
  - Web蜜罐 — [contact] 一种诱捕攻击者的安全系统，用于发现新型攻击手法
  - WEB蜜罐系统 — [contact] 用于捕获攻击者攻击手法的蜜罐系统
  - Web应用防火墙 — [contact] aliases=WAF 保护Web应用免受攻击的防火墙

---BEGIN DOCUMENT---
### **2.1.2 原理和技术实现**
上文：GBM模块中，根据已经提前训练好的模型文件，进行相应的计算，最终会计算出一个0-1之间的值，类似于概率值，值约接近于1则说明判定为Webshell的可能性越大；
• 7. 相关的数据最终会经由日志收集模块传送到大数据中心，可触发告警、数据计算后用于数据报表展示、以及训练再利用等等
### **2.1.2 原理和技术实现**
上文：• 7. 相关的数据最终会经由日志收集模块传送到大数据中心，可触发告警、数据计算后用于数据报表展示、以及训练再利用等等
• - **全网实时下发**
该机制，可以保证全网安全防护策略更新在2-5分钟之内完成，一键下发，快速下发，及时响应。
安全策略管理系统，承担着安全防护策略的总控角色。主要的模块功能包含：安全策略的自定义制定模块、安全策略的测试验证模块、安全策略的管理功能模块、安全策略的发布功能模块、安全策略的运行情况查询模块、用户管理模块等。
其中，通过安全策略的制定模块，可以快速的构建自定义安全策略，该功能特别是在应急响应场景下，针对暴露出的新型漏洞，能够做到快速响应、快速防护。
安全策略发布时，会发布到生产环境中的配置集群。防护节点内部维护了一个定时器timer，会定时的向配管集群询问是否需要进程防护策略更新。更新后的防护策略的防护数据最终会进入到大数据中心。在安全策略管理系统中可以通过大数据中心记录的相关防护数据情况。
新增或修改的安全策略发布到正式的生产环境中，会强制经过严格的工作流，即必须经过测试环境验证，且验证通过后才有可能进入到生产环境中。
### **2.2.1 模块说明**
Web蜜罐作为一种诱捕攻击的方式，其可以让黑客尽可能的将自身具备的攻击方法在其中施展，用来发现很多新型攻击手法，并且可以成功入侵蜜罐的黑客其本身具备威胁程度特征。
该模块基于当前云WAF需要提升防护能力及定位攻击威胁程度出发，将云WAF与蜜罐结合，搭建的WEB蜜罐系统，用来捕获攻击者攻击手法，提升云WAF防护能力，并根据域名信息可以明确判断出黑客攻击对象。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
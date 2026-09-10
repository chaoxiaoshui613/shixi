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

Document: 安全加速SDK产品介绍v20210326.pptx [part 4]

Known glossary terms (extract relations ONLY between these):
  - IP — [concept] 互联网协议地址，用于标识网络中的设备
  - 节点 — [concept] 根据业务形态分配的海外或国内节点
  - 安全加速SDK — [product] aliases=SDK 白山云盾推出的移动端安全防护与加速产品，基于SDK流量接管和智能风控调度。
  - .a — [concept] iOS静态库文件格式
  - 0day — [jargon] 未知或未公开的漏洞，用于描述新型攻击手法
  - DDoS攻击 — [concept] aliases=DDoS,分布式拒绝服务攻击 分布式拒绝服务攻击，一种常见的网络攻击类型。
  - HTTP2 — [acronym] aliases=2,HTTP 一种网络传输协议，HTTP协议的第二个主要版本。
  - 源站 — [concept] 提供原始内容的服务器或域名
  - Bot — [acronym] 机器人程序，可能用于自动化攻击
  - 分组 — [concept] 网站分组
  - 统计报表 — [concept] 用于查看各项监控指标和数据的报表功能
  - 操作记录 — [concept] 查看和查询Web安全加速操作日志的功能
  - DDoS防护 — [product] 分布式拒绝服务攻击防护，一种网络安全防护能力
  - 安全加速 — [concept] 安全加速服务，一种产品方向
  - 边缘安全 — [concept] 边缘计算环境下的安全防护概念
  - 调度系统 — [concept] 负责节点调度分配的系统
  - 拥塞调度 — [concept] 根据网络拥塞状况进行调度
  - 智能调度模块 — [concept] aliases=智能调度 融合边缘平台中用于为终端分配服务节点的模块
  - 全链路纵深对抗 — [concept] 从客户端到服务端的整体安全防御策略
  - CC — [acronym] 挑战黑洞攻击，一种应用层DDoS攻击
  - AI安全大脑 — [product] 基于人工智能的安全分析决策系统
  - 安全运营中心 — [concept] 集中监控和管理安全事件的中心
  - 边缘安全加速节点 — [concept] 部署在网络边缘的安全加速节点
  - 高防流量清洗 — [concept] 对高流量攻击进行清洗过滤的技术
  - 全网加速 — [concept] 覆盖全球的网络加速服务
  - 专用安全客户端 — [product] 专门用于安全防护的客户端软件
  - 替身+隐身 — [concept] 一种双路安全防护模式
  - 双路安全 — [concept] 同时采用替身和隐身两种方式的安全防护
  - 离线挖掘 — [concept] 对离线数据进行分析挖掘的技术
  - 决策优化 — [concept] 优化决策过程的技术
  - 专家研判 — [concept] 由专家进行分析判断的过程
  - 策略下发 — [concept] 将安全策略下发到各节点的过程
  - 双栈防护 — [concept] 同时防护应用层和网络层的安全防护模式
  - 一体架构 — [concept] 将终端和边缘整合在一起的架构
  - 一站护航 — [concept] 提供安全与业务的一站式护航服务
  - 实时决策 — [concept] 基于实时数据做出决策的能力
  - 二次验证 — [concept] 对身份进行二次验证的机制
  - 链路防护 — [concept] 对网络链路进行安全防护
  - 链接加签加密 — [concept] 对链接进行签名和加密处理
  - 端防护 — [concept] 对终端进行安全防护
  - 设备指纹 — [concept] 用于识别设备的唯一标识信息。
  - 终端设备 — [concept] 用户使用的设备，如手机、电脑等。
  - 撞库 — [concept] 一种业务安全威胁，指使用已泄露的账号密码尝试登录。
  - 暴力破解 — [concept] 通过尝试大量口令组合来破解用户凭证的攻击方式
  - 攻击溯源 — [concept] 追溯攻击来源和攻击事件的过程
  - 设备信誉等级 — [concept] 对终端设备可信度的分级评估
  - 设备信誉 — [concept] 设备信誉等级，如普通、优质、风险
  - 攻击目标 — [concept] 黑客试图攻击的对象
  - 高防 — [jargon] 高防IP或高防服务
  - 拒绝服务攻击 — [concept] aliases=DoS攻击 使目标系统无法提供正常服务的攻击方式

---BEGIN DOCUMENT---
## **防御思路演进**
上文：*云平台**
**配置管理**
**运营分析**
**智能分析**
**链路质量**
**实时监控**
**攻击定位**
**拆分调度**
**......**
• - **全链路纵深对抗防御思路**
**威胁攻击**
**服务端**
0DAY/NDAY
DDoS
CC
Bot
**链路**
劫持 伪造 重放
**业务风险**
**业务**
卡慢掉线 渠道刷量网络套利 仿冒钓鱼外挂辅助 恶意注册 暴力破解 撞库
接口被刷 灌水
恶意评论 刷票
**客户端**
调试/注入/Hook/DUMP
设备篡改
系统Root
网络环境异常 App篡改
模拟器/多开/群控
**数据**
数据泄露
伪造篡改
数据爬取 内容篡改
**全链路纵深对抗**
**接入架构**
**纵深对抗**
**业务收益**
**云**
AI安全大脑 安全运营中心
**边缘安全加速节点**
高防流量清洗
应用安全网关
全网加速 智能调度
**客户端**
专用安全客户端&SDK 客户端/浏览器
**云**
**替身+隐身**双路安全
离线挖掘 决策优化
专家研判 策略下发
**应用+网络**双栈防护
**终端+边缘**一体架构
**边缘防护**
**安全+业务**一站护航
实时决策 二次验证 应用身份
**链路防护**
链接加签加密
**端防护**
风险识别埋点 引流接入
• - **功能页面展示**
**资源列表**
**操作记录**
**套餐列表**
**统计报表**
CONTENT.
目录
*P01.*
产品背景
*P02.*
功能&架构
*P03.*
应用场景
*P04.*
产品优势
*P05.*
客户案例
• - **应用场景**
**DDoS防护**
智能识别终端设备信誉等级，自动分组调度，有效识别风险设备并隔离，实战成功抵御超大型DDoS攻击；
创新的端边云一体架构将传统单一的硬件+硬性资源对抗 转移到了 多维度软件+弹性资源对抗。
**隐藏攻击目标**
• - SDK内置默认代理IP，通过调度系统分配节点，同时隐藏节点和源站；
**智能风控调度**
• - 从分布式节点中就近调度，保证防护速度及链路质量最高，有效提升APP访问速度，提升访客体验
• - AI安全大脑实时分析设备信誉，链路质量，根据节点负载、可用性等进行攻击调度、拥塞调度，节点切换秒级生效；
• - 区别对待真正访客和黑客，将不同流量引至不同节点组或虚拟节点，设备指纹唯一，可实现攻击设备回溯，攻击溯源。
**高防资源兜底**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
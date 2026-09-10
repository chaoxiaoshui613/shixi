You are a fact extraction expert. Extract factual assertions from the document as structured fact cards (subject-predicate-object triples). Adapt to whatever domain the document covers.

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
- has_contact     — 公开联系方式或联络入口

Rules:
1. subject MUST resolve to a term from the provided list — do not modify, combine, or invent terms. If it does not, omit the fact.
2. Treat the provided glossary as a closed entity pool. Use an existing glossary term as object when the fact links two entities. Otherwise keep the object as a short literal evidence phrase (max 30 chars). Do not introduce a new entity merely because an object is short or noun-like.
3. confidence: high = explicitly stated, medium = clearly implied, low = inferred
4. context: quote the exact sentence(s) supporting this fact (Chinese, 10-100 chars)
5. For an explicit public contact endpoint written as 'label: value', emit a has_contact fact. Keep the label and exact value together as the object; contact endpoints may become entities.
   Only an explicit public contact endpoint written as 'label: value' may be a new object entity. Awards/honors, article/report titles, slogans, KPI targets, coverage/result claims, numeric scale/coverage/staffing/resource claims, locations in a list, scenarios, outcomes, and short functional phrases must stay as literal evidence text instead of becoming new entities
   if a list contains reusable concepts such as products/services/standards, emit one fact per item instead of one combined object
6. Only extract facts with clear supporting text — don't invent
7. Prioritize non-obvious facts that add knowledge beyond term definitions

Return ONLY valid JSON. No explanations, no markdown fences, no preamble — start directly with {"facts":
{"facts": [
  {"subject": "...", "predicate": "provides", "object": "...",
   "confidence": "high", "context": "原文证据...",
   "category": "capability|requirement|architecture|compliance|use_case|competitive|contact"}
]}

---

Document: C04不锈钢与C019素洁净污分离饮水机对比分析.xlsx

Known glossary terms (reference these as subjects):
  - C04不锈钢饮水机 — [product] 一款不锈钢材质的饮水机产品型号
  - C019素洁净污分离饮水机 — [product] 一款具备净污分离功能的饮水机产品型号
  - 无刷直流电机 — [concept] 一种电机类型，用于水泵驱动
  - 减震结构 — [concept] 用于降低水泵振动的结构设计
  - 外卷边工艺 — [concept] 不锈钢桶桶身的一种卷边工艺
  - 内卷边工艺 — [concept] 不锈钢桶桶身的一种卷边工艺，行业首创
  - 活性炭+PP棉复合滤芯 — [product] 由活性炭和PP棉组合的滤芯
  - 余氯去除率 — [concept] 衡量滤芯去除余氯能力的指标
  - 滤材配比 — [concept] 滤芯中不同滤材的配比
  - 流道设计 — [concept] 饮水机内部水流通道的设计
  - 净污分离 — [concept] 将净水和污水进行物理隔离的设计概念
  - 污水箱 — [concept] 用于存放污水的容器
  - 净水箱 — [concept] 用于存放净水的容器
  - 物理结构过滤 — [concept] 通过物理结构实现过滤的方式
  - DC — [concept] aliases=DirectCurrent,直流 直流电（Direct Current）的缩写，此处指测试电压类型
  - dB — [acronym] 分贝，增益或衰减单位
  - 饮水机 — [product] 宠物饮水设备，合作品类之一
  - 水泵 — [concept] 用于输送液体的机械设备
  - 滤芯 — [product] 饮水机中用于过滤的耗材部件
  - 9:19.6396 — [contact] aliases=9 公开联系方式：9=19.6396
  - 10:20.3280 — [contact] aliases=10 公开联系方式：10=20.3280
  - 9:20.4181 — [contact] aliases=9 公开联系方式：9=20.4181
  - 10:21.1831 — [contact] aliases=10 公开联系方式：10=21.1831
  - 1:46.9200 — [contact] aliases=1 公开联系方式：1=46.9200
  - 2:49.2000 — [contact] aliases=2 公开联系方式：2=49.2000
  - 3:94.6800 — [contact] aliases=3 公开联系方式：3=94.6800
  - 4:95.8800 — [contact] aliases=4 公开联系方式：4=95.8800
  - 5:135.7200 — [contact] aliases=5 公开联系方式：5=135.7200
  - 6:139.0800 — [contact] aliases=6 公开联系方式：6=139.0800
  - 8:169.9800 — [contact] aliases=8 公开联系方式：8=169.9800
  - 9:194.3400 — [contact] aliases=9 公开联系方式：9=194.3400
  - 10:197.7600 — [contact] aliases=10 公开联系方式：10=197.7600
  - 30:100.0908070 — [contact] aliases=30 公开联系方式：30=100.0 90 80 70
  - CB021:2020-06-12 — [contact] aliases=1,1:2020-06-12,CB021,HY,HY:2020-06-12 公开联系方式：CB021=2020-06-12
  - 26:2021-07-25 — [contact] aliases=26 公开联系方式：26=2021-07-25
  - 1:32.2940 — [contact] aliases=1 公开联系方式：1=32.2940
  - 3:63.4047 — [contact] aliases=3 公开联系方式：3=63.4047
  - 4:139.9978 — [contact] aliases=4 公开联系方式：4=139.9978
  - 5:150.0104 — [contact] aliases=5 公开联系方式：5=150.0104
  - 6:203.7611 — [contact] aliases=6 公开联系方式：6=203.7611

---BEGIN DOCUMENT---
（文档开头）
表格：C04不锈钢饮水机 
对比维度 
行业常见方案 
我司方案 
差异说明 
水泵噪音 
30-35dB（主流区间28.5-33.2dB） 
≤25dB 
与泵厂联合开发，无刷直流电机+减震结构，低于行业主流10dB 
水泵寿命 
标称2000-5000h，实测多3-6个月故障（约2000h） 
≥100000h，良率95% 
行业标称虚标严重，我司联合泵厂定制开发，实测寿命翻倍 
工艺创新 
不锈钢桶桶身使用外卷边工艺 
不锈钢桶桶身使用内卷边工艺 
为了外观更美观，行业首创内卷边工艺 
滤芯过滤效果 
活性炭+PP棉复合滤芯，余氯去除率初始约80%，2周后衰减至50%以下 
余氯去除率≥90%，3-4周衰减≤10% 
优化滤材配比与流道设计，延长有效过滤周期 
C019素洁净污分离饮水机 
对比维度 
行业常见方案 
我司方案 
差异说明 
净污分离 
单水箱循环，宠物饮用后回流水与净水混合，毛发/残渣反复循环 
污水箱与净水箱物理分离，互不串流 
行业通病是回流水污染净水，我司彻底隔离 
水泵噪音 
30-35dB 
≤26dB 
联合开发水泵 
滤芯依赖 
依赖滤芯耗材，2-4周更换，月均成本50-100元 
0滤芯设计，物理结构过滤 
消除滤芯寿命不可控痛点
表格1：
列包括：C04不锈钢饮水机。
C04不锈钢饮水机为对比维度；第2列为行业常见方案；第3列为我司方案；第4列为差异说明。
C04不锈钢饮水机为水泵噪音；第2列为30-35dB（主流区间28.5-33.2dB）；第3列为≤25dB；第4列为与泵厂联合开发，无刷直流电机+减震结构，低于行业主流10dB。
C04不锈钢饮水机为水泵寿命；第2列为标称2000-5000h，实测多3-6个月故障（约2000h）；第3列为≥100000h，良率95%；第4列为行业标称虚标严重，我司联合泵厂定制开发，实测寿命翻倍。
C04不锈钢饮水机为工艺创新；第2列为不锈钢桶桶身使用外卷边工艺；第3列为不锈钢桶桶身使用内卷边工艺；第4列为为了外观更美观，行业首创内卷边工艺。
C04不锈钢饮水机为滤芯过滤效果；第2列为活性炭+PP棉复合滤芯，余氯去除率初始约80%，2周后衰减至50%以下；第3列为余氯去除率≥90%，3-4周衰减≤10%；第4列为优化滤材配比与流道设计，延长有效过滤周期。
C04不锈钢饮水机为C019素洁净污分离饮水机。
C04不锈钢饮水机为对比维度；第2列为行业常见方案；第3列为我司方案；第4列为差异说明。
C04不锈钢饮水机为净污分离；第2列为单水箱循环，宠物饮用后回流水与净水混合，毛发/残渣反复循环；第3列为污水箱与净水箱物理分离，互不串流；第4列为行业通病是回流水污染净水，我司彻底隔离。
C04不锈钢饮水机为水泵噪音；第2列为30-35dB；第3列为≤26dB；第4列为联合开发水泵。
C04不锈钢饮水机为滤芯依赖；第2列为依赖滤芯耗材，2-4周更换，月均成本50-100元；第3列为0滤芯设计，物理结构过滤；第4列为消除滤芯寿命不可控痛点。
---END DOCUMENT---

Extract fact cards. Return ONLY valid JSON per the schema.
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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 16]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 无人机机场接处警全自动侦察系统 — [product] aliases=接处警全自动侦察系统 新空安开发的系统，对接公安110接处警体系，实现警情自动派发、无人机自动侦察。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 智能识别 — [concept] 交管专属AI算法快速初筛警情，搭配多模态大模型二次复核的识别能力
  - LOW-ALTITUDEGOVERNANCE — [concept] aliases=低空治理 低空治理的英文名称
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 大疆机场 — [product] 大疆公司生产的无人机机场设备，用于无人机自动起降和充电。
  - 巢湖 — [concept] 安徽省的湖泊，巡检对象
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 低空智治 — [concept] 将无人机技术与基层治理结合的概念，用于巡查水域、山区等。
  - 数字乡村建设 — [concept] 利用无人机等低空数字化应用推动乡村转型的概念。
  - 立体智慧交通 — [concept] 依托铁塔站点部署无人机进行交通巡查的智慧交通模式
  - 航标 — [concept] 航道中用于导航的标志物，作为巡检对象。
  - 生态环境检察取证 — [concept] aliases=蚌埠生态环境检察取证 无人机加AI为生态环境检察提供空中取证手段的案例名称
  - 软件著作权 — [concept] 软件著作权，一种知识产权保护形式
  - 大疆机场接处警自动侦察 — [product] aliases=接处警自动侦察 大疆机场接处警自动侦察系统案例
  - 航道航标自动化巡检 — [concept] 利用低空算法对航道中动态航标进行自动化巡检的案例名称
  - 守护巢湖 — [product] 新空安与合肥消防合作的防汛/湿地巡检项目名称。
  - 高速交警低空治理 — [product] 郴州高速警察使用新空安接警侦查系统处理事故的案例名称
  - 交通勘察 — [product] 新空安与合肥交警合作的交通勘察项目名称。
  - AI算法 — [concept] 人工智能算法
  - 水源保护地低空智慧巡处 — [concept] 利用无人机和AI技术对水源保护地进行立体化监测和问题处置的案例名称
  - 大圩镇低空智治 — [concept] 无人机技术与基层治理创新结合，用于巡查水域、山区和主干道等情况的案例名称
  - 实战消防接警侦察 — [concept] 消防接警联动无人机机场进行火情侦察的案例名称
  - 湖南铁塔立体智慧交通 — [concept] 湖南铁塔使用新空安无人机管理平台及低空算法打造立体智慧交通的案例名称
  - 数字乡村 — [concept] 利用数字化技术推动乡村治理和建设的模式
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - M4系列 — [product] 大疆首台具有机载算力的无人机系列
  - 官网:www.xinkongan.cn — [contact] aliases=官网 公开联系方式：官网=www.xinkongan.cn

---BEGIN DOCUMENT---
（文档开头）
上文：空安低空数智平台 软件著作权 29项 全公司 大疆机场适配 机场1/2/3全系列及M4系列等主流机型 新空安低空数智平台
**第二部分：需要您补充的文字资料**
**一、案例详细文字（★★★）**
**1.1 以下案例在官网为视频形式，请提供文字描述**
表格：序号 案例名称 建议提供的信息维度 1 大疆机场接处警自动侦察 项目背景、上线时间、业务流程、成果数据 2 航道航标自动化巡检 巡检对象、算法类型、效率对比 3 2024阜阳斑马音乐节安保 活动规模、出动资源、安保成果 4 水源保护地低空智慧巡处 保护地规模、巡查频次、问题闭环率 5 大圩镇低空智治 覆盖场景、治理成效 6 小岗村“无人机+”数字乡村建设 具体场景、部署规模、基层反馈 7 蚌埠生态环境检察取证 取证类型、是否作为司法证据 8 守护巢湖（防汛/湿地） 监测面积、监测指标、预警案例 9 实战消防接警侦察 对接系统、响应时间、实战案例 10 湖南铁塔立体智慧交通 合作模式、部署规模、覆盖路段 11 高速交警低空治理 违法类型、查处数量、事故数据 12 交通勘察 处理效率、对比传统优势
**项目名称：大疆机场接处警自动侦察
合作单位：消防119接处警体系
项目背景/痛点：传统接处警依赖警力到场，指挥中心难以第一时间掌握现场态势，响应慢、取证难。
解决方案概述：全国首家无人机机场接处警全自动侦察系统：消防警情一键接收、自动派发，系统根据报警坐标自动生成侦察航线、一键起飞，低空目标智能识别、轨迹追踪与违法违规行为自动取证，现场画面实时回传指挥中心。
成果与数据：2022年5月全国首家上线，实现“报警即起飞”的接处警自动化闭环；30秒内起飞、3分钟内抵达现场。**
**项目名称：航道航标自动化巡检
合作单位：芜湖长江航道处
项目背景/痛点：航道航标依靠人工船巡，频次低、成本高，航标漂移、损坏等异常发现滞后。
解决方案概述：无人机按固定/自定义航线全自主巡航，低空AI算法自动识别航标位置、状态及漂移等异常，自动告警并生成巡检台账，数据自动归档、问题闭环管理。
成果与数据：2025年1月推出，航标巡检由人工巡查升级为无人化自动巡检。**
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
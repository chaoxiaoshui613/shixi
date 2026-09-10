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

Document: 新空安画册.pdf [part 2]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 大疆 — [product] aliases=DJI 无人机品牌，公司为其官方生态合作伙伴。
  - 大疆生态 — [concept] 大疆的合作伙伴生态系统，公司于2022年加入。
  - 低空经济 — [concept] 低空经济是指与低空飞行相关的经济活动。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - AI低空智能算法仓库 — [concept] aliases=AI智能算法仓库 新空安自研的算法集合，包含30多种AI识别算法，覆盖多个领域。
  - 目标检测 — [concept] AI算法模块，用于识别目标。
  - 行为分析 — [concept] AI算法模块，用于分析行为。
  - 环境识别 — [concept] AI算法模块，用于识别环境。
  - 一网多用 — [concept] 一种多部门共享资源和服务的模式，实现跨部门信息互联互通。
  - 一飞多用 — [concept] 在一次飞行任务中划分不同航段，配置不同算法，实现多种数据采集。
  - 一机多用 — [concept] 同一机场在不同时间段执行多种任务，提高设备使用效能。
  - 低空业务 — [concept] 面向低空全业务场景的业务领域
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 多元共享 — [concept] 平台功能概念，指多源共享
  - 实时算法 — [concept] 平台核心能力之一
  - 大模型 — [concept] 平台核心能力之一
  - 接处警平台 — [concept] aliases=接处警 接收警情并处置的流程，作为系统对接的对象。
  - 软件著作权 — [concept] 软件著作权，一种知识产权保护形式
  - 安全应急解决方案TOP50 — [concept] aliases=2024安全应急解决方案TOP50 德本智库评选的安全应急解决方案行业排名榜单。
  - 公安领域机器人典型应用 — [concept] aliases=公安领域机器人典型应用场景 公安部与工信部联合评选的公安领域机器人典型应用场景。
  - 软件产品证书 — [concept] 软件产品认证证书，证明软件产品的合法性和质量。
  - 大数据企业认证 — [concept] 大数据企业资质认证。
  - AI算法 — [concept] 人工智能算法
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 安徽低空经济领域重点创新成果 — [concept] 安徽省评选的低空经济领域重点创新成果，属于省级荣誉。
  - 官网:www.xinkongan.cn — [contact] aliases=官网 公开联系方式：官网=www.xinkongan.cn

---BEGIN DOCUMENT---
## 资质认证
软件著作权
质量体系、安全等级
软件产品证书
合作共建
统信、海光、鲲鹏、麒麟技术认证
大数据企业认证
# CORPORATE HONORS
企业荣誉
产品方案在大疆生态官网行业生态目录中
位列首位
产品方案在 2024 安全应急解决方案TOP50 中排行
第 6名
获安徽低空经济领域重点创新成果交警行业应用
唯一入选
产品应用场景荣获公安部与工信部联合颁发的公安领域机器人典型应用
前 10 名
## 02 产品技术PRODUCT TECHNOLOGY
一网多用 一机多用一飞多用 多元共享
低空警务一张图 一屏管全部多部门联勤联动 协调同空域作业
模块化功能组件 全流程线上化AI算法仓库 30+标准化算法
## 安全可信化
接警安全设置 飞行安全检测国产化适配 私有化本地部署
## 运维生态化
市场化服务体系 “1+N”运维网络政府购买服务 数据增值分成模式
## 新空安低空数智平台
Low-Altitude Digital Intelligence Platform
公司自主研发第三代“新空安低空数智平台”，建设AI低空智能算法仓库，集成多场景适配的目标检测、行为分析、环境识别等核心算法模块，可实现从设备管理、任务调度、数据采集到算法调用、智能分析的全流程闭环覆盖，为多领域解决方案落地提供核心技术载体，构建起完善的无人机行业应用生态系统。
研发团队潜心高质量行业大数据的获取、传输、处理及应用，擅长多场景、多环境、多视角、多目标的图像与视频处理技术，专攻特定目标的发现、检测和识别，为客户低空业务提供核心技术赋能。
## 低空智能场景化解决方案
空间智能：飞控+实时算法+大模型深度融合一飞多用：高效利用设备资源多元共享：支持统建、共建、融合共享
## 应急接警快速抵达
智能对接：可以自动对接接处警平台智能匹配：智能匹配最优机场，快速到达智能处置：针对现场情况提供智能处置助手
## 软硬组合一站式服务体系
设备全兼容，支持多部署模式与多网络环境一站式运维服务，远程诊断、升级、保养全流程保障全域态势一屏统管，飞行、设备、任务可视化管控
## 二、三维建模标注
快速生成二维影像 / 三维实景模型，还原真实场景模型上直接标注目标、测量数据，结果自动存档多期模型叠加对比，直观呈现变化，辅助研判
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
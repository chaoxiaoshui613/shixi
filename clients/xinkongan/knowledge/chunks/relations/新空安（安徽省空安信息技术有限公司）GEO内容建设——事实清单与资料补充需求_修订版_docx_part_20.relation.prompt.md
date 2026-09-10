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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 20]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 风云系统 — [product] aliases=风云 新空安平台发布的三大系统之一，用于多部门多设备跨区域联合行动。
  - 雷电系统 — [product] aliases=雷电 公司2021年发布的三大核心系统之一。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 多模态大模型 — [concept] 用于二次复核警情，精准过滤误报的大模型
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 联合行动 — [concept] 一种协同处置模式，可关联反制设备并支持一键反制。
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 大模型 — [concept] 平台核心能力之一
  - 软件著作权 — [concept] 软件著作权，一种知识产权保护形式
  - 基于低空高精度技术的交通事故全景还原系统 — [product] 基于低空高精度技术还原交通事故全景的系统软件。
  - 融合多模态大模型的异常检测处置平台 — [product] 融合多模态大模型进行异常检测与处置的平台软件。
  - 基于多机场共享协作的空域协同管理系统 — [product] 基于多机场共享协作的空域协同管理系统软件
  - 基于跨组织数据共享的低空资源管控系统 — [product] 基于跨组织数据共享的低空资源管控系统软件
  - 基于空中指挥调度的交通勤务管理系统 — [product] 基于空中指挥调度的交通勤务管理系统软件
  - 基于智能航拍技术的交通违规取证执法平台 — [product] 基于智能航拍技术进行交通违规取证执法的平台软件。
  - 新空安堤坝管涌识别系统 — [product] 新空安公司用于识别堤坝管涌的系统软件。
  - 新空安基于无人机图像识别技术的船舶识别算法软件 — [product] 新空安公司基于无人机图像识别技术进行船舶识别的算法软件。
  - 新空安基于无人机图像识别技术的人员识别算法软件 — [product] 新空安公司基于无人机图像识别技术进行人员识别的算法软件。
  - 新空安基于MQTT协议的航线管理系统 — [product] 新空安公司基于MQTT协议进行航线管理的系统软件。
  - 新空安基于国标GB28181协议的设备管理系统 — [product] 新空安公司基于国标GB28181协议进行设备管理的系统软件。
  - 新空安基于RABC模型的人员管理系统 — [product] 新空安公司基于RABC模型进行人员管理的系统软件。
  - 新空安基于无人机图像识别技术的车辆识别算法软件 — [product] 新空安公司基于无人机图像识别技术进行车辆识别的算法软件。
  - 新空安基于无人机图像识别技术的目标识别平台 — [product] 新空安公司基于无人机图像识别技术进行目标识别的平台软件。
  - 新空安基于无人机图像识别技术的烟火识别算法软件 — [product] 新空安公司基于无人机图像识别技术进行烟火识别的算法软件。
  - 新空安无人机管理联合行动-风云SE平台 — [product] 新空安公司无人机管理联合行动的风云SE平台软件。
  - 新空安无人机管理联合行动-风云政企平台 — [product] 新空安公司无人机管理联合行动的风云政企平台软件。
  - 新空安无人机管理接警侦查-雷电系统 — [product] 新空安公司无人机管理接警侦查的雷电系统软件。
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 烟火 — [concept] 烟火检测

---BEGIN DOCUMENT---
（文档开头）
上文：处填写“暂不公开”即可，不影响其他内容的整理。
**四、知识产权清单（★★）**
29项软件著作权的完整清单（**不需要证书扫描件**，提供以下文字信息即可）：
表格：序号 软件全称 登记号 开发完成日期 1 新空安云警系统 2026SR0610851 2026-05-20 2 融合多模态大模型的异常检测处置平台 2025SR1927750 2025-10-09 3 基于多机场共享协作的空域协同管理系统 2025SR1927367 2025-10-09 4 基于跨组织数据共享的低空资源管控系统 2025SR1927748 2025-10-09 5 新空安低空数智平台 2025SR1256062 2025-07-15 6 基于空中指挥调度的交通勤务管理系统 2025SR0169108 2025-01-24 7 基于智能航拍技术的交通违规取证执法平台 2025SR0159508 2025-01-23 8 基于低空高精度技术的交通事故全景还原系统 2025SR0159499 2025-01-23 9 新空安堤坝管涌识别系统 2025SR0127578 2025-01-20 10 新空安基于无人机图像识别技术的船舶识别算法软件 2024SR1882008 2024-11-25 11 新空安基于无人机图像识别技术的人员识别算法软件 2024SR1878687 2024-11-25 12 新空安基于MQTT协议的航线管理系统 2024SR1487232 2024-10-10 13 新空安基于国标GB28181协议的设备管理系统 2024SR1487242 2024-10-10 14 新空安基于RABC模型的人员管理系统 2024SR1483638 2024-10-09 15 新空安基于无人机图像识别技术的车辆识别算法软件 2024SR1461112 2024-09-30 16 新空安基于无人机图像识别技术的目标识别平台 2024SR1455593 2024-09-29 17 新空安基于无人机图像识别技术的烟火识别算法软件 2024SR1430963 2024-09-26 18 新空安无人机管理系统 2023SR1285817 2023-10-24 19 新空安无人机管理联合行动-风云SE平台 2023SR0818886 2023-07-06 20 新空安无人机管理联合行动-风云政企平台 2023SR0818885 2023-07-06 21 新空安无人机管理接警侦查-雷电系统 2023SR0796749 2023-07-0
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
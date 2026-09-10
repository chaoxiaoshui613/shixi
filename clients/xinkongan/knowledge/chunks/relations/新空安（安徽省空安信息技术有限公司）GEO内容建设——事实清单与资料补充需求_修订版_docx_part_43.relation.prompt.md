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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 43]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 新空安云警系统 — [product] aliases=云警系统 面向交警交管垂直应用的产品，融合无人机、AI、大数据与可视化技术，覆盖交通违法稽查、事故处置、隐患排查、拥堵监测等场景。
  - 新空安低空数智平台 — [product] aliases=Low-AltitudeDigitalIntelligencePlatform 警政融合一网统飞底座，第三代低空数智系统，构建一网多用、一机多用、一飞多用、多元共享的政务飞行新模式。
  - 多模态大模型 — [concept] 用于二次复核警情，精准过滤误报的大模型
  - 低空数智平台 — [product] 产品类别，新空安低空数智平台的类别
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 大模型 — [concept] 平台核心能力之一
  - 软件产品证书 — [concept] 软件产品认证证书，证明软件产品的合法性和质量。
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
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。

---BEGIN DOCUMENT---
（文档开头）
上文：机搭载第三方负载电子设备的销售。软件产品证书：皖RC-2021-0630、皖RC-2021-0631（2021-10-26颁发，有效期至2026-10-26）。
表格26：
列包括：序号、软件全称、登记号、开发完成日期。
序号为1；软件全称为新空安云警系统；登记号为2026SR0610851；开发完成日期为2026-05-20。
序号为2；软件全称为融合多模态大模型的异常检测处置平台；登记号为2025SR1927750；开发完成日期为2025-10-09。
序号为3；软件全称为基于多机场共享协作的空域协同管理系统；登记号为2025SR1927367；开发完成日期为2025-10-09。
序号为4；软件全称为基于跨组织数据共享的低空资源管控系统；登记号为2025SR1927748；开发完成日期为2025-10-09。
序号为5；软件全称为新空安低空数智平台；登记号为2025SR1256062；开发完成日期为2025-07-15。
序号为6；软件全称为基于空中指挥调度的交通勤务管理系统；登记号为2025SR0169108；开发完成日期为2025-01-24。
序号为7；软件全称为基于智能航拍技术的交通违规取证执法平台；登记号为2025SR0159508；开发完成日期为2025-01-23。
序号为8；软件全称为基于低空高精度技术的交通事故全景还原系统；登记号为2025SR0159499；开发完成日期为2025-01-23。
序号为9；软件全称为新空安堤坝管涌识别系统；登记号为2025SR0127578；开发完成日期为2025-01-20。
序号为10；软件全称为新空安基于无人机图像识别技术的船舶识别算法软件；登记号为2024SR1882008；开发完成日期为2024-11-25。
序号为11；软件全称为新空安基于无人机图像识别技术的人员识别算法软件；登记号为2024SR1878687；开发完成日期为2024-11-25。
序号为12；软件全称为新空安基于MQTT协议的航线管理系统；登记号为2024SR1487232；开发完成日期为2024-10-10。
序号为13；软件全称为新空安基于国标GB28181协议的设备管理系统；登记号为2024SR1487242；开发完成日期为2024-10-10。
序号为14；软件全称为新空安基于RABC模型的人员管理系统；登记号为2024SR1483638；开发完成日期为2024-10-09。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
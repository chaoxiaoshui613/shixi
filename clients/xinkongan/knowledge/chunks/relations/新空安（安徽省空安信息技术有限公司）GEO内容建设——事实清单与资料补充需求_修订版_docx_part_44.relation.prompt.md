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

Document: 新空安（安徽省空安信息技术有限公司）GEO内容建设——事实清单与资料补充需求_修订版.docx [part 44]

Known glossary terms (extract relations ONLY between these):
  - 新空安 — [product] aliases=NEWAIRSAFETY,安徽省空安信息技术有限公司,新空安平台 安徽省空安信息技术有限公司的品牌名称，提供无人机管理平台及低空算法等产品与服务。
  - 风云系统 — [product] aliases=风云 新空安平台发布的三大系统之一，用于多部门多设备跨区域联合行动。
  - 雷电系统 — [product] aliases=雷电 公司2021年发布的三大核心系统之一。
  - 无人机 — [concept] 无人机是一种无人驾驶的飞行器。
  - 联合行动 — [concept] 一种协同处置模式，可关联反制设备并支持一键反制。
  - 新空安无人机管理平台 — [product] aliases=新空安无人机管理系统,无人机管理平台,无人机管理系统 新空安公司的无人机管理平台，被大疆行业应用官网生态方案目录收录。
  - 新空安基于RABC模型的人员管理系统 — [product] 新空安公司基于RABC模型进行人员管理的系统软件。
  - 新空安基于无人机图像识别技术的车辆识别算法软件 — [product] 新空安公司基于无人机图像识别技术进行车辆识别的算法软件。
  - 新空安基于无人机图像识别技术的目标识别平台 — [product] 新空安公司基于无人机图像识别技术进行目标识别的平台软件。
  - 新空安基于无人机图像识别技术的烟火识别算法软件 — [product] 新空安公司基于无人机图像识别技术进行烟火识别的算法软件。
  - 新空安无人机管理联合行动-风云SE平台 — [product] 新空安公司无人机管理联合行动的风云SE平台软件。
  - 新空安无人机管理联合行动-风云政企平台 — [product] 新空安公司无人机管理联合行动的风云政企平台软件。
  - 新空安无人机管理接警侦查-雷电系统 — [product] 新空安公司无人机管理接警侦查的雷电系统软件。
  - 新空安无人机管理智能巡检-智飞系统 — [product] 新空安公司无人机管理智能巡检的智飞系统软件。
  - 新空安无人机联合行动人员APP — [product] 新空安公司无人机联合行动的人员APP软件。
  - 新空安无人机联合行动软件 — [product] 新空安公司的无人机联合行动软件。
  - 新空安无人机特勤协作APP — [product] 新空安公司无人机特勤协作的APP软件。
  - 新空安无人机接警侦查软件 — [product] 新空安公司的无人机接警侦查软件。
  - 新空安无人机飞行服务管理软件 — [product] 新空安公司的无人机飞行服务管理软件。
  - 新空安无人机飞行服务采购软件 — [product] 新空安公司的无人机飞行服务采购软件。
  - 新空安无人机飞行服务审批软件 — [product] 新空安公司的无人机飞行服务审批软件。
  - 新空安平台 — [product] aliases=新空安 新空安公司的无人机管理平台。
  - 智飞系统 — [product] 新空安推出的智能巡检系统。
  - 烟火 — [concept] 烟火检测

---BEGIN DOCUMENT---
（文档开头）
上文：期为2024-10-10。
序号为14；软件全称为新空安基于RABC模型的人员管理系统；登记号为2024SR1483638；开发完成日期为2024-10-09。
序号为15；软件全称为新空安基于无人机图像识别技术的车辆识别算法软件；登记号为2024SR1461112；开发完成日期为2024-09-30。
序号为16；软件全称为新空安基于无人机图像识别技术的目标识别平台；登记号为2024SR1455593；开发完成日期为2024-09-29。
序号为17；软件全称为新空安基于无人机图像识别技术的烟火识别算法软件；登记号为2024SR1430963；开发完成日期为2024-09-26。
序号为18；软件全称为新空安无人机管理系统；登记号为2023SR1285817；开发完成日期为2023-10-24。
序号为19；软件全称为新空安无人机管理联合行动-风云SE平台；登记号为2023SR0818886；开发完成日期为2023-07-06。
序号为20；软件全称为新空安无人机管理联合行动-风云政企平台；登记号为2023SR0818885；开发完成日期为2023-07-06。
序号为21；软件全称为新空安无人机管理接警侦查-雷电系统；登记号为2023SR0796749；开发完成日期为2023-07-04。
序号为22；软件全称为新空安无人机管理智能巡检-智飞系统；登记号为2023SR0796752；开发完成日期为2023-07-04。
序号为23；软件全称为新空安无人机联合行动人员APP；登记号为2023SR0153524；开发完成日期为2023-01-29。
序号为24；软件全称为新空安无人机联合行动软件；登记号为2023SR0153525；开发完成日期为2023-01-29。
序号为25；软件全称为新空安无人机特勤协作APP；登记号为2023SR0153522；开发完成日期为2023-01-29。
序号为26；软件全称为新空安无人机接警侦查软件；登记号为2023SR0142088；开发完成日期为2023-01-28。
序号为27；软件全称为新空安无人机飞行服务管理软件；登记号为2022SR0846095；开发完成日期为2022-06-24。
序号为28；软件全称为新空安无人机飞行服务采购软件；登记号为2022SR0813464；开发完成日期为2022-06-22。
序号为29；软件全称为新空安无人机飞行服务审批软件；登记号为2022SR0795444；开发完成日期为2022-06-21。
---END DOCUMENT---

Extract concept relations. Return ONLY valid JSON per the schema.
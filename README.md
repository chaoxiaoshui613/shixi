# doc2geo — Generative Engine Optimization Content Engine

将客户技术文档自动转化为 AI 搜索引擎优化的内容资产。它从原始文档解析出发，经过术语抽取、事实三元组抽取、概念关系抽取、知识图谱缺口检测与补齐、AI 关系审计与修复，最终导出为 Neo4j 知识图谱和 Milvus RAG 向量库，并支持基于知识图谱的文章生成与评估。

## 三层架构

### Layer 1: 确定性文档解析

纯 Python 解析管道，无 LLM 参与。将原始文档转化为结构化 JSON。

- 支持格式：.docx, .pdf, .pptx, .xlsx, .md, .txt, .png, .jpg, .jpeg
- MinerU 3.4.5 可作为 PDF/DOCX/PPTX/XLSX/图片 的后端解析器；图片（PNG/JPG/JPEG）自动使用 OCR 模式
- 输出：text_sections.json, parameters.json, document_outline.json, ingest_summary.json

### Layer 2: LLM 编排层

- 术语抽取：从文档中提取行业术语、黑话、缩写、产品名
- 事实三元组抽取：从文档中提取 subject-predicate-object 事实
- 概念关系抽取：抽取实体间的语义关系
- 知识缺口检测：识别图谱中的结构性缺口
- AI 缺口补齐：使用 LLM 自动补齐知识图谱缺口
- AI 关系审计：跨模型审核 AI 生成的关系边
- 关系修复：为被拒绝的关系生成受约束的修复候选
- 修复终审：二次审核修复候选边
- CSV 导出与 Neo4j 导入
- Milvus RAG 构建
- 文章生成与评估（生成文章中禁止暴露知识图谱结构表述，需将关系内化为自然语言技术描述）

### Layer 3: 文章生成与 MCP 服务

- **文章生成**：`article_generator/generate.py`，读取 .md 提示词 + MCP 知识图谱工具（read-cypher），通过 DeepSeek API 自主调用知识图谱生成文章
- **MCP 服务层**：独立于 pipeline，提供知识图谱 Cypher 查询、RAG 向量检索、爬取数据混合检索等工具，供 WorkBuddy/Codex 等客户端连接使用
- **可视化**：FastAPI + D3.js 知识图谱可视化界面

## Pipeline 步骤（完整 13 步）

pipeline.py 中的 build_steps 函数定义了以下步骤（按顺序）：

1. **ingest**: 解析 raw_docs 中的文档，生成结构化 JSON
   - 命令: `python -m ingest.cli --client-dir <dir>`
   - 输出: document_outline.json, ingest_summary.json, text_sections.json, parameters.json

2. **validate**: 校验解析结果质量（optional）
   - 命令: `python -m ingest.cli --client-dir <dir> --validate`

3. **terms**: 抽取术语表
   - 命令: `python -m ingest.term_extraction.orchestrator --client-dir <dir> --execute --resume`
   - 输出: term_glossary.json
   - 关键设计：
     - 自包含 prompt（文档文本内联在 prompt 中）
     - **标题结构分析 + 主题分组切片**（与 facts/relations 共用逻辑）：
       - `_analyze_heading_structure()` 先对全文标题做 LLM 分析，判断哪些是主题标题（产品名、公司名、章节主标题），哪些是子标题（产品参数、技术特点等）
       - LLM 返回 `heading_groups` 映射（主题→子标题列表），而非扁平集合
       - `_group_by_llm_mapping()` 按映射分组：遇到主题标题切换当前主题，子标题直接归入当前主题（不依赖子标题→主题字典查找，避免重复子标题覆盖）
       - 子标题渲染时加 `[上下文: {topic}]` 前缀，让 LLM 知道参数属于哪个产品
       - LLM 不可用时回退到规则：重复出现的标题为子标题、无内容的非重复标题为主题边界
       - `_is_real_heading()` 过滤被解析器误判的假标题（如 `*单位:mm`）
     - 按 source_file 聚合，再按 --max-chars（默认 2000）自动拆分
     - 超过限制的 part 会递归拆成 subpart
     - 单文档失败不影响 Pipeline 继续执行
     - JSON 恢复处理 reasoning 模型截断输出
     - `--resume` 跳过已处理文档；`--force` 强制忽略缓存重新调用 LLM

4. **facts**: 抽取事实三元组并生成 knowledge_graph.json
   - 命令: `python -m ingest.fact_extraction.orchestrator --client-dir <dir> --execute --resume`
   - 关键设计：
     - 直接 LLM API 调用（ingest/llm/client.py，零依赖 stdlib only，OpenAI 兼容）
     - **标题结构分析 + 主题分组切片**（与 terms/relations 共用逻辑）：
       - 与 terms 阶段相同的 `_analyze_heading_structure()` + `_group_by_llm_mapping()` 逻辑
       - 子标题加 `[上下文: {topic}]` 前缀，保证 LLM 知道参数属于哪个产品
       - max_chars 默认 1000，比 terms 更细的粒度
     - 先按 source_file 聚合，渲染 section/paragraph/table 为连续文本
     - **section 超长拆分**：单个 section 超过 max_chars 时层层递进：
       1. 整段 ≤ max_chars → 直接返回
       2. 按 paragraph 累积 → 超限时关闭当前 body_chunk
       3. 单个 paragraph 仍超限 → `_split_text()` 按行→句子→硬切
       4. `_merge_overlap()` → 前一个 chunk 尾部 80 字作为"上文：…"前缀加入下一个 chunk
     - 每个 chunk 只匹配当前片段中出现的术语作为 subject 候选
     - **主体实体自动注入**：`_detect_primary_entity()` 通过文档频率×5 + 中文名含"公司"+10 等评分自动识别客户公司实体，即使文档未显式提及公司名也强制注入到实体列表中，使使命/愿景/价值观等隐含属性能关联到公司
     - **实体池锁定**：术语阶段为唯一实体入口；事实阶段不可创建新实体，仅允许为显式联系方式（如"咨询热线:400-999-8488"）创建 contact 实体
     - `term_glossary.json` 作为纯术语快照保留，事实/关系阶段不覆写
     - 失败的 chunk 递归拆小重试（深度限制 3 层）
     - 断点续跑：.fact.response.json 缓存，--resume 跳过已处理；--force 忽略缓存重新调用 LLM

5. **relations**: 抽取概念关系并合并进 knowledge_graph.json
   - 命令: `python -m ingest.relation_extraction.orchestrator --client-dir <dir> --execute --resume`
   - 6 种关系类型：is_a, depends_on, enhances, competes_with, synonym_of, part_of
   - **标题结构分析 + 主题分组切片**（与 terms/facts 共用逻辑）：
     - 与 terms/facts 阶段相同的 `_analyze_heading_structure()` + `_group_by_llm_mapping()` 逻辑
     - 子标题加 `[上下文: {topic}]` 前缀
     - max_chars 默认 1000（CLI 可覆盖到 4000）
   - section 超长拆分 + 80 字 overlap + 递归拆小（与 facts 相同）
   - 少于两个实体的 chunk 直接跳过
   - 断点续跑：.relation.response.json 缓存，--resume 跳过已处理；--force 忽略缓存重新调用 LLM

6. **gaps**: 检测知识缺口并生成 knowledge_gaps.json
   - 命令: `python -m ingest.gap_detection.orchestrator --client-dir <dir>`
   - 结构性缺口类型：missing_definition, missing_variant, no_semantic_relations, low_connectivity, orphan_entity
   - 优先级顺序：missing_definition > orphan_entity > no_semantic_relations > low_connectivity > missing_variant

7. **fill_gaps**（optional）: 使用 LLM 自动补齐知识图谱缺口
   - 命令: `python -m ingest.kg_construction.fill_gaps --client-dir <dir> --api-key <key> --base-url <url> --model <model> --gap-scope core`
   - 补齐范围：`core` 只处理优先级 0-2（missing_definition、orphan_entity、no_semantic_relations）；`all` 处理优先级 0-4（额外包含 low_connectivity、missing_variant）
   - 默认推荐 `core`：优先补定义、孤立实体、缺少语义关系；连接度过低和别名缺失属于成本更高、边际收益更低的增强项
   - 每 10 个 gap 保存 checkpoint（knowledge_graph_enhanced_partial.json）
   - 模型回退：支持逗号分隔的模型列表
   - 原始文件只读：knowledge_graph.json 永不修改，所有变更写入 knowledge_graph_enhanced.json
   - AI 生成的观察用 `定义(补齐):` 或 `变体(补齐):` 前缀
   - AI 生成的边必须包含 confidence: "ai_generated"

8. **audit_relations**（optional）: 审核 AI 补齐的关系边
   - 命令: `python -m ingest.kg_construction.audit_relations --client-dir <dir> --api-key <key> --base-url <url> --model <model>`
   - 只审核 confidence == "ai_generated" 的边（定义和别名的幻觉率 <5%，不需要审计）
   - 跨模型审核：用不同于生成时的模型来审核
   - 审计结果直接写入 knowledge_graph_enhanced.json 的边对象上（audit_verdict: "pass"|"reject"）
   - 使用 urllib.request 直接调用 OpenAI 兼容 API

9. **repair_relations**（optional）: 为审核拒绝的补齐关系生成受约束的修复候选
   - 命令: `python -m ingest.kg_construction.repair_relations --client-dir <dir> --api-key <key> --base-url <url>`
   - 被拒绝的边永不被覆盖，只能反转端点方向和/或改变关系类型
   - 修复候选标记为 audit_verdict: "pending"，等待二次审核
   - 允许的关系类型有固定白名单（VALID_RELATIONS）
   - 修复候选必须有唯一的 candidate_id

10. **audit_repairs**（optional）: 二次审核修复候选边
    - 命令: `python -m ingest.kg_construction.audit_relations --client-dir <dir> --only-pending --api-key <key> --base-url <url> --model <model>`
    - 跨模型循环：模型A补齐 → 模型B审计与修复 → 模型A终审
    - 只有通过的修复边才最终保留

11. **merge_export**: 导出 entities.csv 和 edges.csv
    - 命令: `python -m ingest.kg_construction.merge_and_export --client-dir <dir>`
    - 自动检测 knowledge_graph_enhanced.json → 回退到 knowledge_graph.json
    - 可合并 legacy knowledge_gaps_filled.json（Tavily 搜索结果）
    - reject 和 pending 的边不会导出

12. **neo4j_import**（optional）: 将知识图谱 CSV 导入 Neo4j
    - 命令: `python -m ingest.kg_construction.import_to_neo4j --uri <uri> --user <user> --password <pwd> --client-dir <dir>`
    - 按 client_id 逻辑隔离，只清空当前客户的数据
    - 自动创建索引和关系

13. **rag**（optional）: 基于 text_sections.json 构建 Milvus RAG collection
    - 命令: `python -m ingest.rag_build.build_rag --client-dir <dir> --milvus-host <host> --milvus-port <port>`
    - 使用 BAAI/bge-base-zh 生成 embedding
    - IVF_FLAT 索引 + COSINE 相似度
    - 按客户隔离（collection 名随客户目录名生成）
    - 支持整库重建和增量复用

## 标题结构分析与切片逻辑

terms/facts/relations 三个抽取阶段共用同一套标题分析和切片逻辑，确保 LLM 在处理每个 chunk 时能正确理解内容归属关系。

### 为什么需要标题分析

MinerU 和其他解析器提取文本时，所有标题通常被压平成同一 `level`（如 `level=2`），丢失了层级关系。例如产品手册中"E101一体式电涡流传感器"（主题标题）和"产品参数"（子标题）都是 level=2，但它们的语义层级不同。标题分析通过 LLM 或规则恢复这种层级关系。

### 流程

```
按 source_file 分组
    ↓
_analyze_heading_structure()  ← 对全文标题做整体分析
    ├─ LLM 路径（优先）：_llm_classify_topic_headings()
    │   - 把标题列表 + 段落数/表格行数 发给 LLM
    │   - LLM 返回 heading_groups 映射：[{"topic": "产品A", "subheadings": ["产品参数", "技术特点"]}]
    │   - prompt 要求：大多数标题只有少数是主题标题；带层级编号的标题（如 3.1）通常是子标题
    │   - 有缓存避免重复调用
    └─ 规则回退（LLM 不可用时）：
        - _detect_recurring_headings()：出现 ≥2 次的标题是子标题
        - _is_real_heading()：过滤假标题（如 `*单位:mm`）
        - 无内容的非重复标题是主题边界
    ↓
_group_by_llm_mapping()  ← 按映射分组
    - 遇到主题标题 → 切换当前主题，主题标题 section 加入新分组
    - 遇到子标题 → 归入当前主题（不查字典，避免重复子标题覆盖）
    - 孤儿子标题（主题标题之前）→ 查 sub_to_topic 映射尝试归属
    ↓
_build_doc_chunks()  ← 按分组渲染并累积
    - 子标题渲染时加 [上下文: {topic}] 前缀
    - 累积到 max_chars 时关闭 chunk
    ↓
_section_chunks()  ← section 超长时拆分
    1. 整段 ≤ max_chars → 直接返回
    2. 按 paragraph 累积 → 超限时关闭
    3. 单个 paragraph 仍超限 → _split_text()：按行→句子→硬切
    4. _merge_overlap() → 前 chunk 尾部 80 字作为"上文：…"前缀
```

### 各阶段参数对比

| 参数 | term_extraction | fact_extraction | relation_extraction |
|------|----------------|----------------|-------------------|
| 标题结构分析 | ✅ LLM + 规则回退 | ✅ LLM + 规则回退 | ✅ LLM + 规则回退 |
| max_chars | 2000 | 1000 | 1000（CLI 可覆盖到 4000） |
| overlap_chars | 无 | 80 | 80 |
| 递归拆小深度 | ≤2 | ≤3 | ≤3 |
| 拆小后过滤 | 无 | 无 | 实体<2 的子 chunk 丢弃 |

### 上下文传递机制

| 场景 | 机制 |
|------|------|
| 同一 section 超长拆分 | 80 字 overlap："上文：…"前缀 |
| 同主题组内子标题 | `[上下文: E101一体式电涡流传感器]` 前缀 |
| 不同主题组之间 | 无 overlap（合理，不同产品间不需要衔接） |

### `--force` 与缓存

- `--resume` 单独使用：复用 `.response.json` 缓存文件，跳过已处理的 chunk
- `--force`：不仅让 pipeline 不跳过步骤，还让 term/fact/relation 三个模块忽略缓存文件，强制重新调用 LLM
- 适用于修改了 system prompt 或标题分析逻辑后需要重新生成所有响应的场景

## Agent Supervisor 模式（ingest.agent）

除了直接运行 pipeline，还提供了一个 Supervisor Agent，可以自动诊断失败、安全重试、甚至调用外部 AI 工具修复代码问题。

```powershell
python -m ingest.agent --client-dir <dir> --mode safe
```

- 三种模式：
  - observe: 只观察不操作
  - safe: 安全重试（默认）
  - auto: 自动修复
- 诊断流程：规则优先诊断 → (可选) LLM 二次诊断 → 策略决策 → 执行修复 → 验证
- 可识别的失败类型：依赖缺失、配置缺失、编码错误、临时文件、LLM 瞬态失败、连接失败、嵌入模型缺失、修复状态过期、Neo4j 未解析边、代码错误
- 可选的 LLM 诊断器：作为规则诊断的第二意见
- 可选的外部修复：--allow-claude（Claude CLI）、--allow-pi（Pi Agent）
- Pi Agent 实时输出：invoke_pi 使用 Popen + 独立线程逐行流式输出 stdout/stderr，运行过程中可实时查看流水线进度

## 项目结构

```
ingest/
├── __init__.py
├── cli.py                      # Layer 1 文档解析入口
├── models.py                   # ParsedDoc, Section, Table 数据类
├── outline.py                  # 跨文档目录索引
├── quality.py                  # 解析质量评估
├── validate.py                 # 输出校验
├── section_text.py             # section/表格渲染为文本的辅助函数
├── entity_resolution.py        # 实体解析（别名提取、ID规范化、引用解析）
├── extraction_input.py         # 抽取输入准备
├── conflict_resolution.py      # 增量更新冲突解决（确定性边冲突 + LLM 语义冲突检测）
├── incremental_update.py       # 增量更新编排器（新文档解析 → resume 抽取 → 冲突解决 → 全图重分析）
├── pipeline.py                 # 端到端 pipeline 编排器
├── document_routing/           # 文档路由分发（full/brief 模式，LLM 判断文档是否需摘要）
├── parsers/
│   ├── __init__.py             # 解析器注册 + MinerU 集成
│   ├── docx_parser.py          # .docx 解析（python-docx）
│   ├── pdf_parser.py           # .pdf 解析（PyMuPDF + pdfplumber）
│   ├── pptx_parser.py          # .pptx 解析（python-pptx）
│   ├── xlsx_parser.py          # .xlsx 解析（openpyxl）
│   ├── md_parser.py            # .md/.markdown 解析
│   ├── txt_parser.py           # .txt 解析（纯文本透传为单个 section）
│   └── mineru_adapter.py       # MinerU 后端适配器
├── term_extraction/            # Phase: 术语抽取
│   ├── models.py               # Term, Glossary 数据类
│   ├── orchestrator.py         # 编排器（prompt 构建 + LLM 执行 + 去重）
│   ├── prompts.py              # 系统提示词模板
│   └── service.py              # 解析/去重/持久化
├── fact_extraction/            # Phase: 事实三元组抽取
│   ├── models.py               # GraphEntity, GraphEdge, KnowledgeGraph
│   ├── orchestrator.py         # 编排器（文档聚合 + 分块 + 递归拆小）
│   └── service.py              # 图谱加载/保存/去重/JSON恢复
├── relation_extraction/        # Phase: 概念关系抽取
│   ├── orchestrator.py         # 编排器
│   └── service.py              # 实体解析/JSON解析
├── gap_detection/              # Phase: 知识缺口检测
│   ├── models.py               # KnowledgeGap, ClientQuestion, GapReport
│   ├── orchestrator.py         # 编排器
│   └── service.py              # 结构性检测/LLM prompt/问题生成
├── kg_construction/            # Phase: 知识图谱构建
│   ├── fill_gaps.py            # LLM 自动补齐缺口
│   ├── fill_gaps_v2.py         # fill_gaps 的 PROJECT_ROOT 修正版
│   ├── audit_relations.py      # AI 关系审计（支持 --only-pending）
│   ├── repair_relations.py     # 受约束的关系修复
│   ├── merge_and_export.py     # 合并导出 CSV
│   ├── merge_runs.py           # 多轮运行结果合并
│   ├── import_to_neo4j.py      # Neo4j 导入
│   ├── visualization.py        # FastAPI 可视化后端
│   ├── kg_viewer.html          # D3.js 可视化前端
│   ├── query.py                # Neo4j 图谱统计查询
│   └── build_chroma.py         # Chroma 向量库构建（旧版）
├── rag_build/                  # Phase: Milvus RAG 构建
│   ├── build_rag.py            # Milvus RAG 构建
│   └── test_rag.py             # RAG 检索交互测试
├── article_generation/         # Phase: 文章生成与评估
│   ├── generate.py             # 两步文章生成（知识图谱骨架 + Milvus RAG 润色）
│   ├── evaluate.py             # 文章质量评估
│   ├── verify_fact.py          # 事实校验
│   └── extract_topic.py        # 从原文提取实体密集型摘要
├── agent/                      # Pipeline Supervisor Agent
│   ├── __init__.py
│   ├── __main__.py             # 入口
│   ├── main.py                 # CLI 参数解析
│   ├── supervisor.py           # 编排循环（运行→诊断→修复→重试→验证）
│   ├── diagnostics.py          # 规则诊断器
│   ├── llm_diagnoser.py        # LLM 二次诊断器
│   ├── policy.py               # 策略守卫（决定是否允许修复动作）
│   ├── repair.py               # 修复执行器
│   ├── validation.py           # 修复后验证
│   ├── models.py               # AgentConfig, Diagnosis, PolicyDecision 等数据类
│   └── report.py               # Agent 报告生成
└── llm/
    └── client.py               # 零依赖 OpenAI 兼容 HTTP 客户端

clients/{name}/
├── raw_docs/                  # 源文档
├── manual_updates/            # 增量更新用（新文档放这里，自动复制到 raw_docs）
└── knowledge/                 # 结构化输出
    ├── document_outline.json
    ├── ingest_summary.json
    ├── knowledge_graph.json           # 原始知识图谱（只读）
    ├── knowledge_graph_enhanced.json  # LLM 补齐后的图谱
    ├── knowledge_graph_enhanced_partial.json  # 断点续跑检查点
    ├── knowledge_graph_repair_report.json  # 修复报告
    ├── term_glossary.json             # 术语表
    ├── knowledge_gaps.json            # 缺口报告 + 问题
    ├── .pipeline_state.json           # pipeline 状态
    ├── .pipeline_logs/                # 步骤日志
    ├── chunks/
    │   ├── text_sections.json
    │   ├── parameters.json
    │   ├── prompts/                   # 术语抽取 prompt 缓存
    │   ├── facts/                     # 事实抽取 prompt 缓存
    │   │   ├── *.fact.prompt.md
    │   │   └── *.fact.response.json
    │   ├── relations/                 # 关系抽取 prompt 缓存
    │   │   ├── *.relation.prompt.md
    │   │   └── *.relation.response.json
    │   └── gaps/                      # 缺口检测缓存
    └── import/
        ├── entities.csv               # 导出的实体 CSV
        └── edges.csv                  # 导出的关系 CSV

scripts/                         # 辅助脚本与数据
├── KG_Supplementary_Materials/  # 行业参考材料
├── original_article.txt         # 原文（用于文章生成与评估）
├── topic.txt                    # 实体密集型摘要
├── testapi.py                   # 本地 LLM API 调用测试
├── term_extraction_cli.py       # 术语抽取命令行工具
├── export_enhanced.py           # 精简版导出（支持 --filter-reject）
└── export_neo4j.py              # 备用 Neo4j 导出工具

article_generator/               # 文章生成（DeepSeek + MCP 知识图谱）
├── generate.py                  # 提示词 + MCP 工具，DeepSeek 自主调用生成文章
├── prompt_example.md            # 提示词示例
└── requirements.txt

mcp_server/                      # doc2geo MCP 服务（RAG + KG 查询）
├── server.py                    # FastMCP 服务端（search_rag, query_kg, list_clients）
└── requirements.txt

crawl_mcp_server.py              # 爬取数据 MCP 服务（混合检索：向量 + BM25）
import_crawl.py                  # 爬取数据导入 Milvus 向量数据库
test_crawl_mcp.py                # 爬取数据 MCP 本地测试脚本
delete_clients.py                # 交互式 Neo4j client_id 管理工具（列出/删除）
compare_kg.py                    # 两个知识图谱的定量对比
compare_terms.py                 # 两次术语抽取结果的对比
merge_kg.py                      # 合并两个知识图谱

crawl_web/                       # 网页爬取与报告生成
├── crawl_report.py              # 爬取报告生成器
└── reports_md/                  # 爬取报告 Markdown 输出

combined_mcp/                     # 合并 MCP 服务（单进程 9 工具，共享 Neo4j/Milvus/BGE 连接）
├── server.py                    # FastMCP 服务端（get_schema, read/write_cypher, list_clients, get_client_summary, query_kg, search_rag, search_crawl, list_crawl）
└── requirements.txt

docker-build/                     # Docker 单容器部署（MCP :8500 + 可视化 :8501）
├── server.py                    # 合并 MCP 服务（11 工具，含 insert/delete/export/count_rag）
├── visualization.py             # 知识图谱可视化 FastAPI 后端
├── kg_viewer.html               # D3.js 图谱前端页面
├── start.sh                     # 容器启动脚本（同时启动 MCP + 可视化）
├── Dockerfile                   # 镜像构建文件（python:3.14-slim，离线 wheel 安装）
├── docker-compose.yml           # Docker Compose 编排
├── wheels/                      # 预下载的 wheel 包（内网离线安装）
└── README.md                    # Docker 部署说明

doc2geo-versioned-update/        # 知识图谱版本化变更日志（delta 操作审计追踪）
└── logs/                        # 按日期记录的 KG 变更操作（如删除产品线节点）

configs/                         # 配置文件
docs/                            # 项目文档
knowledge-gap-assessment/        # 知识缺口评估工具
sources/                         # 原始材料源目录
```

## 环境

- Python 3.12+（MinerU 需要 Python 3.10/3.11）
- 包管理：`uv` 或 `pip`
- 依赖：见 requirements.txt
- 外部服务：Neo4j 5.x, Milvus 2.x
- MinerU 服务：3.4.5，部署于 svr187（双 GTX 1070 Ti GPU 加速）
- Embedding 模型：BAAI/bge-base-zh

### MinerU 服务详情

- 版本：MinerU 3.4.5
- 部署：svr187（192.168.77.187），双 GTX 1070 Ti GPU 加速
- API 端点：`http://192.168.77.187:8001/file_parse`（nginx 负载均衡，双副本 :8003 和 :8004）
- 健康检查：`GET http://192.168.77.187:8001/health`
- Swagger 文档：`http://192.168.77.187:8001/docs`
- 调用模式：
  - 同步模式：`POST /file_parse` 等待解析完成
  - 异步模式：`POST /tasks` 适用于大文档
- 大文档建议：≤50 页直接提交；>50 页客户端分片提交（每片 20-50 页）
- 重试策略：
  - HTTP 409（任务失败，如 CUDA OOM）和 5xx 错误：延迟 45s 重试，最多 3 次
  - HTTP 400/422（请求格式错误）不重试
- 环境变量：`DOC2GEO_MINERU_RETRIES`（默认 3）、`DOC2GEO_MINERU_RETRY_DELAY`（默认 45）
- 注：10.0.0.15 为 VPN 内网 IP，192.168.77.187 为同一台机器的局域网地址

## 一键执行完整流程

`ingest.pipeline` 将所有阶段串联成一个可恢复的端到端流程：

```text
输入材料目录
  → raw_docs 同步
  → 文档解析与校验
  → 术语抽取
  → 事实三元组抽取
  → 概念关系抽取
  → 知识缺口检测
  → AI 补齐图谱缺口（可选）
  → 审核 AI 补齐关系（可选）
  → 修复被拒绝的关系（可选）
  → 修复终审（可选）
  → 图谱 CSV 导出
  → Neo4j 知识图谱导入（可选）
  → Milvus RAG 构建（可选）
```

首次运行前，从 `.env.example` 创建项目根目录的 `.env`：

```powershell
Copy-Item .env.example .env
```

将客户材料目录、客户端目录、LLM 和 Milvus 配置填入 `.env`。术语阶段通过 Claude CLI 执行；事实、关系和语义缺口阶段通过 OpenAI 兼容 API 执行。

```dotenv
DOC2GEO_CLIENT_DIR=clients/new_client
DOC2GEO_INPUT_DIR=E:\materials\new_client
DOC2GEO_API_URL=http://你的 OpenAI-compatible 服务地址:端口
DOC2GEO_API_KEY=...
DOC2GEO_MODEL=...
DOC2GEO_USE_MINERU=required
DOC2GEO_MINERU_COMMAND=mineru
DOC2GEO_MINERU_API_URL=http://192.168.77.187:8001
DOC2GEO_MINERU_RETRIES=3
DOC2GEO_MINERU_RETRY_DELAY=45
DOC2GEO_MILVUS_HOST=192.168.77.187
DOC2GEO_MILVUS_PORT=19530
DOC2GEO_RAG_REBUILD=false
DOC2GEO_IMPORT_NEO4J=false
DOC2GEO_NEO4J_URI=bolt://192.168.77.187:7687
DOC2GEO_NEO4J_USER=neo4j
# DOC2GEO_NEO4J_PASSWORD=...
DOC2GEO_FILL_GAPS=false
# DOC2GEO_GAP_FILL_API_KEY=...
DOC2GEO_GAP_FILL_MODEL=qwen-plus
DOC2GEO_GAP_FILL_SCOPE=core

# LLM reasoning control:
# auto/default = do not send provider-specific thinking options
# none         = disable thinking, best for JSON extraction
# high/max     = enable thinking with provider reasoning_effort
DOC2GEO_TERM_REASONING_EFFORT=none
DOC2GEO_FACT_REASONING_EFFORT=none
DOC2GEO_RELATION_REASONING_EFFORT=none
DOC2GEO_GAP_DETECTION_REASONING_EFFORT=auto
DOC2GEO_FILL_GAPS_REASONING_EFFORT=auto
DOC2GEO_AUDIT_RELATIONS_REASONING_EFFORT=auto
DOC2GEO_REPAIR_RELATIONS_REASONING_EFFORT=none

DOC2GEO_AUDIT_RELATIONS=false
```

随后只需运行：

```powershell
python -m ingest.pipeline
```

每个阶段的执行状态会写入 `clients/{name}/knowledge/.pipeline_state.json`，标准输出会写入 `clients/{name}/knowledge/.pipeline_logs/{step}.log`。任一步骤失败后，修复配置、代码或服务问题，再执行同一条命令即可：已经成功且产物仍存在的步骤会跳过，流程会从失败步骤继续。

```powershell
# 失败后继续
python -m ingest.pipeline

# 从某一步开始重跑；--force 表示该步骤及其后续步骤不复用总控完成状态
python -m ingest.pipeline --from-step facts --force

# 只执行解析与校验，不调用 LLM
python -m ingest.pipeline --no-execute-ai
```

可选参数：

- `--skip-rag`：不构建 Milvus RAG
- `--skip-gaps`：不生成知识缺口报告
- `--structural-gaps-only`：只做零成本的结构性缺口检测
- `DOC2GEO_USE_MINERU=required`：PDF/DOCX/PPTX/XLSX/图片优先使用 MinerU 后端解析（图片自动 OCR 模式）；MD 继续使用内置 parser
- `DOC2GEO_MINERU_API_URL`：MinerU API 地址（默认 `http://192.168.77.187:8001`）
- `DOC2GEO_MINERU_RETRIES`：MinerU HTTP 409/5xx 错误重试次数（默认 3）
- `DOC2GEO_MINERU_RETRY_DELAY`：MinerU 重试间隔秒数（默认 45）
- `--collection my_collection`：覆盖默认的 `{client}_rag` Milvus collection 名称
- `--rag-rebuild`：删除已有 Milvus Collection 后从零构建
- `DOC2GEO_IMPORT_NEO4J=true`：启用 Neo4j 导入
- `DOC2GEO_FILL_GAPS=true`：启用缺口补齐
- `DOC2GEO_AUDIT_RELATIONS=true`：启用关系审计
- `--filter-reject`：导出 CSV 时过滤被关系审计拒绝的边（审计拒绝边现在默认不导出）

## 增量更新：新增公司材料

当客户已有知识图谱，只需追加新文档时，使用增量更新流程。无需重跑全部文件，只处理新文档，下游步骤基于完整图谱重新分析。

### 操作步骤

1. 将新文档放入 `clients/{name}/manual_updates/` 目录：

```
clients/{name}/
├── raw_docs/              # 已有文档（保持不动）
│   └── 旧文件...
├── manual_updates/        # 新增文档放这里
│   ├── 新文件A.pdf
│   └── 新文件B.docx
└── knowledge/            # 已有知识图谱
```

2. 执行增量更新命令（自动读取 `.env` 配置）：

```powershell
python -m ingest.incremental_update
# 或指定客户目录
python -m ingest.incremental_update --client-dir clients/huanwei8_28
```

### 各步骤处理方式

| 步骤 | 旧文件 | 新文件 |
|------|--------|--------|
| ingest | 跳过（已在 json 中） | MinerU 解析，追加到 text_sections.json |
| validate | 跳过 | ✅ 校验新段落 |
| terms | 跳过（有 prompt 缓存） | ✅ LLM 提取术语 |
| facts | 跳过（有 .fact.response.json 缓存） | ✅ LLM 提取三元组 |
| relations | 跳过（有 .relation.response.json 缓存） | ✅ LLM 提取关系 |
| gaps | ✅ 基于完整图谱重新分析 | — |
| fill_gaps | ✅ 重新补齐 | — |
| audit_relations | ✅ 重新审核 | — |
| merge_export | ✅ 重新导出 CSV | — |
| neo4j_import | ✅ 重新导入 Neo4j | — |
| rag | ✅ 重建 Milvus | — |

> **原理**：`manual_updates/` 中的文件会被复制到 `raw_docs/`，ingest 步骤自动跳过已解析的文件（按文件名检测），只解析新文件并追加到 `text_sections.json`。下游 terms/facts/relations 使用 `--resume` 模式跳过已有缓存的旧文件。gaps 及之后步骤基于完整数据重新运行。
>
> **`--force` 与缓存**：`--force` 不仅让 pipeline 不跳过已成功步骤，还会让 term/fact/relation 三个模块**忽略 `.response.json` 缓存文件，强制重新调用 LLM**。适用于修改了 system prompt 或标题分析逻辑后需要重新生成所有响应的场景。`--resume` 单独使用时复用缓存。

### Agent Supervisor 模式

```powershell
# 安全模式（默认）：只做安全重试
python -m ingest.agent --client-dir clients/baishan

# 自动模式：允许重置修复状态等更激进的操作
python -m ingest.agent --client-dir clients/baishan --mode auto

# 启用 LLM 二次诊断
python -m ingest.agent --client-dir clients/baishan --use-llm-diagnosis

# 传递额外 pipeline 参数
python -m ingest.agent --client-dir clients/baishan -- --fill-gaps --audit-relations
```

#### 外部修复工具环境搭建

Agent Supervisor 在 `auto` 模式下可以调用外部 AI 编码工具自动修复代码问题。两种后端都需要 Node.js 环境。

**1. 安装 Node.js（前置依赖）**

Pi Agent（通过 npx 运行）和 Claude CLI（通过 npm 安装）都依赖 Node.js：

```powershell
# 验证安装
node --version   # 需要 v18+
npm --version
```

如遇 npm 全局安装权限错误（EACCES），配置 npm 全局目录到用户目录：

```powershell
mkdir "$env:APPDATA\npm"
npm config set prefix "$env:APPDATA\npm"
# 将 %APPDATA%\npm 加入系统 PATH
```

**2. 安装 Claude Code CLI**

```powershell
npm install -g @anthropic-ai/claude-code

# 验证
claude -p "hello"
```

安装后需要认证：通过 API Key 或兼容代理登录。`repair.py` 会自动在 `%APPDATA%\npm`、`C:\Program Files\nodejs` 等目录搜索 `claude.cmd`。

**3. 配置 Pi Agent**

Pi Agent 不需要全局安装，通过 npx 拉起。但需要创建 provider 配置文件：

```powershell
# 创建配置目录
mkdir "$env:USERPROFILE\.pi\agent" -Force

# 创建 models.json（配置 doc2geo provider）
```

`~/.pi/agent/models.json` 内容：

```json
{
  "providers": {
    "doc2geo": {
      "baseUrl": "http://192.168.77.99:3000/v1",
      "api": "openai-completions",
      "apiKey": "sk-xxx",
      "authHeader": true,
      "compat": {
        "supportsDeveloperRole": false,
        "supportsReasoningEffort": false
      },
      "models": [
        {
          "id": "deepseek-v4-flash",
          "name": "doc2geo deepseek-v4-flash",
          "reasoning": false,
          "input": ["text"],
          "contextWindow": 128000,
          "maxTokens": 8192,
          "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
        }
      ]
    }
  }
}
```

> **关键**：`compat.supportsReasoningEffort: false` 和 `reasoning: false` 确保不触发思考模式，避免 token 浪费和超时。

验证 Pi Agent：

```powershell
npx -y @earendil-works/pi-coding-agent --provider doc2geo --model deepseek-v4-flash --thinking off -p "hello"
```

**4. 已知问题与修复**

`repair.py` 中已内置以下修复，无需手动处理：

| 问题 | 原因 | 代码中的修复 |
|------|------|-------------|
| `npx` not found | Node.js 不在 PATH 中 | `_resolve_pi_command()` 搜索 3 个目录：`%APPDATA%\npm`、`C:\Program Files\nodejs`、TRAE SOLO CN 的 node 目录 |
| Pi 调用超时 | 思考模式消耗 token | 自动注入 `--thinking off` 到 pi_args |
| Dashscope API 不兼容 | env 注入 OPENAI_* 覆盖 Pi 自身配置 | `_pi_env()` 检测到 `--provider` 或 models.json 时不注入 OPENAI_* 变量 |

#### 外部修复工具配置

环境搭建完成后，通过 `.env` 配置参数：

**选择后端：**

| 环境变量 | 值 | 说明 |
|----------|-----|------|
| `DOC2GEO_AGENT_REPAIR_BACKEND` | `pi` 或 `claude` | 选择使用哪个外部修复工具 |
| `DOC2GEO_AGENT_ALLOW_PI` | `true`/`false` | 是否允许调用 Pi Agent |
| `DOC2GEO_AGENT_ALLOW_CLAUDE` | `true`/`false` | 是否允许调用 Claude CLI |

> 只有选中的 backend 且对应 allow=true 时才会真正调用。例如用 Pi：`REPAIR_BACKEND=pi` + `ALLOW_PI=true` + `ALLOW_CLAUDE=false`。

**Pi Agent 配置：**

```dotenv
# 启动命令：用 npx 拉起 pi-coding-agent（本机未全局安装 pi 时推荐）
DOC2GEO_AGENT_PI_COMMAND=npx

# 固定参数：--provider doc2geo 让 Pi 用自己的 models.json 配置，
# 避免注入 OPENAI_* 环境变量导致 Dashscope 等不兼容 API 超时
DOC2GEO_AGENT_PI_ARGS=-y @earendil-works/pi-coding-agent --provider doc2geo --model deepseek-v4-flash -p

# 单次修复超时（秒），复杂代码修复可能需要几分钟
DOC2GEO_AGENT_PI_TIMEOUT_S=3600

# Pi 专用的 API 配置（不配置则复用主 pipeline 的 DOC2GEO_API_* 变量）
DOC2GEO_AGENT_PI_API_URL=http://192.168.77.99:3000
DOC2GEO_AGENT_PI_API_KEY=sk-xxx
DOC2GEO_AGENT_PI_MODEL=deepseek-v4-flash
```

> **关键设计**：`repair.py` 的 `_pi_env()` 方法会检测 Pi 是否有自己的 provider 配置（`~/.pi/agent/models.json`）或 pi_args 中是否指定了 `--provider`。如果是，则不注入 `OPENAI_*` 环境变量，避免与 Pi 自身配置冲突导致 API 超时。另外，`--thinking off` 会自动注入到 pi_args 中，防止思考模式消耗过多 token 导致超时。

**Claude Code CLI 配置：**

```dotenv
# 要求本机能运行 `claude -p "hello"`
DOC2GEO_AGENT_CLAUDE_COMMAND=claude

# 非交互调用参数
DOC2GEO_AGENT_CLAUDE_ARGS=-p --permission-mode auto --verbose

# 单次修复超时（秒）
DOC2GEO_AGENT_CLAUDE_TIMEOUT_S=1800
```

**其他 Agent 配置：**

```dotenv
# 运行模式：observe（只观察）/ safe（安全重试）/ auto（允许自动修复）
DOC2GEO_AGENT_MODE=auto

# 最多尝试几轮（每轮 = 运行 pipeline → 诊断 → 调用修复工具 → 从失败步骤继续）
DOC2GEO_AGENT_MAX_ROUNDS=3

# 临时错误重试间隔（秒）
DOC2GEO_AGENT_RETRY_DELAY=30
```

### 测试 Milvus RAG 检索效果

RAG 构建完成后，可以用 `ingest/rag_build/test_rag.py` 交互式测试当前客户的 Milvus collection：

```powershell
python -m ingest.rag_build.test_rag
```

## 脚本清单

### scripts/ 目录工具脚本

| 脚本 | 说明 | 运行方式 |
|------|------|----------|
| `testapi.py` | 本地 LLM API 调用测试脚本 | `python scripts/testapi.py` |
| `term_extraction_cli.py` | 术语抽取命令行工具 | `python scripts/term_extraction_cli.py` |
| `export_enhanced.py` | 备用导出脚本（精简版，支持 --filter-reject 过滤） | `python scripts/export_enhanced.py --filter-reject` |
| `export_neo4j.py` | 备用 Neo4j 导出工具 | `python scripts/export_neo4j.py` |

### ingest/kg_construction/ 模块（KG 构建工具）

| 脚本 | 说明 | 运行方式 |
|------|------|----------|
| `fill_gaps.py` | 使用 LLM API 自动补齐知识图谱结构性缺口，支持模型回退、断点续跑 | `python -m ingest.kg_construction.fill_gaps --client-dir clients/baishan --api-key <key>` |
| `audit_relations.py` | 用不同 LLM 审核 AI 生成的关系边，防止幻觉。支持 --only-pending 审核修复候选 | `python -m ingest.kg_construction.audit_relations --client-dir clients/baishan --api-key <key> --base-url <url> --model <model>` |
| `repair_relations.py` | 为被审核拒绝的关系生成受约束的修复候选（只能反转端点或改变关系类型） | `python -m ingest.kg_construction.repair_relations --client-dir clients/baishan --api-key <key> --base-url <url>` |
| `merge_and_export.py` | 合并增强后的知识图谱并导出为 CSV，自动过滤审计拒绝的边 | `python -m ingest.kg_construction.merge_and_export --client-dir clients/baishan` |
| `import_to_neo4j.py` | 将 entities.csv 和 edges.csv 导入 Neo4j 图数据库，按 client_id 隔离 | `python -m ingest.kg_construction.import_to_neo4j --uri <uri> --password <pwd>` |
| `visualization.py` | FastAPI 可视化后端，开放 6 个 REST API 端点（`--client-id` 可选，网页下拉菜单可切换） | `python -m ingest.kg_construction.visualization --password <pwd>` |
| `kg_viewer.html` | D3.js 力导向图可视化前端 | 由 visualization.py 自动托管 |
| `query.py` | 查询 Neo4j 中知识图谱的综合统计信息 | `python -m ingest.kg_construction.query --uri <uri> --password <pwd>` |

### ingest/article_generation/ 模块（文章生成工具）

| 脚本 | 说明 | 运行方式 |
|------|------|----------|
| `generate.py` | 两步生成技术文章：Step1 知识图谱搭骨架，Step2 公司材料检索结果润色风格 | `python -m ingest.article_generation.generate --text-file topic.txt --neo4j-password <pwd>` |
| `evaluate.py` | 用另一个 LLM 对比原文和生成文章，输出结构化评审判报告 | `python -m ingest.article_generation.evaluate --topic topic.txt --original original_article.txt --generated article_output.txt --output evaluation.txt --neo4j-password <pwd>` |
| `verify_fact.py` | 输入一段话，结合知识图谱判断是否合理 | `python -m ingest.article_generation.verify_fact --text "待核查文字" --neo4j-password <pwd>` |
| `extract_topic.py` | 从原文中自动提取实体密集型摘要 | `python -m ingest.article_generation.extract_topic --input original_article.txt --output topic.txt` |

### 客户端文件

| 文件 | 说明 | 路径 |
|------|------|------|
| `knowledge_graph.json` | 原始知识图谱（只读，由 facts/relations 生成） | `clients/{name}/knowledge/` |
| `knowledge_graph_enhanced.json` | LLM 补齐后的增强图谱（含 AI 生成边 + 审计标记 + 修复候选） | `clients/{name}/knowledge/` |
| `knowledge_gaps.json` | 缺口报告 + 客户端问题 | `clients/{name}/knowledge/` |
| `entities.csv` | 导出实体 CSV（id, name, type, observations） | `clients/{name}/knowledge/import/` |
| `edges.csv` | 导出关系 CSV（id, source, relation, target, confidence, source_file, context, audit_verdict） | `clients/{name}/knowledge/import/` |

### 根目录工具脚本

| 脚本 | 说明 | 运行方式 |
|------|------|----------|
| `article_generator/generate.py` | 提示词 + MCP 知识图谱工具，DeepSeek 自主调用生成文章 | `python article_generator/generate.py -p prompt.md --client-id <cid>` |
| `combined_mcp/server.py` | 合并 MCP 服务（9 工具，单端口：Neo4j Cypher + KG 查询 + RAG 检索 + 爬取数据检索） | `python combined_mcp/server.py --transport sse --port 8210` |
| `mcp_server/server.py` | doc2geo MCP 服务端（RAG + KG 查询，独立部署） | `python mcp_server/server.py --transport sse --port 8244` |
| `crawl_mcp_server.py` | 爬取数据 MCP 服务（混合检索：向量 + BM25） | `python crawl_mcp_server.py --transport sse --port 8266` |
| `import_crawl.py` | 爬取数据导入 Milvus 向量数据库 | `python import_crawl.py import --base-dir <dir> --company <name>` |
| `test_crawl_mcp.py` | 爬取数据 MCP 本地测试脚本 | `python test_crawl_mcp.py` |
| `delete_clients.py` | 交互式 Neo4j client_id 管理（列出/删除） | `python delete_clients.py` |
| `compare_kg.py` | 两个知识图谱的定量对比（Jaccard、唯一边等） | `python compare_kg.py --client-a <dir> --client-b <dir>` |
| `compare_terms.py` | 两次术语抽取结果的对比 | `python compare_terms.py --client-dir <dir>` |
| `merge_kg.py` | 合并两个知识图谱 | `python merge_kg.py --client-a <dir> --client-b <dir> --output-dir <dir>` |

### Docker 部署

单容器同时提供 MCP 服务（:8500）和知识图谱可视化（:8501），配置在 `docker-build/` 目录下：

```bash
# 构建并启动
docker compose -f docker-build/docker-compose.yml up -d --build

# 查看日志
docker logs -f geo-neo4j-rag-mcp

# 停止
docker compose -f docker-build/docker-compose.yml down
```

> Docker 容器使用离线 wheel 安装 + HuggingFace 离线模式，适合内网部署。容器启动时预加载 BGE 模型，避免 `search_rag` 首次调用超时。

详见 [docker-build/README.md](docker-build/README.md)。

## 重要约束

- 实体池锁定：术语抽取阶段为唯一实体入口；事实/关系阶段不可创建新实体，仅允许为显式联系方式（如"咨询热线:400-999-8488"）创建 contact 实体
- `term_glossary.json` 作为纯术语快照保留，事实/关系阶段不覆写
- 主体实体自动检测：事实抽取时通过文档频率+名称评分自动识别客户公司实体，即使文档未提公司名也注入实体列表
- 缺口处理优先级：missing_definition > orphan_entity > no_semantic_relations > low_connectivity > missing_variant
- 禁止关联扩展：只能使用原文中明确提到的概念查找知识图谱实体，不可因图谱中 A 与 B 有关联就引入 B 的内容
- 生成文章中禁止出现暴露知识图谱结构的表述（如 `--[relation]-->`、`正如知识图谱中...`），需将关系内化为自然语言
- 原始 `knowledge_graph.json` 文件只读，所有变更写入 `knowledge_graph_enhanced.json`
- AI 生成的观察用 `定义(补齐):` 或 `变体(补齐):` 前缀区分
- AI 生成的边必须包含 `confidence: "ai_generated"` 区分原始边的 `confidence: "medium"`
- 审计结果直接写入边对象的 `audit_verdict` ("pass"/"reject") 和 `audit_reason` 字段
- `reject` 和 `pending` 的边不会导出到 CSV
- 所有结构化抽取的 LLM 调用禁用 thinking 模式（`thinking: {"type": "disabled"}`），防止 JSON 截断
- 术语抽取使用单次 LLM 调用（非双调用取并集）
- Neo4j 按客户隔离，只清空当前客户的数据
- 不编辑 `.env` 密钥、API key 或密码
- 不删除 `clients/*/raw_docs` 文件（除 `~$` Office 临时文件）
- 不清空所有 Neo4j 数据
- 不重装 Torch、CUDA、Docker 或系统包

### 服务器端 MCP 服务

服务器端运行以下 MCP 服务和工具，供 WorkBuddy/Codex 等客户端连接使用。

有两种部署模式：

- **Docker 部署**：单容器同时提供合并 MCP（:8500）和可视化（:8501），适合内网离线环境
| Docker 合并 MCP | 8500 | SSE | `http://192.168.77.187:8500/sse` | 11 工具单容器（含 RAG 写入/删除/导出/统计），离线 wheel + 预加载 BGE | `docker compose -f docker-build/docker-compose.yml up -d` |
| Docker 可视化 | 8501 | HTTP | `http://192.168.77.187:8501` | 知识图谱 D3.js 可视化界面（与 MCP 同容器） | 同上，`start.sh` 同时启动 |

#### MCP 客户端配置示例

在 WorkBuddy/Codex 中配置 MCP 连接。使用合并 MCP 只需配置一个服务即可访问全部工具：

```json
{
  "mcpServers": {
    "doc2geo": {
      "transport": "sse",
      "url": "http://192.168.77.187:8210/sse"
    }
  }
}
```


#### 各 MCP 可用工具

| MCP 服务 | 工具 | 说明 |
|----------|------|------|
| 合并 MCP / Docker MCP | `get_schema` | 获取数据库 schema（标签/关系类型/属性） |
| 合并 MCP / Docker MCP | `read_cypher` | 执行只读 Cypher 查询 |
| 合并 MCP / Docker MCP | `write_cypher` | 执行写入 Cypher 查询（可设 `NEO4J_READ_ONLY=true` 禁用） |
| 合并 MCP / Docker MCP | `list_clients` | 列出所有客户知识图谱 |
| 合并 MCP / Docker MCP | `get_client_summary` | 客户知识图谱统计概览 |
| 合并 MCP / Docker MCP | `query_kg` | 按关键词查询知识图谱实体和关系 |
| 合并 MCP / Docker MCP | `search_rag` | 语义搜索原始文档向量库（返回 chunk id） |
| Docker MCP | `insert_rag` | 批量插入 RAG chunk（自动建库 + upsert 去重） |
| Docker MCP | `delete_rag` | 删除 RAG 数据（按 id/来源/关键词/表达式） |
| Docker MCP | `export_rag` | 导出 RAG 全部 chunk（含 id、text、entities） |
| Docker MCP | `count_rag` | RAG 条数统计 + source_file 分布 |
| 合并 MCP | `search_crawl` | 混合检索（向量+BM25）爬取数据，支持按模型/日期过滤 |
| 合并 MCP | `list_crawl` | 列出爬取数据的日期、模型、事实类型分布 |
| 官方 Neo4j MCP | `read-cypher` | 直接执行 Cypher 查询语句 |
| doc2geo MCP | `search_rag` | 语义搜索原始文档向量库 |
| doc2geo MCP | `query_kg` | 关键词查询知识图谱实体和关系 |
| doc2geo MCP | `list_clients` | 列出所有客户及图谱统计 |
| doc2geo MCP | `get_client_summary` | 查看某客户的图谱概况 |
| 爬取数据 MCP | `search_crawl` | 混合检索（向量+BM25）爬取数据，支持按模型/日期过滤 |
| 爬取数据 MCP | `list_crawl` | 列出爬取数据的日期、模型、事实类型分布 |
| 可视化 | `GET /api/clients` | 列出所有 client_id 及实体数 |
| 可视化 | `DELETE /api/clients/{client_id}` | 删除指定 client 的全部数据 |
| 可视化 | `GET /api/graph` | 获取知识图谱节点和边（支持 center/depth/limit 参数） |
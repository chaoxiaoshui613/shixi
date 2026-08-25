# doc2geo — Generative Engine Optimization Content Engine

将客户技术文档自动转化为 AI 搜索引擎优化的内容资产。它从原始文档解析出发，经过术语抽取、事实三元组抽取、概念关系抽取、知识图谱缺口检测与补齐、AI 关系审计与修复，最终导出为 Neo4j 知识图谱和 Milvus RAG 向量库，并支持基于知识图谱的文章生成与评估。

## 三层架构

### Layer 1: 确定性文档解析

纯 Python 解析管道，无 LLM 参与。将原始文档转化为结构化 JSON。

- 支持格式：.docx, .pdf, .pptx, .xlsx, .md, .png, .jpg, .jpeg
- MinerU 可作为 PDF/DOCX/PPTX/XLSX/图片 的后端解析器；图片（PNG/JPG/JPEG）自动使用 OCR 模式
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
     - 按 source_file 聚合，再按 --max-chars（默认 2000）自动拆分
     - 超过限制的 part 会递归拆成 subpart
     - 单文档失败不影响 Pipeline 继续执行
     - JSON 恢复处理 reasoning 模型截断输出
     - `--resume` 跳过已处理文档

4. **facts**: 抽取事实三元组并生成 knowledge_graph.json
   - 命令: `python -m ingest.fact_extraction.orchestrator --client-dir <dir> --execute --resume`
   - 关键设计：
     - 直接 LLM API 调用（ingest/llm/client.py，零依赖 stdlib only，OpenAI 兼容）
     - 先按 source_file 聚合，渲染 section/paragraph/table 为连续文本
     - 按 max_chars 粗切为大块
     - 每个 chunk 只匹配当前片段中出现的术语作为 subject 候选
     - **主体实体自动注入**：`_detect_primary_entity()` 通过文档频率×5 + 中文名含"公司"+10 等评分自动识别客户公司实体，即使文档未显式提及公司名也强制注入到实体列表中，使使命/愿景/价值观等隐含属性能关联到公司
     - **实体池锁定**：术语阶段为唯一实体入口；事实阶段不可创建新实体，仅允许为显式联系方式（如"咨询热线:400-999-8488"）创建 contact 实体
     - `term_glossary.json` 作为纯术语快照保留，事实/关系阶段不覆写
     - 失败的 chunk 递归拆小重试（深度限制 3 层）
     - 断点续跑：.fact.response.json 缓存，--resume 跳过已处理

5. **relations**: 抽取概念关系并合并进 knowledge_graph.json
   - 命令: `python -m ingest.relation_extraction.orchestrator --client-dir <dir> --execute --resume`
   - 6 种关系类型：is_a, depends_on, enhances, competes_with, synonym_of, part_of
   - 和 facts 一样按文档聚合 + 粗切 + 递归拆小
   - 少于两个实体的 chunk 直接跳过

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
├── pipeline.py                 # 端到端 pipeline 编排器
├── document_routing/           # 文档路由分发
├── parsers/
│   ├── __init__.py             # 解析器注册 + MinerU 集成
│   ├── docx_parser.py          # .docx 解析（python-docx）
│   ├── pdf_parser.py           # .pdf 解析（PyMuPDF + pdfplumber）
│   ├── pptx_parser.py          # .pptx 解析（python-pptx）
│   ├── xlsx_parser.py          # .xlsx 解析（openpyxl）
│   ├── md_parser.py            # .md/.markdown 解析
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

docker/                          # Docker 容器化部署
├── neo4j-mcp/                   # 官方 Neo4j MCP 容器
├── doc2geo-mcp/                 # doc2geo MCP 容器
├── crawl-mcp/                   # 爬取数据 MCP 容器
├── visualization/               # 可视化服务容器
├── attu/                        # Attu 容器（使用官方镜像）
├── docker-compose.yml           # 统一编排
└── README.md                    # Docker 部署说明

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
- Embedding 模型：BAAI/bge-base-zh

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
- `--collection my_collection`：覆盖默认的 `{client}_rag` Milvus collection 名称
- `--rag-rebuild`：删除已有 Milvus Collection 后从零构建
- `DOC2GEO_IMPORT_NEO4J=true`：启用 Neo4j 导入
- `DOC2GEO_FILL_GAPS=true`：启用缺口补齐
- `DOC2GEO_AUDIT_RELATIONS=true`：启用关系审计
- `--filter-reject`：导出 CSV 时过滤被关系审计拒绝的边（审计拒绝边现在默认不导出）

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
| `topic.txt` | 用户输入的摘要，用于文章生成 | 项目根目录 |
| `original_article.txt` | 原文，用于评估比对 | 项目根目录 |
| `article_output.txt` | 知识图谱生成的文章 | 项目根目录 |
| `evaluation.txt` | 评估报告 | 项目根目录 |

### 根目录工具脚本

| 脚本 | 说明 | 运行方式 |
|------|------|----------|
| `article_generator/generate.py` | 提示词 + MCP 知识图谱工具，DeepSeek 自主调用生成文章 | `python article_generator/generate.py -p prompt.md --client-id <cid>` |
| `mcp_server/server.py` | doc2geo MCP 服务端（RAG + KG 查询） | `python mcp_server/server.py --transport sse --port 8244` |
| `crawl_mcp_server.py` | 爬取数据 MCP 服务（混合检索：向量 + BM25） | `python crawl_mcp_server.py --transport sse --port 8266` |
| `import_crawl.py` | 爬取数据导入 Milvus 向量数据库 | `python import_crawl.py import --base-dir <dir> --company <name>` |
| `test_crawl_mcp.py` | 爬取数据 MCP 本地测试脚本 | `python test_crawl_mcp.py` |
| `delete_clients.py` | 交互式 Neo4j client_id 管理（列出/删除） | `python delete_clients.py` |
| `compare_kg.py` | 两个知识图谱的定量对比（Jaccard、唯一边等） | `python compare_kg.py --client-a <dir> --client-b <dir>` |
| `compare_terms.py` | 两次术语抽取结果的对比 | `python compare_terms.py --client-dir <dir>` |
| `merge_kg.py` | 合并两个知识图谱 | `python merge_kg.py --client-a <dir> --client-b <dir> --output-dir <dir>` |

### Docker 部署

所有 MCP 服务和可视化工具已封装为 Docker 容器，配置在 `docker/` 目录下：

```bash
# 构建并启动全部服务
docker compose -f docker/docker-compose.yml build
docker compose -f docker/docker-compose.yml up -d

# 查看日志
docker compose -f docker/docker-compose.yml logs -f

# 停止
docker compose -f docker/docker-compose.yml down
```

详见 [docker/README.md](docker/README.md)。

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

| 服务 | 端口 | 传输方式 | 端点 URL | 说明 | 启动命令 |
|------|------|----------|----------|------|----------|
| 官方 Neo4j MCP | 8234 | HTTP | `http://192.168.77.187:8234/mcp` | 知识图谱 Cypher 查询（`read-cypher` 工具） | `NEO4J_TRANSPORT_MODE=http NEO4J_MCP_HTTP_HOST=0.0.0.0 NEO4J_MCP_HTTP_PORT=8234 python -m neo4j_mcp_server --neo4j-uri bolt://192.168.77.187:7687` |
| doc2geo MCP | 8244 | SSE | `http://192.168.77.187:8244/sse` | 原始文档 RAG 向量检索 + 知识图谱关键词查询（`search_rag`、`query_kg`、`list_clients` 工具） | `python server.py --transport sse --port 8244` |
| 爬取数据 MCP | 8266 | SSE | `http://192.168.77.187:8266/sse` | AI 模型爬取数据混合检索（`search_crawl`、`list_crawl` 工具） | `python crawl_mcp_server.py --transport sse --port 8266` |
| 可视化 | 8222 | HTTP | `http://192.168.77.187:8222` | 知识图谱 D3.js 可视化界面（支持网页选择/删除 client） | `python -m ingest.kg_construction.visualization --password <pwd>` |
| Attu | 8250 | HTTP | `http://192.168.77.187:8250` | Milvus 可视化管理界面 | `HOST=0.0.0.0 PORT=8250 ATTU_DATA_DIR=$(pwd)/attu_data ./bin/attu-server` |

#### MCP 客户端配置示例

在 WorkBuddy/Codex 中配置多 MCP 连接：

```json
{
  "mcpServers": {
    "neo4j": {
      "transport": "http",
      "url": "http://192.168.77.187:8234/mcp",
      "headers": {
        "Authorization": "Basic <base64编码>"
      }
    },
    "doc2geo": {
      "transport": "sse",
      "url": "http://192.168.77.187:8244/sse"
    },
    "crawl-search": {
      "transport": "sse",
      "url": "http://192.168.77.187:8266/sse"
    }
  }
}
```

#### 各 MCP 可用工具

| MCP 服务 | 工具 | 说明 |
|----------|------|------|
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
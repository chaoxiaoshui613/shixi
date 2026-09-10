# doc2geo 项目说明文档

> 从原始文档到知识图谱 + RAG 向量库的完整流水线系统

---

## 目录

1. [项目概述](#1-项目概述)
2. [系统架构](#2-系统架构)
3. [目录结构](#3-目录结构)
4. [完整流水线流程](#4-完整流水线流程)
5. [标题结构分析与切片逻辑](#5-标题结构分析与切片逻辑)
6. [运行方式](#6-运行方式)
7. [MCP 服务](#7-mcp-服务)
8. [端口总览](#8-端口总览)
9. [Neo4j 图数据库](#9-neo4j-图数据库)
10. [Milvus 向量数据库 (RAG)](#10-milvus-向量数据库-rag)
11. [知识图谱可视化](#11-知识图谱可视化)
12. [Docker 部署](#12-docker-部署)
13. [Agent 监督修复](#13-agent-监督修复)
14. [环境变量配置 (.env)](#14-环境变量配置-env)
15. [环境要求与依赖](#15-环境要求与依赖)
16. [客户端目录结构](#16-客户端目录结构)

---

## 1. 项目概述

doc2geo 是一个知识图谱构建系统，将企业原始文档（PDF、Word、PPT、Excel、Markdown、图片等）解析为结构化文本，再通过 LLM 抽取术语、事实和关系，最终构建为 Neo4j 图数据库 + Milvus RAG 向量库，并通过 MCP 协议对外提供查询服务。

**核心能力：**
- 多格式文档解析（MinerU + 内置解析器双路）
- LLM 驱动的术语/事实/关系抽取
- 标题结构分析与智能切片
- 知识图谱构建、缺口检测与修复
- Neo4j 图数据库导入
- Milvus RAG 向量检索
- MCP 协议对外服务
- 知识图谱可视化

---

## 2. 系统架构

系统分为三层：

```
┌─────────────────────────────────────────────────────┐
│                   第三层：服务层                       │
│  MCP 服务 · 可视化面板 · 文章生成 · 爬虫检索           │
├─────────────────────────────────────────────────────┤
│                   第二层：LLM 编排                    │
│  术语抽取 · 事实抽取 · 关系抽取 · 缺口检测/修复       │
│  审计 · 实体合并 · 冲突解决 · Agent 监督              │
├─────────────────────────────────────────────────────┤
│                   第一层：确定性解析                   │
│  文档解析 (MinerU/内置) · 质量校验 · 文档路由           │
└─────────────────────────────────────────────────────┘
```

**数据流向：**

```
raw_docs/                text_sections.json          term_glossary.json
  (原始文件)    →解析→    parameters.json      →术语→    (实体池)
                         document_outline.json
                         ingest_summary.json
                                                              ↓
                                                      knowledge_graph.json  →关系合并→
                                                              ↓
                                                      knowledge_gaps.json →缺口修复→
                                                              ↓
                                                      knowledge_graph_enhanced.json
                                                              ↓
                                                      entities.csv + edges.csv
                                                              ↓
                                                      Neo4j 图数据库 + Milvus RAG
```

---

## 3. 目录结构

### 项目根目录

```
doc2geo/
├── ingest/                          # 核心流水线
│   ├── cli.py                       # 文档解析入口 (Layer 1)
│   ├── pipeline.py                  # 流水线编排器 (15 步骤)
│   ├── models.py                    # 数据类: Table, Section, ParsedDoc
│   ├── outline.py                   # 跨文档目录索引
│   ├── quality.py                   # 解析质量评估
│   ├── validate.py                  # 输出校验
│   ├── section_text.py             # Section/Table 渲染辅助
│   ├── entity_resolution.py        # 实体归一化、别名检测、ID 规范化
│   ├── extraction_input.py         # 抽取输入准备 (原始 vs 路由后)
│   ├── conflict_resolution.py      # 增量更新冲突解决 (确定性 + LLM 语义)
│   ├── incremental_update.py       # 增量更新编排器
│   ├── parsers/                    # 文档解析器
│   │   ├── __init__.py             # 解析器注册 + MinerU 集成
│   │   ├── docx_parser.py          # .docx (python-docx)
│   │   ├── pdf_parser.py           # .pdf (PyMuPDF + pdfplumber)
│   │   ├── pptx_parser.py          # .pptx (python-pptx)
│   │   ├── xlsx_parser.py          # .xlsx (openpyxl)
│   │   ├── md_parser.py            # .md / .markdown
│   │   ├── txt_parser.py           # .txt
│   │   └── mineru_adapter.py       # MinerU CLI/API 适配器 (含 OCR)
│   ├── document_routing/           # 文档路由
│   │   └── orchestrator.py         # LLM 判断 full/brief 模式
│   ├── term_extraction/            # 术语抽取阶段
│   │   ├── orchestrator.py         # 标题分析 + 切片 + LLM 调用
│   │   ├── prompts.py              # System prompt
│   │   ├── models.py               # 数据模型
│   │   └── service.py              # 服务层
│   ├── fact_extraction/            # 事实抽取阶段
│   │   ├── orchestrator.py         # 标题分析 + 切片 + LLM 调用
│   │   ├── models.py
│   │   └── service.py
│   ├── relation_extraction/        # 关系抽取阶段
│   │   ├── orchestrator.py         # 标题分析 + 切片 + LLM 调用
│   │   └── service.py
│   ├── gap_detection/             # 缺口检测阶段
│   │   ├── orchestrator.py
│   │   ├── models.py
│   │   └── service.py
│   ├── kg_construction/            # 知识图谱构建
│   │   ├── fill_gaps.py            # LLM 缺口填充 (检查点每 10 个)
│   │   ├── fill_gaps_v2.py         # 路径修复版本
│   │   ├── audit_relations.py      # AI 边审核 (pass/reject/pending)
│   │   ├── repair_relations.py     # 约束修复候选
│   │   ├── merge_and_export.py     # 实体合并 + CSV 导出
│   │   ├── merge_runs.py           # 多次运行合并
│   │   ├── import_to_neo4j.py     # Neo4j 导入
│   │   ├── visualization.py        # FastAPI 可视化 (端口 8222)
│   │   ├── query.py               # Neo4j 统计查询
│   │   └── build_chroma.py        # 旧版 Chroma (已废弃)
│   ├── rag_build/                  # RAG 向量库构建
│   │   ├── build_rag.py           # Milvus 集合构建
│   │   └── test_rag.py            # RAG 测试
│   ├── article_generation/        # 文章生成
│   │   ├── generate.py            # DeepSeek + MCP 文章生成
│   │   ├── evaluate.py            # 文章评估
│   │   ├── verify_fact.py         # 事实核查
│   │   └── extract_topic.py       # 主题提取
│   ├── llm/                        # LLM 客户端
│   │   └── client.py              # 零依赖 OpenAI 兼容客户端 (stdlib urllib)
│   └── agent/                     # Agent 监督
│       ├── main.py                # Agent 入口
│       ├── supervisor.py          # 监督编排
│       ├── diagnostics.py         # 诊断
│       ├── llm_diagnoser.py       # LLM 诊断器
│       ├── policy.py              # 策略
│       ├── repair.py              # 修复执行
│       ├── validation.py          # 修复验证
│       ├── report.py              # 报告生成
│       └── models.py
├── clients/                        # 客户数据 (33 个客户目录)
├── mcp_server/                     # 独立 MCP 服务 (4 工具)
│   └── server.py
├── combined_mcp/                   # 合并 MCP 服务 (13 工具)
│   └── server.py
├── docker-build/                   # Docker 部署
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── server.py                  # 11 工具 MCP
│   ├── visualization.py           # FastAPI 可视化
│   ├── kg_viewer.html             # D3.js 前端
│   ├── start.sh                   # 启动脚本
│   ├── requirements.txt
│   └── wheels/                    # 离线安装包
├── article_generator/             # 文章生成
│   └── generate.py
├── crawl_web/                     # 爬虫与报告
│   ├── crawl_report.py
│   └── *.md                       # 60+ 爬取报告
├── doc2geo-versioned-update/      # 版本化变更日志
├── configs/                       # 备用配置
├── docs/                          # 项目文档
├── scripts/                       # 工具脚本
│   ├── diagnostics/               # 诊断工具
│   ├── probes/                    # 探针工具
│   └── *.py                       # 各类工具脚本
├── .env                           # 主配置文件
├── requirements.txt               # Python 依赖
├── settings.json                  # Claude Code 配置
├── models.json                    # Pi Agent 模型配置
├── AGENTS.md                      # Agent 工作流规则
└── README.md                      # 项目 README
```

### 支持的文件格式

| 扩展名 | 内置解析器 | MinerU 支持 | 说明 |
|--------|-----------|------------|------|
| `.docx` | python-docx | ✅ | Word 文档 |
| `.pdf` | PyMuPDF + pdfplumber | ✅ | PDF 文档 |
| `.pptx` | python-pptx | ✅ | PowerPoint |
| `.xlsx` | openpyxl | ✅ | Excel |
| `.md` / `.markdown` | 内置 | ❌ | Markdown |
| `.txt` | 内置 | ❌ | 纯文本 |
| `.png` / `.jpg` / `.jpeg` | ❌ | ✅ (OCR) | 图片 (仅 MinerU) |

> 自动过滤 `~$` 开头的 Office 临时文件和 `.` 开头的隐藏文件。

---

## 4. 完整流水线流程

流水线共 **15 个步骤**，按固定顺序执行。每步有独立日志和状态追踪。

### 步骤总览

| 步骤 | 名称 | 说明 | 主要输出 | 可选 |
|------|------|------|---------|------|
| 1 | `ingest` | 解析 raw_docs 为结构化 JSON | `text_sections.json` `parameters.json` `document_outline.json` `ingest_summary.json` | 否 |
| 2 | `validate` | 校验解析质量 | (无) | 是 |
| 3 | `document_routing` | LLM 判断文档 full/brief 模式 | `routed_text_sections.json` | 否 |
| 4 | `terms` | 术语抽取 (实体池) | `term_glossary.json` | 否 |
| 5 | `facts` | 事实三元组抽取 | `knowledge_graph.json` | 否 |
| 6 | `relations` | 概念关系抽取并合并 | `knowledge_graph.json` (更新) | 否 |
| 7 | `resolve_conflicts` | 增量冲突解决 | `knowledge_graph.json` (更新) | 否 |
| 8 | `gaps` | 知识缺口检测 | `knowledge_gaps.json` | 否 |
| 9 | `fill_gaps` | LLM 缺口填充 | `knowledge_graph_enhanced.json` | 是 |
| 10 | `audit_relations` | AI 边审核 | `knowledge_graph_enhanced.json` (更新) | 是 |
| 11 | `repair_relations` | 约束修复候选 | `knowledge_graph_repair_report.json` | 是 |
| 12 | `audit_repairs` | 修复终审 | `knowledge_graph_enhanced.json` (更新) | 是 |
| 13 | `merge_export` | 实体合并 + CSV 导出 | `entities.csv` `edges.csv` | 否 |
| 14 | `neo4j_import` | 导入 Neo4j | (无) | 是 |
| 15 | `rag` | 构建 Milvus RAG | (无) | 是 |

### 各步骤详细说明

#### Step 1: ingest — 文档解析

**输入：** `clients/{client}/raw_docs/` 下的所有支持格式文件

**解析器选择逻辑：**
1. 如果 `DOC2GEO_USE_MINERU=required`，PDF/DOCX/PPTX/XLSX/图片强制走 MinerU
2. 如果 `DOC2GEO_USE_MINERU=enabled`，MinerU 失败回退到内置解析器
3. 图片只走 MinerU OCR 模式
4. MD/TXT 走内置解析器

**输出文件：**

| 文件 | 内容 |
|------|------|
| `text_sections.json` | 所有 section 扁平列表，每条含 heading、level、paragraphs、tables、page_number、source_file |
| `parameters.json` | 表格列表，含 headers、rows、nearest_heading |
| `document_outline.json` | 跨文档目录索引 |
| `ingest_summary.json` | 处理统计 |

**增量模式：** 读取已有 `text_sections.json`，按 `source_file` 集合检测新文件，只解析新文件并追加。

#### Step 2: validate — 质量校验

检查解析后的 sections、paragraphs、pages、tables 是否可用。输出校验报告，不生成文件。

#### Step 3: document_routing — 文档路由

LLM 判断每份文档的处理模式：
- `full`：完整保留 sections 原样
- `brief`：证书/许可证/测试报告 → 生成 1-2 句摘要 + 证据定位

下游抽取优先使用 `routed_text_sections.json`，不存在则回退到 `text_sections.json`。

#### Step 4: terms — 术语抽取

**标题分析 + 切片 → LLM 抽取 → 去重 → term_glossary.json**

术语类别：`acronym`（缩写）、`jargon`（行话）、`concept`（概念）、`product`（产品）、`contact`（联系方式）。

术语池在此阶段锁定，后续 facts/relations 不能创建新实体（联系方式端点除外）。

#### Step 5: facts — 事实抽取

从文本中抽取 `(subject, predicate, object)` 三元组，subject/object 必须在 term_glossary 中。

输出 `knowledge_graph.json`，包含实体列表和边列表。

#### Step 6: relations — 关系抽取

抽取概念间关系，合并到 `knowledge_graph.json`。

#### Step 7: resolve_conflicts — 冲突解决

增量更新时比较新旧实体/边：
- 边冲突：新文件值优先（确定性）
- 观测冲突：LLM 语义判断

#### Step 8: gaps — 缺口检测

分析语义和结构缺口，优先级：
1. `missing_definition`（最高）
2. `orphan_entity`
3. `no_semantic_relations`
4. `low_connectivity`
5. `missing_variant`（最低）

#### Step 9: fill_gaps — 缺口填充

LLM 生成候选观测和边，写入 `knowledge_graph_enhanced.json`。
- 检查点每 10 个缺口保存一次
- AI 生成的观测前缀 `定义(补齐):` 或 `变体(补齐):`
- AI 生成的边标记 `confidence: "ai_generated"`

#### Step 10: audit_relations — AI 边审核

审核 AI 生成的边，标记 `audit_verdict`：
- `pass`：通过
- `reject`：拒绝
- `pending`：待定

#### Step 11: repair_relations — 修复候选

为被拒绝的边生成约束修复候选（反转端点或更改关系类型）。

#### Step 12: audit_repairs — 修复终审

终审修复候选，只有通过的边才能导出。

#### Step 13: merge_export — 合并导出

- 实体合并（LLM 语义判断 + 字符串相似度）
- 冲突检测（LLM 辅助）
- 边重定向和合并
- 导出 `entities.csv` 和 `edges.csv`
- `reject` 和 `pending` 边不导出

#### Step 14: neo4j_import — Neo4j 导入

读取 CSV 导入 Neo4j，按 `client_id` 隔离，不删除其他客户数据。

#### Step 15: rag — RAG 构建

从 `text_sections.json` 构建 Milvus 向量集合，集合名 `{client_id}_rag`。

---

## 5. 标题结构分析与切片逻辑

terms/facts/relations 三个阶段共享同一套标题分析和切片逻辑。

### 为什么需要标题分析

MinerU 和内置解析器将所有标题压平为同级（如全部 level=2），不区分"产品A"（主题标题）和"产品参数"（子标题）。标题分析通过 LLM 或规则判断标题层级，正确分组。

### 完整流程

```
text_sections.json
       ↓
按 source_file 分组 (doc_map)
       ↓
_analyze_heading_structure()
   ├── LLM 路径 (优先):
   │   └── _llm_classify_topic_headings()
   │       ├── 发送标题列表 + 内容特征给 LLM
   │       ├── LLM 返回 {"topic": "...", "subheadings": [...]}
   │       └── 缓存避免重复调用
   │   └── _group_by_llm_mapping()
   │       ├── 遇到主题标题 → 切换当前主题
   │       ├── 遇到子标题 → 归入当前主题
   │       └── 重复子标题按顺序归属 (产品A的"参数"归A, 产品B的归B)
   │
   └── 规则回退 (LLM 不可用时):
       ├── _detect_recurring_headings() (出现≥2次=子标题)
       ├── _is_real_heading() (过滤 *单位:mm 等假标题)
       └── 无内容的非子标题 heading = 主题边界
       ↓
_build_doc_chunks()
   ├── 子标题渲染加 [上下文: {topic}] 前缀
   ├── 累积到 max_chars 关闭 chunk
   └── _has_content 过滤空 section
       ↓
_section_chunks() (section 超长时)
   ├── 按 paragraph 累积
   ├── 单段仍超 → _split_text() 按句子/字符拆
   └── _merge_overlap() 前一 chunk 尾部 80 字作为"上文"前缀
```

### 各阶段参数对比

| 参数 | term_extraction | fact_extraction | relation_extraction |
|------|----------------|----------------|-------------------|
| 标题结构分析 | ✅ LLM + 规则回退 | ✅ LLM + 规则回退 | ✅ LLM + 规则回退 |
| max_chars | 2000 | 1000 | 1000 (CLI 可覆盖) |
| overlap_chars | 无 | 80 | 80 |
| 递归拆小深度 | ≤2 | ≤3 | ≤3 |
| 拆小后过滤 | 无 | 无 | 实体<2 的子 chunk 丢弃 |

### 上下文传递机制

| 场景 | 有上下文？ | 机制 |
|------|-----------|------|
| 同一 section 超长拆分 | ✅ | 80 字 overlap："上文：…" |
| 同主题组内子标题 | ✅ | `[上下文: 主题名]` 前缀 |
| 不同 section 间 chunk 边界 | ❌ | 只有主题前缀，无前文内容 |
| 跨主题组 | ❌ | 不同产品间不需要 |
| 跨页面 | ❌ | 解析器按标题分 section，不按页分 |

### --force 与缓存

| 模式 | resume | force | 行为 |
|------|--------|-------|------|
| 正常 | True | False | 跳过已成功步骤，复用 LLM response 缓存 |
| 重跑 | True | True | 不跳过步骤，不复用 LLM response 缓存（全部重新调用 LLM） |
| 全新 | False | False | 不跳过，无缓存可复用 |

---

## 6. 运行方式

### 三种运行场景

| 场景 | 命令 | 用途 |
|------|------|------|
| 全量运行 | `python -m ingest.pipeline` | 从头跑完整 15 步流水线 |
| 增量运行 | `python -m ingest.incremental_update` | 只处理新文件，合并到已有知识图谱 |
| Agent 监督 | `python -m ingest.agent` | 自动诊断流水线失败 + 修复 |

> `ingest.cli`、`ingest.term_extraction.orchestrator` 等都是 pipeline 内部调用的模块，用户不直接运行。

---

### 6.1 全量运行

#### 一键执行

```bash
python -m ingest.pipeline
```

#### 常用方式

```bash
# 从指定步骤开始
python -m ingest.pipeline --from-step terms

# 强制重跑（不用缓存）
python -m ingest.pipeline --from-step terms --force

# 只跑特定步骤
python -m ingest.pipeline --only terms facts

# 只解析不跑 AI
python -m ingest.pipeline --no-execute-ai

# 指定客户目录
python -m ingest.pipeline --client-dir clients/jianxingkeji9_8test1

# 指定环境文件
python -m ingest.pipeline --env-file .env
```

#### 完整参数列表

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `--env-file` | str | `.env` | 配置文件路径 |
| `--client-dir` | str | 来自 DOC2GEO_CLIENT_DIR | 客户目录 |
| `--input-dir` | str | 来自 DOC2GEO_INPUT_DIR | 源材料目录 |
| `--resume` | flag | True | 跳过已成功步骤 |
| `--force` | flag | False | 强制重跑，不用缓存 |
| `--from-step` | choice | None | 从指定步骤开始 |
| `--only` | nargs+ | None | 只跑指定步骤 |
| `--no-execute-ai` | flag | False | 只解析+校验，不跑 LLM |
| `--structural-gaps-only` | flag | False | 只做结构缺口分析 |
| `--skip-validate` | flag | False | 跳过校验 |
| `--skip-gaps` | flag | False | 跳过缺口检测 |
| `--skip-rag` | flag | False | 跳过 RAG 构建 |
| `--api-url` | str | 来自 env | LLM API 地址 |
| `--api-key` | str | 来自 env | API Key |
| `--model` | str | 来自 env | 模型名 |
| `--milvus-host` | str | 192.168.77.187 | Milvus 主机 |
| `--milvus-port` | str | 19530 | Milvus 端口 |
| `--collection` | str | 自动 {client}_rag | Milvus 集合名 |
| `--embedding-model` | str | BAAI/bge-base-zh | 嵌入模型 |
| `--rag-rebuild` | flag | False | 重建 Milvus 集合 |
| `--import-neo4j` | flag | False | 启用 Neo4j 导入 |
| `--neo4j-uri` | str | bolt://192.168.77.187:7687 | Neo4j URI |
| `--neo4j-user` | str | neo4j | Neo4j 用户名 |
| `--neo4j-password` | str | 来自 env | Neo4j 密码 |
| `--fill-gaps` | flag | False | 启用缺口填充 |
| `--gap-fill-scope` | choice | core | core (优先级 0-2) 或 all (0-4) |
| `--audit-relations` | flag | False | 启用关系审核 |

#### --force 与缓存

| 模式 | resume | force | 行为 |
|------|--------|-------|------|
| 正常 | True | False | 跳过已成功步骤，复用 LLM response 缓存 |
| 重跑 | True | True | 不跳过步骤，不复用 LLM response 缓存（全部重新调用 LLM） |
| 全新 | False | False | 不跳过，无缓存可复用 |

---

### 6.2 增量运行

#### 增量更新流程

```
manual_updates/ 新文件
       ↓
incremental_update.py
   ├── 复制新文件到 raw_docs/
   ├── 原文件移到 manual_updates/processed/ 归档
   ├── 写入 .incremental_manifest.json 增量清单
   └── 调用 pipeline --from-step ingest
       ↓
ingest 步骤自动跳过旧文件，只解析新文件并追加
terms/facts/relations 用 --resume 跳过旧文件缓存
resolve_conflicts 比较新旧实体/边冲突
```

#### 增量更新命令

```bash
# 普通增量：新文件复制 + 旧文件跳过缓存
python -m ingest.incremental_update --client-dir clients/jianxingkeji9_8test1

# 强制增量：新文件复制 + 所有 LLM 重新调用（不用缓存）
python -m ingest.incremental_update --client-dir clients/jianxingkeji9_8test1 --force
```

#### 前置条件

- `manual_updates/` 目录必须存在
- 目录为空时脚本立即退出
- 处理完成后生成 `.incremental_manifest.json`，处理完毕后自动删除

#### 冲突解决策略

| 冲突类型 | 解决策略 |
|---------|---------|
| 边冲突 | 新文件值优先（确定性） |
| 观测冲突 | LLM 语义判断 |
| 实体冲突 | LLM 判断是否同一实体 |

---

### 6.3 Agent 监督模式

Agent 监督模式会自动检测流水线失败步骤，诊断根因，并尝试修复：

```bash
# 自动模式：自动诊断 + 修复
python -m ingest.agent --client-dir clients/jianxingkeji9_8test1

# 安全模式：只执行安全操作
python -m ingest.agent --client-dir clients/jianxingkeji9_8test1 --mode safe

# 观察模式：只观察不执行
python -m ingest.agent --client-dir clients/jianxingkeji9_8test1 --mode observe

# 使用 LLM 诊断
python -m ingest.agent --client-dir clients/jianxingkeji9_8test1 --use-llm-diagnosis
```

Agent 参数：

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--mode` | auto | 运行模式：observe / safe / auto |
| `--max-rounds` | 3 | 最大修复轮数 |
| `--repair-backend` | pi | 修复后端：pi / claude |
| `--allow-pi` | True | 允许 Pi Agent |
| `--allow-claude` | False | 允许 Claude |
| `--retry-delay` | 30 | 重试延迟（秒） |
| `--use-llm-diagnosis` | False | 使用 LLM 诊断 |
| `--pi-command` | npx | Pi 命令 |
| `--pi-args` | -y @earendil-works/pi-coding-agent ... | Pi 参数 |
| `--pi-timeout-s` | 3600 | Pi 超时（秒） |

---

## 7. MCP 服务

### 三种部署模式

| 模式 | 启动命令 | 端口 | 传输协议 | 工具数 |
|------|---------|------|---------|-------|
| Docker 部署（推荐） | `docker compose up -d` | 8500 | Streamable HTTP | 11 |
| 合并 MCP | `python combined_mcp/server.py` | 8210 | SSE | 13 |
| 独立 MCP | `python mcp_server/server.py` | 8244 | SSE / stdio | 4 |

### Docker MCP 工具列表（11 个）

| 工具名 | 功能 | 数据源 |
|--------|------|--------|
| `get_schema` | 获取知识图谱 Schema | Neo4j |
| `read_cypher` | 执行 Cypher 查询（只读） | Neo4j |
| `write_cypher` | 执行 Cypher 写入 | Neo4j |
| `list_clients` | 列出所有客户 | Neo4j |
| `get_client_summary` | 客户知识图谱摘要 | Neo4j |
| `query_kg` | 知识图谱语义查询 | Neo4j + LLM |
| `search_rag` | RAG 向量检索 | Milvus |
| `insert_rag` | 插入 RAG 文档 | Milvus |
| `delete_rag` | 删除 RAG 集合 | Milvus |
| `export_rag` | 导出 RAG 数据 | Milvus |
| `count_rag` | 统计 RAG 文档数 | Milvus |

### 客户端配置 — Streamable HTTP

```json
{
  "mcpServers": {
    "doc2geo": {
      "enabled": true,
      "transport": {
        "type": "streamable_http",
        "url": "http://192.168.77.187:8500/mcp"
      }
    }
  }
}
```

### 客户端配置 — SSE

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

### 所有 MCP 服务端点

| 服务 | 端口 | 传输协议 | 端点 URL |
|------|------|---------|---------|
| Docker 合并 MCP | 8500 | Streamable HTTP | http://192.168.77.187:8500/mcp |
| 合并 MCP | 8210 | SSE | http://192.168.77.187:8210/sse |
| 独立 doc2geo MCP | 8244 | SSE | http://192.168.77.187:8244/sse |
| 爬虫数据 MCP | 8266 | SSE | http://192.168.77.187:8266/sse |
| Neo4j 官方 MCP | 8234 | HTTP | http://192.168.77.187:8234/mcp |

---

## 8. 端口总览

### 所有端口一览

| 端口 | 服务 | 协议 | 访问方式 | 说明 |
|------|------|------|---------|------|
| 7474 | Neo4j Browser | HTTP | Web 浏览器 | Neo4j Web 控制台 |
| 7687 | Neo4j Bolt | Bolt | 程序连接 | Neo4j 数据库连接 |
| 8222 | 独立可视化 | HTTP | Web 浏览器 | 知识图谱可视化 (本地) |
| 8210 | 合并 MCP | SSE | MCP 客户端 | 13 工具合并服务 |
| 8233 | 文章生成 MCP | HTTP | MCP 客户端 | DeepSeek 文章生成 |
| 8234 | Neo4j 官方 MCP | HTTP | MCP 客户端 | Neo4j 原生 MCP |
| 8244 | 独立 doc2geo MCP | SSE | MCP 客户端 | 4 工具查询服务 |
| 8250 | Milvus Attu | HTTP | Web 浏览器 | Milvus 管理界面 |
| 8266 | 爬虫数据 MCP | SSE | MCP 客户端 | 爬虫混合检索 |
| 8500 | Docker MCP | Streamable HTTP | MCP 客户端 | 11 工具 Docker 部署 |
| 8501 | Docker 可视化 | HTTP | Web 浏览器 | D3.js 图谱浏览器 |
| 9092 | Milvus Attu (备用) | HTTP | Web 浏览器 | Milvus 管理 (备用端口) |
| 19530 | Milvus gRPC | gRPC | 程序连接 | 向量数据库连接 |
| 3000 | LLM API | HTTP | 程序连接 | DeepSeek API |
| 8001 | MinerU API | HTTP | 程序连接 | MinerU 3.4.5 文档解析（nginx 负载均衡） |
| 8003 | MinerU GPU0 | HTTP | 程序连接 | MinerU 直连副本 0（排查用） |
| 8004 | MinerU GPU1 | HTTP | 程序连接 | MinerU 直连副本 1（排查用） |

### 按用途分类

**Web 浏览器可访问：**
- http://192.168.77.187:7474 — Neo4j Browser
- http://192.168.77.187:8001/docs — MinerU Swagger 文档
- http://192.168.77.187:8222 — 独立可视化
- http://192.168.77.187:8250 — Milvus Attu
- http://192.168.77.187:8501 — Docker 可视化

**MCP 客户端连接：**
- http://192.168.77.187:8500/mcp — Docker MCP (Streamable HTTP)
- http://192.168.77.187:8210/sse — 合并 MCP (SSE)
- http://192.168.77.187:8233/mcp — 文章生成 MCP
- http://192.168.77.187:8234/mcp — Neo4j 官方 MCP
- http://192.168.77.187:8244/sse — 独立 MCP (SSE)
- http://192.168.77.187:8266/sse — 爬虫 MCP (SSE)

**程序连接（非浏览器）：**
- bolt://192.168.77.187:7687 — Neo4j Bolt
- 192.168.77.187:19530 — Milvus gRPC
- http://192.168.77.99:3000 — LLM API
- http://192.168.77.99:8000 — MinerU API

---

## 9. Neo4j 图数据库

### 连接信息

| 项目 | 值 |
|------|-----|
| Web 浏览器 | http://192.168.77.187:7474 |
| Bolt 协议 | bolt://192.168.77.187:7687 |
| 用户名 | `neo4j` |
| 密码 | `zhangxun123` |
| 数据库 | `neo4j`（默认） |
| 只读模式 | 否（可读写） |

### 环境变量

```bash
DOC2GEO_IMPORT_NEO4J=true
DOC2GEO_NEO4J_URI=bolt://192.168.77.187:7687
DOC2GEO_NEO4J_USER=neo4j
DOC2GEO_NEO4J_PASSWORD=zhangxun123
```

### 客户隔离

Neo4j 通过 `client_id` 属性实现客户隔离。导入时只导入当前客户的数据，不会删除其他客户节点。

### 导入逻辑

`import_to_neo4j.py` 读取 `entities.csv` 和 `edges.csv`：
- 全量清空 + 重建当前客户数据
- 批量导入，进度日志
- 过滤 `__text__` 空节点
- Neo4j 5.x 索引处理

---

## 10. Milvus 向量数据库 (RAG)

### 连接信息

| 项目 | 值 |
|------|-----|
| 管理界面 (Attu) | http://192.168.77.187:8250 |
| gRPC 端口 | 192.168.77.187:19530 |
| 用户名 | 无（默认无认证） |
| 密码 | 无 |
| 嵌入模型 | BAAI/bge-base-zh（768 维） |
| 集合命名规则 | `{client_id}_rag` |

### 环境变量

```bash
DOC2GEO_MILVUS_HOST=192.168.77.187
DOC2GEO_MILVUS_PORT=19530
DOC2GEO_EMBEDDING_MODEL=C:\Users\galaxyleap\.cache\huggingface\hub\models--BAAI--bge-base-zh\snapshots\0e5f83d4895db7955e4cb9ed37ab73f7ded339b6
DOC2GEO_RAG_REBUILD=false
```

### 嵌入模型路径

| 平台 | 路径 |
|------|------|
| Windows | `C:\Users\galaxyleap\.cache\huggingface\hub\models--BAAI--bge-base-zh\snapshots\...` |
| Linux (Docker) | `/home/wuchao/models--BAAI--bge-base-zh/snapshots/...` |

### 检索方式

RAG 检索使用混合检索：
- 语义检索：BGE 向量 + 余弦相似度
- 关键词检索：jieba 分词 + BM25
- 融合策略：RRF (Reciprocal Rank Fusion)

---

## 11. 知识图谱可视化

### 两种部署方式

| 方式 | 地址 | 启动命令 | 功能 |
|------|------|---------|------|
| Docker 部署 | http://192.168.77.187:8501 | `docker compose up -d` | D3.js 图谱浏览 |
| 独立部署 | http://192.168.77.187:8222 | `python -m ingest.kg_construction.visualization --port 8222` | 图谱浏览 + 客户选择 + 数据删除 |

### 技术栈

| 层 | 技术 |
|----|------|
| 后端 | FastAPI (`visualization.py`) |
| 前端 | D3.js (`kg_viewer.html`) |
| 数据源 | Neo4j（直连） |

### API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/` | 加载前端页面 |
| GET | `/api/clients` | 列出所有客户 |
| GET | `/api/stats` | 实体/关系统计 |
| GET | `/api/entities?client={id}&q={keyword}` | 搜索实体 |
| GET | `/api/graph?client={id}&limit={n}` | 图谱数据 (D3.js 格式) |
| GET | `/api/entity/{id}` | 实体详情 |
| GET | `/api/neighbors?client={id}&id={id}` | 邻居扩展 |
| DELETE | `/api/clients/{client_id}` | 删除客户数据（仅独立部署） |

---

## 12. Docker 部署

### 目录结构

```
docker-build/
├── Dockerfile              # python:3.14-slim 基础镜像
├── docker-compose.yml      # 单服务 + host 网络
├── start.sh                # 启动 MCP (8500) + 可视化 (8501)
├── server.py               # 11 工具 MCP 服务
├── visualization.py        # FastAPI 可视化后端
├── kg_viewer.html          # D3.js 前端
├── requirements.txt        # Python 依赖
├── wheels/                 # 离线安装包 (torch 等)
└── README.md               # 部署说明
```

### 启动命令

```bash
# 构建并启动
docker compose -f docker-build/docker-compose.yml up -d --build

# 查看日志
docker logs -f geo-neo4j-rag-mcp

# 停止
docker compose -f docker-build/docker-compose.yml down
```

### docker-compose.yml

```yaml
services:
  combined-mcp:
    build: .
    image: neo4j-rag-mcp:latest
    container_name: geo-neo4j-rag-mcp
    network_mode: host
    volumes:
      - /home/wuchao/models--BAAI--bge-base-zh:/home/wuchao/models--BAAI--bge-base-zh:ro
    environment:
      HF_HUB_OFFLINE: "1"
      TRANSFORMERS_OFFLINE: "1"
      DOC2GEO_NEO4J_URI: bolt://192.168.77.187:7687
      DOC2GEO_NEO4J_USER: neo4j
      DOC2GEO_NEO4J_PASSWORD: zhangxun123
      DOC2GEO_MILVUS_HOST: 192.168.77.187
      DOC2GEO_MILVUS_PORT: "19530"
    restart: unless-stopped
```

### 容器内启动流程

```bash
#!/bin/bash
# start.sh
set -e
# 1. 启动可视化服务 (端口 8501)
python visualization.py --host 0.0.0.0 --port 8501 &
# 2. 启动 MCP 服务 (端口 8500)
exec python server.py --transport http --port 8500 --host 0.0.0.0
```

### Docker 特性

- 单容器双服务（MCP :8500 + 可视化 :8501）
- 离线 wheel 安装（torch 等）
- HuggingFace 离线模式
- BGE 模型只读挂载
- `network_mode: host` 直接使用宿主机网络

---

## 13. Agent 监督修复

### Agent 入口

```bash
python -m ingest.agent --client-dir clients/jianxingkeji9_8test1
```

### 运行模式

| 模式 | 说明 |
|------|------|
| `observe` | 只观察不执行 |
| `safe` | 执行安全操作 |
| `auto` | 自动诊断 + 修复 |

### 修复后端

| 后端 | 说明 |
|------|------|
| `pi` | Pi Coding Agent (npx，默认) |
| `claude` | Claude CLI (需授权) |

### Agent 参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--mode` | auto | 运行模式 |
| `--max-rounds` | 3 | 最大修复轮数 |
| `--repair-backend` | pi | 修复后端 |
| `--allow-pi` | True | 允许 Pi |
| `--allow-claude` | False | 允许 Claude |
| `--retry-delay` | 30 | 重试延迟（秒） |
| `--use-llm-diagnosis` | False | 使用 LLM 诊断 |
| `--pi-command` | npx | Pi 命令 |
| `--pi-args` | -y @earendil-works/pi-coding-agent ... | Pi 参数 |
| `--pi-timeout-s` | 3600 | Pi 超时（秒） |

### 安装与配置

两种修复后端都需要 Node.js 环境。

#### 1. 安装 Node.js（前置依赖）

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

#### 2. 安装 Claude Code CLI

```powershell
npm install -g @anthropic-ai/claude-code

# 验证
claude -p "hello"
```

安装后需要认证：通过 API Key 或兼容代理登录。`repair.py` 会自动在 `%APPDATA%\npm`、`C:\Program Files\nodejs` 等目录搜索 `claude.cmd`。

#### 3. 配置 Pi Agent

Pi Agent 不需要全局安装，通过 npx 拉起。但需要创建 provider 配置文件：

```powershell
# 创建配置目录
mkdir "$env:USERPROFILE\.pi\agent" -Force
```

创建 `~/.pi/agent/models.json`：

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

#### 4. 已知问题与内置修复

`repair.py` 中已内置以下修复，无需手动处理：

| 问题 | 原因 | 代码中的修复 |
|------|------|-------------|
| `npx` not found | Node.js 不在 PATH 中 | `_resolve_pi_command()` 搜索 3 个目录：`%APPDATA%\npm`、`C:\Program Files\nodejs`、TRAE SOLO CN 的 node 目录 |
| Pi 调用超时 | 思考模式消耗 token | 自动注入 `--thinking off` 到 pi_args |
| Dashscope API 不兼容 | env 注入 OPENAI_* 覆盖 Pi 自身配置 | `_pi_env()` 检测到 `--provider` 或 models.json 时不注入 OPENAI_* 变量 |

#### 5. .env 中的后端选择

| 环境变量 | 值 | 说明 |
|----------|-----|------|
| `DOC2GEO_AGENT_REPAIR_BACKEND` | `pi` 或 `claude` | 选择使用哪个外部修复工具 |
| `DOC2GEO_AGENT_ALLOW_PI` | `true`/`false` | 是否允许调用 Pi Agent |
| `DOC2GEO_AGENT_ALLOW_CLAUDE` | `true`/`false` | 是否允许调用 Claude CLI |

> 只有选中的 backend 且对应 allow=true 时才会真正调用。例如用 Pi：`REPAIR_BACKEND=pi` + `ALLOW_PI=true` + `ALLOW_CLAUDE=false`。

---

## 14. 环境变量配置 (.env)

### 客户与输入

```bash
DOC2GEO_CLIENT_DIR=clients/songliang9_8test2
DOC2GEO_INPUT_DIR=
```

### LLM API

```bash
DOC2GEO_API_URL=http://192.168.77.99:3000
DOC2GEO_API_KEY=sk-llE8aJO9HFVogbBgab8cyWVFDuDIrw8PUxxXyI5w9n7IHbIP
DOC2GEO_MODEL=deepseek-v4-flash
DOC2GEO_LLM_TIMEOUT=600
```

### MinerU

```bash
DOC2GEO_USE_MINERU=required
DOC2GEO_MINERU_COMMAND=mineru
DOC2GEO_MINERU_BACKEND=pipeline
DOC2GEO_MINERU_API_URL=http://192.168.77.187:8001
DOC2GEO_MINERU_METHOD=auto
DOC2GEO_MINERU_TABLE=true
DOC2GEO_MINERU_FORMULA=false
DOC2GEO_MINERU_REBUILD=true
DOC2GEO_MINERU_TIMEOUT=1800
DOC2GEO_MINERU_RETRIES=3
DOC2GEO_MINERU_RETRY_DELAY=45
```

> 10.0.0.15（VPN 内网）与 192.168.77.187（局域网）是同一台机器 svr187。

### Milvus / RAG

```bash
DOC2GEO_MILVUS_HOST=192.168.77.187
DOC2GEO_MILVUS_PORT=19530
DOC2GEO_EMBEDDING_MODEL=C:\Users\galaxyleap\.cache\huggingface\hub\models--BAAI--bge-base-zh\snapshots\0e5f83d4895db7955e4cb9ed37ab73f7ded339b6
DOC2GEO_RAG_REBUILD=false
```

### Neo4j

```bash
DOC2GEO_IMPORT_NEO4J=true
DOC2GEO_NEO4J_URI=bolt://192.168.77.187:7687
DOC2GEO_NEO4J_USER=neo4j
DOC2GEO_NEO4J_PASSWORD=zhangxun123
```

### 缺口填充

```bash
DOC2GEO_FILL_GAPS=true
DOC2GEO_GAP_FILL_API_URL=http://192.168.77.99:3000
DOC2GEO_GAP_FILL_API_KEY=sk-llE8aJO9HFVogbBgab8cyWVFDuDIrw8PUxxXyI5w9n7IHbIP
DOC2GEO_GAP_FILL_MODEL=deepseek-v4-flash
DOC2GEO_GAP_FILL_LIMIT=0
DOC2GEO_GAP_FILL_SCOPE=core
```

### 审计

```bash
DOC2GEO_AUDIT_RELATIONS=true
DOC2GEO_AUDIT_BASE_URL=http://192.168.77.99:3000
DOC2GEO_AUDIT_API_KEY=sk-llE8aJO9HFVogbBgab8cyWVFDuDIrw8PUxxXyI5w9n7IHbIP
DOC2GEO_AUDIT_MODEL=deepseek-v4-flash
DOC2GEO_AUDIT_LIMIT=0
```

### 推理模式控制

所有抽取阶段均禁用 thinking 模式，防止结构化输出截断：

```bash
DOC2GEO_TERM_REASONING_EFFORT=none
DOC2GEO_FACT_REASONING_EFFORT=none
DOC2GEO_RELATION_REASONING_EFFORT=none
DOC2GEO_GAP_DETECTION_REASONING_EFFORT=none
DOC2GEO_FILL_GAPS_REASONING_EFFORT=none
DOC2GEO_AUDIT_REASONING_EFFORT=none
DOC2GEO_REPAIR_REASONING_EFFORT=none
DOC2GEO_AGENT_DIAGNOSIS_REASONING_EFFORT=none
```

### Agent

```bash
DOC2GEO_AGENT_MODE=auto
DOC2GEO_AGENT_REPAIR_BACKEND=pi
DOC2GEO_AGENT_ALLOW_PI=true
DOC2GEO_AGENT_ALLOW_CLAUDE=false
DOC2GEO_AGENT_MAX_ROUNDS=3
DOC2GEO_AGENT_RETRY_DELAY=30
DOC2GEO_AGENT_PI_COMMAND=npx
DOC2GEO_AGENT_PI_ARGS=-y @earendil-works/pi-coding-agent --provider doc2geo --model deepseek-v4-flash -p
DOC2GEO_AGENT_PI_TIMEOUT_S=3600
DOC2GEO_AGENT_CLAUDE_COMMAND=claude
DOC2GEO_AGENT_CLAUDE_ARGS=-p --permission-mode auto --verbose
DOC2GEO_AGENT_CLAUDE_TIMEOUT_S=1800
```

---

## 15. 环境要求与依赖

### 运行环境

| 组件 | 版本要求 | 说明 |
|------|---------|------|
| Python | 3.12+ | 主流水线 |
| Python | 3.10 或 3.11 | MinerU 需要（不兼容 3.12+） |
| Neo4j | 5.x | 图数据库 |
| Milvus | 2.4+ | 向量数据库 |
| BGE 模型 | BAAI/bge-base-zh | 768 维中文嵌入 |

### 主要 Python 依赖

```
mineru[pipeline]==3.4.4
torch==2.13.0
torchvision==0.28.0
transformers==4.57.3
PyMuPDF
pdfplumber
python-docx
python-pptx
openpyxl
neo4j>=5.0,<7
fastapi
uvicorn
pymilvus>=2.4,<3
sentence-transformers>=3.0,<6
```

### 主机信息

| 角色 | IP | 说明 |
|------|-----|------|
| 工作机 | 192.168.77.187 | Neo4j、Milvus、MCP、可视化 |
| LLM 服务 | 192.168.77.99 | DeepSeek API + MinerU API |

---

## 16. 客户端目录结构

每个客户目录结构如下：

```
clients/{client_id}/
├── raw_docs/                          # 原始文档
│   ├── 电涡流手册.pdf
│   ├── 品牌素材库.md
│   └── ...
├── manual_updates/                    # 增量更新文件
│   ├── processed/                     # 已处理归档
│   └── (新文件)
├── knowledge/                         # 知识产物
│   ├── text_sections.json             # 解析后的 sections
│   ├── parameters.json                # 参数表格
│   ├── document_outline.json          # 文档目录
│   ├── ingest_summary.json            # 解析统计
│   ├── routed_text_sections.json     # 路由后 sections
│   ├── term_glossary.json             # 术语表
│   ├── knowledge_graph.json           # 知识图谱
│   ├── knowledge_gaps.json            # 缺口分析
│   ├── knowledge_graph_enhanced.json  # 增强后图谱
│   ├── knowledge_graph_repair_report.json
│   ├── entities.csv                   # 实体导出
│   ├── edges.csv                      # 关系导出
│   ├── .pipeline_state.json           # 流水线状态
│   ├── .pipeline_logs/                # 步骤日志
│   │   ├── ingest.log
│   │   ├── terms.log
│   │   ├── facts.log
│   │   └── ...
│   └── .incremental_manifest.json     # 增量清单 (临时)
└── chunks/                            # LLM 调用缓存
    ├── terms/
    │   ├── part_1.response.json
    │   ├── part_2.response.json
    │   └── ...
    ├── facts/
    │   └── ...
    └── relations/
        └── ...
```

---

> 文档生成日期：2026-09-10

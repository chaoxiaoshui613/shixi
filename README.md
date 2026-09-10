# doc2geo：文档 → 知识图谱 & RAG 管道

> 本文件为项目唯一的说明文档，已合并原 `README.md` 与 `docs/project-guide.md`。
> 内容与当前代码保持一致：共 **15 个流水线步骤**、**单一 MCP 服务（端口 8500）**，并已移除历史遗留目录（`mcp_server/`、`combined_mcp/`、`crawl_web/` 及根目录旧脚本）的说明。

---

## 1. 说明

doc2geo 是一套把**企业/产品非结构化文档**（PDF、DOCX、PPTX、XLSX、Markdown、图片）自动转换为**结构化知识图谱（Neo4j）**和**向量检索库（Milvus RAG）**的管道。

### 1.1 三层架构

| 层 | 职责 | 关键组件 |
|----|------|----------|
| Layer 1 确定性解析 | 文档 → 结构化段落/表格 JSON | MinerU + `ingest/parsers/` |
| Layer 2 LLM 编排 | 术语/事实/关系抽取、冲突消解、缺口检测与 AI 补齐、双模型审计与修复 | `ingest/pipeline.py` + 各子包 |
| Layer 3 服务 | 对外提供知识图谱查询 / RAG / 图谱可视化 / 文章生成 | Docker MCP（8500）、`docker-build/` |

### 1.2 关键设计

- **客户隔离**：所有数据按 `clients/{client_id}` 存放；Neo4j 单库通过 `client_id` 做逻辑隔离，Milvus 每客户一个 collection（默认 `{client_id}_rag`）。
- **实体池唯一入口**：`terms`（术语抽取）是知识图谱实体唯一的入池入口；事实/关系阶段只能引用或扩展已有实体。
- **续跑与强制**：`--resume`（默认，复用成功步骤与 `.response.json` 缓存）vs `--force`（忽略缓存，强制重跑）。
- **双模型闭环审计**：A 模型补齐缺口 → B 模型审计/修复驳回边 → A 模型终审修复候选（`--only-pending`），只导出 `pass` 的边。
- **状态可追踪**：每客户目录下 `knowledge/.pipeline_state.json` 记录步骤状态，`knowledge/.pipeline_logs/{step}.log` 记录每步日志。

### 1.3 技术栈

Python 3.10 · Neo4j · Milvus · BGE（`bge-base-zh`）· DeepSeek（`deepseek-v4-flash`）· Docker MCP（FastMCP）

---

## 2. 环境配置

### 2.1 依赖服务地址（内网）

| 服务 | 地址 | 用途 |
|------|------|------|
| Neo4j（Bolt） | `bolt://192.168.77.187:7687` | 知识图谱存储 |
| Neo4j Browser | `http://192.168.77.187:7474` | 图谱 Web 控制台 |
| Milvus | `192.168.77.187:19530` | 向量检索（RAG） |
| Attu（Milvus UI） | `http://192.168.77.187:9092` | Milvus 可视化管理 |
| MinerU | `http://192.168.77.187:8001` | PDF 高精度解析（版面/OCR/表格） |
| LLM API | `http://192.168.77.99:3000` | OpenAI 兼容接口（DeepSeek 等） |
| MCP 服务 | `http://192.168.77.187:8500/mcp` | 知识图谱 / RAG 的统一 MCP 入口 |
| 图谱可视化（Docker） | `http://192.168.77.187:8501` | D3.js 交互式图谱 |

> 仅跑本地也可用 `python -m ingest.kg_construction.visualization --port 8222` 起一个本地可视化服务（默认端口 8222）。

### 2.2 安装依赖

```bash
# 要求 Python 3.10+
pip install -r requirements.txt
```

依赖包括：Neo4j 驱动、`sentence-transformers`（BGE embedding）、`pymilvus`、FastAPI 等（见 `requirements.txt`）。

### 2.3 `.env` 配置

管道默认读取项目根目录 `.env`，也可用 `--env-file` 指定其他文件。**配置优先级**：命令行参数 > 环境变量 > `.env` > 代码默认值。

关键变量（敏感值以 `<...>` 占位，实际值见 `.env`，**不要提交到 Git**）：

| 变量 | 说明 | 默认 |
|------|------|------|
| `DOC2GEO_CLIENT_DIR` | 当前客户端目录，末级目录名即 `client_id` 与 Milvus collection 前缀 | `clients/xinkongantest` |
| `DOC2GEO_INPUT_DIR` | 可选外部原始材料目录，设置后自动同步到 `raw_docs` | 空（不设置） |
| `DOC2GEO_API_URL` | 通用 LLM 接口（OpenAI 兼容，填根地址） | `http://192.168.77.99:3000` |
| `DOC2GEO_API_KEY` | 通用 LLM Key | `<api-key>` |
| `DOC2GEO_MODEL` | 通用模型名 | `deepseek-v4-flash` |
| `DOC2GEO_LLM_TIMEOUT` | 单次 LLM 请求超时（秒） | `600` |
| `DOC2GEO_USE_MINERU` | PDF 解析后端：`required`/`auto`/`false` | `required` |
| `DOC2GEO_MINERU_API_URL` | MinerU 服务地址 | `http://192.168.77.187:8001` |
| `DOC2GEO_MINERU_BACKEND` | MinerU 后端（本地 OCR/版面分析） | `pipeline` |
| `DOC2GEO_MINERU_TABLE` | 是否识别表格 | `true` |
| `DOC2GEO_MINERU_FORMULA` | 是否识别公式（通常不需要） | `false` |
| `DOC2GEO_MINERU_REBUILD` | 是否强制重跑 MinerU | `true` |
| `DOC2GEO_MILVUS_HOST` / `PORT` | Milvus 地址 | `192.168.77.187` / `19530` |
| `DOC2GEO_EMBEDDING_MODEL` | 本地 BGE 模型路径 | 本地 `bge-base-zh` 快照 |
| `DOC2GEO_RAG_REBUILD` | 是否删除 collection 后重建 | `false` |
| `DOC2GEO_IMPORT_NEO4J` | 是否导入 Neo4j | `true` |
| `DOC2GEO_NEO4J_URI` / `USER` / `PASSWORD` | Neo4j 连接信息 | `bolt://192.168.77.187:7687` / `neo4j` / `<password>` |
| `DOC2GEO_FILL_GAPS` | 是否启用 LLM 缺口补齐 | `true` |
| `DOC2GEO_GAP_FILL_SCOPE` | 补齐范围 `core`(优先级0-2) / `all`(0-4) | `core` |
| `DOC2GEO_GAP_FILL_LIMIT` | 单次最多补齐 gap 数，0=全部 | `0` |
| `DOC2GEO_AUDIT_RELATIONS` | 是否启用 AI 关系审计 | `true` |
| `DOC2GEO_AUDIT_LIMIT` | 单次最多审核边数，0=全部 | `0` |
| `DOC2GEO_*_REASONING_EFFORT` | 各阶段思考模式（`none`=关闭深度思考，节约 token） | `none` |

> 兜底变量：`LLM_API_KEY` / `LLM_BASE_URL` / `LLM_MODEL` 可作为通用 LLM 配置的回退。

### 2.4 Agent 自动修复环境（可选）

运行 `python -m ingest.agent` 时才需要配置，可选择 Pi Agent 或 Claude Code CLI 作为失败后的代码修复后端。

| 变量 | 说明 |
|------|------|
| `DOC2GEO_AGENT_MODE` | `observe`（仅观察）/ `safe`（安全重试）/ `auto`（更激进） |
| `DOC2GEO_AGENT_REPAIR_BACKEND` | `pi` 或 `claude` |
| `DOC2GEO_AGENT_ALLOW_PI` / `ALLOW_CLAUDE` | 是否允许调用对应后端 |
| `DOC2GEO_AGENT_MAX_ROUNDS` | 最多修复轮数（默认 3） |
| `DOC2GEO_AGENT_RETRY_DELAY` | 临时网络/服务错误重试前等待秒数（默认 30） |
| `DOC2GEO_AGENT_PI_COMMAND` / `PI_ARGS` | Pi 启动命令与参数（默认 `npx -y @earendil-works/pi-coding-agent ...`） |
| `DOC2GEO_AGENT_CLAUDE_COMMAND` / `CLAUDE_ARGS` | Claude CLI（默认 `claude -p --permission-mode auto --verbose`） |

一键配置脚本（Pi 的 `~/.pi/agent/models.json` 与 Claude 的 `~/.claude/settings.json`）：

```bash
# Windows（PowerShell 5.1）
powershell -ExecutionPolicy Bypass -File scripts/setup_agents.ps1

# Linux / macOS
bash scripts/setup_agents.sh
```

---

## 3. 整体运行脚本

本项目的所有入口都在项目根目录下用 `python -m ...` 运行。默认读取 `.env` 中的 `DOC2GEO_CLIENT_DIR`。

### 3.1 全量运行（一次跑完 15 步）

```bash
# 使用 .env 里的默认 client
python -m ingest.pipeline

# 指定客户端
python -m ingest.pipeline --client-dir clients/baishan

# 指定原始材料目录，自动同步到 raw_docs 后跑全流程
python -m ingest.pipeline --client-dir clients/baishan --input-dir "E:\materials\baishan"
```

常用开关：

| 命令 | 作用 |
|------|------|
| `python -m ingest.pipeline --from-step <step>` | 从指定步骤开始（续跑失败步骤） |
| `python -m ingest.pipeline --only terms facts relations` | 只跑指定几步 |
| `python -m ingest.pipeline --force` | 强制重跑，忽略所有缓存 |
| `python -m ingest.pipeline --no-execute-ai` | 只做确定性解析+校验，不调 LLM |
| `python -m ingest.pipeline --skip-validate --skip-gaps --skip-rag` | 跳过对应可选步骤 |
| `python -m ingest.pipeline --fill-gaps --audit-relations` | 开启 AI 补齐 + 关系审计（可选步骤默认关闭） |
| `python -m ingest.pipeline --import-neo4j` | 额外执行 Neo4j 导入（默认关闭） |
| `python -m ingest.pipeline --rag-rebuild` | 删除旧 collection 后重建 RAG |

> 步骤名取值：`ingest, validate, document_routing, terms, facts, relations, resolve_conflicts, gaps, fill_gaps, audit_relations, repair_relations, audit_repairs, merge_export, neo4j_import, rag`。

### 3.2 增量运行

新增材料放入 `clients/{client}/manual_updates/`，然后：

```bash
# 只解析新文件 + 只对新文件做 terms/facts/relations，其余步骤基于全量数据重算
python -m ingest.incremental_update

# 指定客户端
python -m ingest.incremental_update --client-dir clients/xinkongan

# 强制模式：忽略所有缓存，重跑所有 LLM 步骤
python -m ingest.incremental_update --force
```

增量脚本会把新文件复制到 `raw_docs/`、写入 `.incremental_manifest.json`，再以 `--from-step ingest` 启动流水线。

### 3.3 Agent 监督运行（自动诊断/修复）

```bash
# 自动模式：失败后自动交给 Pi Agent 修复并从失败步骤继续
python -m ingest.agent --mode auto

# 安全模式（仅安全重试，显式授权后调用修复后端）
python -m ingest.agent --mode safe

# 观察模式（只记录诊断，不自动修复）
python -m ingest.agent --mode observe

# 向底层 pipeline 透传参数
python -m ingest.agent --mode auto -- --client-dir clients/baishan --skip-rag
```

---

## 4. 每步流程说明

整个管道共 15 步，按顺序执行。`ingest` 与必备步骤固定；`validate`、`fill_gaps`、`audit_relations`、`repair_relations`、`audit_repairs`、`neo4j_import`、`rag` 为可选（由 `.env` / 开关控制）。

| # | 步骤 | 作用 | 关键输出（`knowledge/`） | 可选 |
|---|------|------|--------------------------|------|
| 1 | `ingest` | 解析 `raw_docs`（PDF/DOCX/PPTX/XLSX/MD/图片），产出结构化段落与表格 | `document_outline.json`、`ingest_summary.json`、`chunks/text_sections.json`、`chunks/parameters.json` | 否 |
| 2 | `validate` | 校验解析结果质量（段落/页面/表格可用性） | — | 是 |
| 3 | `document_routing` | 低叙述价值材料压缩为可追溯摘要，其余保留全文（全文/摘要两种路由） | `document_routing.json`、`chunks/routed_text_sections.json` | 否 |
| 4 | `terms` | 抽取术语表，作为知识图谱**实体唯一入池入口** | `term_glossary.json` | 否 |
| 5 | `facts` | 抽取事实三元组，必要时补充 subject/object 实体 | `knowledge_graph.json` | 否 |
| 6 | `relations` | 抽取概念关系并合并进知识图谱 | `knowledge_graph.json` | 否 |
| 7 | `resolve_conflicts` | 解决新旧材料间实体/属性冲突（新值优先） | `knowledge_graph.json` | 否 |
| 8 | `gaps` | 检测结构性与语义性知识缺口 | `knowledge_gaps.json` | 否 |
| 9 | `fill_gaps` | LLM 生成候选观察与边，输出增强图 | `knowledge_graph_enhanced.json` | 是 |
| 10 | `audit_relations` | 审核 AI 补齐边，标 `pass`/`reject`/`pending` | `knowledge_graph_enhanced.json` | 是 |
| 11 | `repair_relations` | 为被拒边生成受约束修复候选 | `knowledge_graph_repair_report.json` | 是 |
| 12 | `audit_repairs` | 终审修复候选（`--only-pending`），只保留通过边 | `knowledge_graph_enhanced.json` | 是 |
| 13 | `merge_export` | 导出 `entities.csv` / `edges.csv`（拒/待审边不导出） | `import/entities.csv`、`import/edges.csv` | 否 |
| 14 | `neo4j_import` | 只清空当前 `client_id` 数据后导图入 Neo4j | — | 是 |
| 15 | `rag` | 基于 `text_sections.json` 构建 Milvus collection | Milvus `{client_id}_rag` | 是 |

### 各步骤单独运行命令

| 步骤 | 单独运行命令 |
|------|--------------|
| `ingest` | `python -m ingest.cli --client-dir clients/x` |
| `validate` | `python -m ingest.cli --client-dir clients/x --validate` |
| `document_routing` | `python -m ingest.document_routing.orchestrator --client-dir clients/x --resume --execute` |
| `terms` | `python -m ingest.term_extraction.orchestrator --client-dir clients/x --resume --execute` |
| `facts` | `python -m ingest.fact_extraction.orchestrator --client-dir clients/x --resume --execute` |
| `relations` | `python -m ingest.relation_extraction.orchestrator --client-dir clients/x --resume --execute` |
| `resolve_conflicts` | `python -m ingest.conflict_resolution --client-dir clients/x` |
| `gaps` | `python -m ingest.gap_detection.orchestrator --client-dir clients/x --resume --execute` |
| `fill_gaps` | `python -m ingest.kg_construction.fill_gaps --client-dir clients/x --api-key <k> --base-url <url> --model <m>` |
| `audit_relations` | `python -m ingest.kg_construction.audit_relations --client-dir clients/x --api-key <k> --base-url <url> --model <m>` |
| `repair_relations` | `python -m ingest.kg_construction.repair_relations --client-dir clients/x --api-key <k> --base-url <url>` |
| `audit_repairs` | `python -m ingest.kg_construction.audit_relations --client-dir clients/x --api-key <k> --base-url <url> --model <m> --only-pending` |
| `merge_export` | `python -m ingest.kg_construction.merge_and_export --client-dir clients/x` |
| `neo4j_import` | `python -m ingest.kg_construction.import_to_neo4j --uri bolt://192.168.77.187:7687 --user neo4j --password <pwd> --client-dir clients/x` |
| `rag` | `python -m ingest.rag_build.build_rag --client-dir clients/x --milvus-host 192.168.77.187 --milvus-port 19530 --skip-test` |

> 直接运行 `python -m ingest.pipeline` 会自动按上面的命令依次调用，并把每步日志写到 `clients/{client}/knowledge/.pipeline_logs/`。

---

## 5. 目录结构与各文件职责

### 5.1 根目录

| 文件/目录 | 作用 | 运行命令 |
|-----------|------|----------|
| `README.md` | 本说明文档 | — |
| `.env` | 环境配置（客户端、LLM、MinerU、Milvus、Neo4j、Agent） | — |
| `requirements.txt` | Python 依赖清单 | `pip install -r requirements.txt` |
| `models.json` | Pi Agent 的 provider/model 配置 | — |
| `settings.json` | Claude Code CLI 配置 | — |
| `import_crawl.py` | 爬取结果导入 / 检索 Milvus 的辅助脚本 | `python import_crawl.py` |
| `AGENTS.md` / `CLAUDE.md` | 面向 AI 智能体的工程规范 | — |
| `ingest/` | 核心管道（见 5.2） | — |
| `docker-build/` | MCP + 可视化的 Docker 构建（见 5.6） | — |
| `scripts/` | 运维 / 诊断 / 导出 / Agent 配置脚本（见 5.7） | — |
| `sources/` | 原始样例材料 | — |
| `knowledge-gap-assessment/` | 知识缺口评估的可视化导出 | — |
| `article_generator/` | **历史遗留**：旧版文章生成（引用了已废弃的旧 MCP 端口，建议改用 `ingest/article_generation/`） | — |
| `doc2geo-versioned-update/` | 历史版本更新日志 | — |

### 5.2 `ingest/` 核心模块

| 文件 | 作用 | 运行命令 |
|------|------|----------|
| `pipeline.py` | 端到端编排器：15 步、状态跟踪、日志、续跑/强制 | `python -m ingest.pipeline` |
| `cli.py` | 文档解析入口（`ingest` 步骤）与 `--validate` | `python -m ingest.cli --client-dir clients/x` |
| `incremental_update.py` | 增量更新入口（见 3.2） | `python -m ingest.incremental_update` |
| `conflict_resolution.py` | 新旧材料实体/属性冲突消解 | `python -m ingest.conflict_resolution --client-dir clients/x` |
| `entity_resolution.py` | 实体去重 / 消歧辅助库 | 内部调用 |
| `extraction_input.py` | 抽取阶段输入构建库 | 内部调用 |
| `outline.py` / `section_text.py` | 文档大纲 / 段落正文切片库 | 内部调用 |
| `quality.py` / `validate.py` | 解析质量与校验库 | 内部调用 |
| `models.py` | 数据结构定义 | 内部调用 |

子包：

| 子包 | 作用 | 运行命令 |
|------|------|----------|
| `document_routing/` | 全文/摘要路由 | `python -m ingest.document_routing.orchestrator ...` |
| `term_extraction/` | 术语抽取（实体池入口） | `python -m ingest.term_extraction.orchestrator ...` |
| `fact_extraction/` | 事实三元组抽取 | `python -m ingest.fact_extraction.orchestrator ...` |
| `relation_extraction/` | 概念关系抽取 | `python -m ingest.relation_extraction.orchestrator ...` |
| `gap_detection/` | 结构/语义缺口检测 | `python -m ingest.gap_detection.orchestrator ...` |
| `llm/client.py` | OpenAI 兼容 LLM 客户端库 | 内部调用 |
| `parsers/` | `pdf_parser`、`docx_parser`、`pptx_parser`、`xlsx_parser`、`md_parser`、`txt_parser`、`mineru_adapter`（MinerU 输出适配） | 内部调用 |

### 5.3 `ingest/kg_construction/` 与 `ingest/rag_build/`

| 文件 | 作用 | 运行命令 |
|------|------|----------|
| `fill_gaps.py` | LLM 缺口补齐 | `python -m ingest.kg_construction.fill_gaps ...` |
| `audit_relations.py` | 关系边审计（含 `--only-pending` 终审） | `python -m ingest.kg_construction.audit_relations ...` |
| `repair_relations.py` | 被拒边修复候选生成 | `python -m ingest.kg_construction.repair_relations ...` |
| `merge_and_export.py` | 导出 `entities.csv` / `edges.csv` | `python -m ingest.kg_construction.merge_and_export --client-dir clients/x` |
| `import_to_neo4j.py` | 导入 Neo4j（只清当前 client） | `python -m ingest.kg_construction.import_to_neo4j ...` |
| `query.py` | Neo4j 查询工具 | `python -m ingest.kg_construction.query --uri bolt://192.168.77.187:7687 --password <pwd>` |
| `visualization.py` | 本地图谱可视化 FastAPI 服务 | `python -m ingest.kg_construction.visualization --port 8222` |
| `build_chroma.py` | Chroma 向量库构建（辅助） | `python -m ingest.kg_construction.build_chroma` |
| `fill_gaps_v2.py` / `merge_runs.py` | 旧版补齐 / 多轮结果合并（辅助） | — |
| `kg_viewer.html` | 可视化前端页面（D3.js） | — |
| `rag_build/build_rag.py` | 构建 Milvus RAG collection | `python -m ingest.rag_build.build_rag ...` |
| `rag_build/test_rag.py` | RAG 检索测试 | `python -m ingest.rag_build.test_rag ...` |

### 5.4 `ingest/agent/`（监督智能体）

| 文件 | 作用 |
|------|------|
| `__main__.py` / `main.py` | Agent 入口，解析 CLI 与 `.env` | 
| `supervisor.py` | 监督循环：跑 pipeline → 读失败日志 → 诊断 → 修复 → 续跑 |
| `diagnostics.py` / `llm_diagnoser.py` | 规则诊断 + LLM 二次诊断 |
| `repair.py` | 调用 Pi / Claude 修复；`policy.py` 定义允许的修复动作 |
| `validation.py` / `report.py` / `models.py` | 校验、报告、配置模型 |

运行：`python -m ingest.agent --mode auto [-- pipeline 参数]`

### 5.5 `ingest/article_generation/`（基于知识图谱生成文章）

| 文件 | 作用 |
|------|------|
| `generate.py` | 基于 Neo4j 图谱 + LLM 生成技术文章 |
| `extract_topic.py` | 从文本抽取主题 |
| `verify_fact.py` | 事实核验 |
| `evaluate.py` | 文章质量评估 |

### 5.6 `docker-build/`（MCP + 可视化，端口 8500 / 8501）

| 文件 | 作用 |
|------|------|
| `server.py` | MCP 服务主程序（**11 个工具**，Streamable HTTP） |
| `visualization.py` | 图谱可视化 FastAPI 后端（8501） |
| `kg_viewer.html` | D3.js 图谱前端 |
| `start.sh` | 容器内同时启动 MCP + 可视化 |
| `Dockerfile` / `docker-compose.yml` | 镜像构建与编排 |
| `requirements.txt` / `README.md` | 依赖 / 部署说明 |

MCP 客户端配置示例（Streamable HTTP）：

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

### 5.7 `scripts/`（运维/诊断脚本）

| 文件/目录 | 作用 | 运行命令 |
|-----------|------|----------|
| `setup_agents.ps1` / `setup_agents.sh` | 一键配置 Pi / Claude 环境 | 见 2.4 |
| `compare_kg_clients.py` | 对比多客户知识图谱 | `python scripts/compare_kg_clients.py` |
| `export_enhanced.py` / `export_neo4j.py` | 导出增强图 / Neo4j 数据 | `python scripts/export_neo4j.py` |
| `term_extraction_cli.py` | 术语抽取命令行工具 | `python scripts/term_extraction_cli.py` |
| `testapi.py` | LLM API 连通性测试 | `python scripts/testapi.py` |
| `diagnostics/` | 边分析、缺口分析、数据检查、embedding 测试 | `python scripts/diagnostics/<file>.py` |
| `probes/` | API 探针、术语抽取探针 | `python scripts/probes/<file>.py` |
| `KG_Supplementary_Materials/` | 文章生成用行业补充材料 | — |

---

## 6. 客户端目录结构

每个客户数据独立存放在 `clients/{client_id}/`：

```
clients/{client_id}/
├── raw_docs/                  # 原始材料（PDF/DOCX/PPTX/XLSX/MD/图片）
├── manual_updates/            # 增量更新材料（处理后归档到 processed/）
│   └── processed/
└── knowledge/
    ├── chunks/                # text_sections.json、parameters.json
    ├── document_outline.json
    ├── ingest_summary.json
    ├── document_routing.json
    ├── term_glossary.json     # 实体池
    ├── knowledge_graph.json   # 只读：确定性抽取结果
    ├── knowledge_graph_enhanced.json  # AI 补齐 + 审计结果
    ├── knowledge_gaps.json
    ├── import/                # entities.csv、edges.csv
    ├── .pipeline_state.json   # 步骤状态
    ├── .pipeline_logs/        # 每步日志
    └── mineru/                # MinerU 解析缓存
```

---

## 7. 服务与端口速查

| 服务 | 地址 |
|------|------|
| MCP（Streamable HTTP） | `http://192.168.77.187:8500/mcp` |
| 图谱可视化（Docker） | `http://192.168.77.187:8501` |
| 本地可视化 | `http://localhost:8222`（`--port` 可改） |
| Neo4j Browser | `http://192.168.77.187:7474` |
| Neo4j Bolt | `bolt://192.168.77.187:7687` |
| Attu（Milvus） | `http://192.168.77.187:9092` |
| Milvus | `192.168.77.187:19530` |
| MinerU | `http://192.168.77.187:8001` |
| LLM API | `http://192.168.77.99:3000` |
# doc2geo：文档 → 知识图谱 & RAG 管道

> 本文档为项目唯一说明文档，已合并原 `README.md` 与 `docs/project-guide.md`，并保留每个流程的详细操作说明。
> 与当前代码保持一致：共 **15 个流水线步骤**、**单一 MCP 服务（端口 8500）**；历史遗留目录（`mcp_server/`、`combined_mcp/`、`crawl_web/` 及根目录旧脚本）已删除，本文不再涉及。

doc2geo 将客户技术文档自动转化为 AI 搜索引擎优化的内容资产：从原始文档解析出发，经过术语抽取、事实三元组抽取、概念关系抽取、知识图谱缺口检测与补齐、AI 关系审计与修复，最终导出为 Neo4j 知识图谱和 Milvus RAG 向量库，并支持基于知识图谱的文章生成与评估。

---

## 1. 说明

### 1.1 三层架构

| 层 | 职责 | 关键组件 |
|----|------|----------|
| Layer 1 确定性解析 | 纯 Python 解析管道，无 LLM 参与，将原始文档转为结构化 JSON | MinerU + `ingest/parsers/` |
| Layer 2 LLM 编排 | 术语/事实/关系抽取、冲突消解、缺口检测与补齐、跨模型审计与修复、CSV 导出、Neo4j 导入、RAG 构建 | `ingest/pipeline.py` + 各子包 |
| Layer 3 服务 | 知识图谱 Cypher 查询、RAG 检索、图谱可视化、文章生成 | Docker MCP（8500）、`docker-build/` |

- **Layer 1** 支持格式：`.docx, .pdf, .pptx, .xlsx, .md, .txt, .png, .jpg, .jpeg`；MinerU 3.4.5 作为 PDF/DOCX/PPTX/XLSX/图片 的后端解析器，图片（PNG/JPG/JPEG）自动使用 OCR 模式。输出 `text_sections.json`、`parameters.json`、`document_outline.json`、`ingest_summary.json`。
- **Layer 2** 依次为：术语抽取 → 事实三元组抽取 → 概念关系抽取 → 文档路由 → 冲突消解 → 知识缺口检测 → AI 缺口补齐 → AI 关系审计 → 关系修复 → 修复终审 → CSV 导出与 Neo4j 导入 → Milvus RAG 构建。
- **Layer 3** 文章生成中禁止暴露知识图谱结构表述（如 `--[relation]-->`、`正如知识图谱中...`），需将关系内化为自然语言技术描述。

### 1.2 关键设计

- **客户隔离**：所有数据按 `clients/{client_id}` 存放；Neo4j 单库通过 `client_id` 做逻辑隔离，Milvus 每客户一个 collection。
- **实体池唯一入口**：术语抽取是知识图谱实体唯一的入池入口；事实/关系阶段只能引用已有实体，不可新建。
- **标题结构分析 + 主题分组切片**：terms/facts/relations 三个抽取阶段共用同一套标题分析和切片逻辑（见第 5 节）。
- **续跑与强制**：`--resume`（默认，复用 `.response.json` 缓存）vs `--force`（忽略缓存，强制重新调用 LLM）。
- **双模型闭环审计**：模型 A 补齐缺口 → 模型 B 审计/修复驳回边 → 模型 A 终审修复候选（`--only-pending`），只导出 `pass` 的边。
- **状态可追踪**：每客户目录下 `knowledge/.pipeline_state.json` 记录步骤状态，`knowledge/.pipeline_logs/{step}.log` 记录每步日志。

### 1.3 技术栈

Python 3.10 · Neo4j 5.x · Milvus 2.x · BGE（`bge-base-zh`）· DeepSeek（`deepseek-v4-flash`）· Docker MCP（FastMCP）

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
# 要求 Python 3.10（MinerU 后端建议 3.10/3.11）
pip install -r requirements.txt
```

依赖包括：Neo4j 驱动、`sentence-transformers`（BGE embedding）、`pymilvus`、FastAPI 等（见 `requirements.txt`）。

### 2.3 MinerU 服务详情

- 版本：MinerU 3.4.5，部署于 192.168.77.187（双 GTX 1070 Ti GPU 加速）
- API 端点：`http://192.168.77.187:8001/file_parse`；异步用 `POST /tasks`（适合大文档）
- 健康检查：`GET http://192.168.77.187:8001/health`；Swagger：`http://192.168.77.187:8001/docs`
- 大文档建议：≤50 页直接提交；>50 页客户端分片提交（每片 20-50 页）
- 重试策略：HTTP 409（任务失败，如 CUDA OOM）和 5xx 延迟 45s 重试，最多 3 次；400/422 不重试
- 环境变量：`DOC2GEO_MINERU_RETRIES`（默认 3）、`DOC2GEO_MINERU_RETRY_DELAY`（默认 45）

### 2.4 `.env` 配置

管道默认读取项目根目录 `.env`，也可用 `--env-file` 指定其他文件。**配置优先级**：命令行参数 > 环境变量 > `.env` > 代码默认值。

关键变量（敏感值以 `<...>` 占位，实际值见 `.env`，**不要提交到 Git**）：

| 变量 | 说明 | 默认 |
|------|------|------|
| `DOC2GEO_CLIENT_DIR` | 当前客户端目录，末级目录名即 `client_id` 与 Milvus collection 前缀 | `clients/xinkongantest` |
| `DOC2GEO_INPUT_DIR` | 可选外部原始材料目录，设置后自动同步到 `raw_docs` | 空 |
| `DOC2GEO_API_URL` | 通用 LLM 接口（OpenAI 兼容，填根地址） | `http://192.168.77.99:3000` |
| `DOC2GEO_API_KEY` | 通用 LLM Key | `<api-key>` |
| `DOC2GEO_MODEL` | 通用模型名 | `deepseek-v4-flash` |
| `DOC2GEO_LLM_TIMEOUT` | 单次 LLM 请求超时（秒） | `600` |
| `DOC2GEO_USE_MINERU` | PDF 解析后端：`required`/`auto`/`false` | `required` |
| `DOC2GEO_MINERU_API_URL` | MinerU 服务地址 | `http://192.168.77.187:8001` |
| `DOC2GEO_MINERU_TABLE` | 是否识别表格 | `true` |
| `DOC2GEO_MINERU_FORMULA` | 是否识别公式 | `false` |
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
| `DOC2GEO_*_REASONING_EFFORT` | 各阶段思考模式：`none`=关闭深度思考（JSON 抽取推荐）/`auto`/`high`/`max` | 抽取类 `none` |

> 兜底变量：`LLM_API_KEY` / `LLM_BASE_URL` / `LLM_MODEL` 可作为通用 LLM 配置的回退。

### 2.5 Agent 外部修复工具环境搭建（可选）

`python -m ingest.agent` 在 `auto` 模式下可调用外部 AI 编码工具自动修复代码，后端为 Pi Agent 或 Claude Code CLI，两者都需要 Node.js。

**1. 安装 Node.js（前置依赖）**

```powershell
node --version   # 需要 v18+
npm --version
```

如遇 npm 全局安装权限错误（EACCES）：

```powershell
mkdir "$env:APPDATA\npm"
npm config set prefix "$env:APPDATA\npm"
# 将 %APPDATA%\npm 加入系统 PATH
```

**2. 安装 Claude Code CLI**

```powershell
npm install -g @anthropic-ai/claude-code
claude -p "hello"   # 验证
```

安装后需通过 API Key 或兼容代理登录；`repair.py` 会自动在 `%APPDATA%\npm`、`C:\Program Files\nodejs` 等目录搜索 `claude.cmd`。

**3. 配置 Pi Agent**（无需全局安装，通过 npx 拉起，但需 provider 配置）

创建 `~/.pi/agent/models.json`（内容见 `scripts/setup_agents.ps1` / `.sh` 自动生成）：

```json
{
  "providers": {
    "doc2geo": {
      "baseUrl": "http://192.168.77.99:3000/v1",
      "api": "openai-completions",
      "apiKey": "sk-xxx",
      "authHeader": true,
      "compat": { "supportsDeveloperRole": false, "supportsReasoningEffort": false },
      "models": [{
        "id": "deepseek-v4-flash",
        "name": "doc2geo deepseek-v4-flash",
        "reasoning": false,
        "input": ["text"],
        "contextWindow": 128000,
        "maxTokens": 8192,
        "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
      }]
    }
  }
}
```

> `compat.supportsReasoningEffort: false` + `reasoning: false` 确保不触发思考模式，避免 token 浪费和超时。

一键配置脚本（自动生成上面的 JSON + Claude settings.json）：

```bash
powershell -ExecutionPolicy Bypass -File scripts/setup_agents.ps1   # Windows
bash scripts/setup_agents.sh                                       # Linux / macOS
```

**4. 已知问题与内置修复**（`repair.py` 已处理，无需手动干预）

| 问题 | 原因 | 代码中的修复 |
|------|------|-------------|
| `npx` not found | Node.js 不在 PATH | `_resolve_pi_command()` 搜索 3 个目录 |
| Pi 调用超时 | 思考模式消耗 token | 自动注入 `--thinking off` 到 pi_args |
| Dashscope API 不兼容 | 注入 `OPENAI_*` 覆盖 Pi 配置 | `_pi_env()` 检测到 `--provider`/models.json 时不注入 `OPENAI_*` |

### 2.6 Agent 修复后端 `.env` 配置

| 环境变量 | 值 | 说明 |
|----------|-----|------|
| `DOC2GEO_AGENT_REPAIR_BACKEND` | `pi` / `claude` | 选择外部修复后端 |
| `DOC2GEO_AGENT_ALLOW_PI` / `ALLOW_CLAUDE` | `true`/`false` | 是否允许调用 |
| `DOC2GEO_AGENT_PI_COMMAND` / `PI_ARGS` | 见下 | Pi 启动命令与参数 |
| `DOC2GEO_AGENT_PI_TIMEOUT_S` | 秒 | Pi 单次修复超时（默认 3600） |
| `DOC2GEO_AGENT_CLAUDE_COMMAND` / `CLAUDE_ARGS` | 见下 | Claude CLI 命令与参数 |
| `DOC2GEO_AGENT_MODE` | `observe` / `safe` / `auto` | 运行模式 |
| `DOC2GEO_AGENT_MAX_ROUNDS` | 整数 | 最多修复轮数（默认 3） |
| `DOC2GEO_AGENT_RETRY_DELAY` | 秒 | 临时错误重试间隔（默认 30） |

```dotenv
# Pi 后端（用 npx 拉起，--provider doc2geo 让 Pi 用自己的 models.json）
DOC2GEO_AGENT_PI_COMMAND=npx
DOC2GEO_AGENT_PI_ARGS=-y @earendil-works/pi-coding-agent --provider doc2geo --model deepseek-v4-flash -p

# Claude 后端（要求本机能跑 claude -p "hello"）
DOC2GEO_AGENT_CLAUDE_COMMAND=claude
DOC2GEO_AGENT_CLAUDE_ARGS=-p --permission-mode auto --verbose
```

---

## 3. 整体运行脚本

所有入口都在项目根目录用 `python -m ...` 运行，默认读取 `.env` 的 `DOC2GEO_CLIENT_DIR`。

### 3.1 全量运行（一次跑完 15 步）

```powershell
# 使用 .env 里的默认 client
python -m ingest.pipeline

# 指定客户端
python -m ingest.pipeline --client-dir clients/baishan

# 指定原始材料目录，自动同步到 raw_docs 后跑全流程
python -m ingest.pipeline --client-dir clients/baishan --input-dir "E:\materials\baishan"

# 失败后继续（已成功且产物仍存在的步骤会跳过，从失败步骤接续）
python -m ingest.pipeline

# 从某一步开始重跑；--force 表示该步骤及其后续步骤不复用总控完成状态
python -m ingest.pipeline --from-step facts --force

# 只执行解析与校验，不调用 LLM
python -m ingest.pipeline --no-execute-ai
```

常用开关：

| 命令 | 作用 |
|------|------|
| `--from-step <step>` | 从指定步骤开始（续跑失败步骤） |
| `--only terms facts relations` | 只跑指定几步 |
| `--force` | 强制重跑，忽略所有缓存 |
| `--no-execute-ai` | 只做确定性解析+校验，不调 LLM |
| `--skip-validate --skip-gaps --skip-rag` | 跳过对应可选步骤 |
| `--structural-gaps-only` | 只做零成本的结构性缺口检测 |
| `--fill-gaps --audit-relations` | 开启 AI 补齐 + 关系审计（开关受 `.env` 控制） |
| `--import-neo4j` | 额外执行 Neo4j 导入 |
| `--rag-rebuild` | 删除旧 collection 后重建 RAG |
| `--collection my_collection` | 覆盖默认 `{client}_rag` collection 名 |

> 步骤名取值：`ingest, validate, document_routing, terms, facts, relations, resolve_conflicts, gaps, fill_gaps, audit_relations, repair_relations, audit_repairs, merge_export, neo4j_import, rag`。

### 3.2 增量运行

客户已有知识图谱、只需追加新文档时使用，只处理新文件，下游步骤基于完整图谱重新分析。

**操作步骤**：把新文档放入 `clients/{name}/manual_updates/`，然后：

```powershell
python -m ingest.incremental_update
# 或指定客户目录
python -m ingest.incremental_update --client-dir clients/huanwei8_28
# 强制模式：忽略所有缓存，重跑所有 LLM 步骤
python -m ingest.incremental_update --force
```

**各步骤处理方式**：

| 步骤 | 旧文件 | 新文件 |
|------|--------|--------|
| ingest | 跳过（已在 json 中） | MinerU 解析，追加到 text_sections.json |
| validate | 跳过 | ✅ 校验新段落 |
| document_routing | 跳过 | ✅ 路由新文档 |
| terms | 跳过（有 prompt 缓存） | ✅ LLM 提取术语 |
| facts | 跳过（有 `.fact.response.json` 缓存） | ✅ LLM 提取三元组 |
| relations | 跳过（有 `.relation.response.json` 缓存） | ✅ LLM 提取关系 |
| resolve_conflicts | ✅ 新旧实体/属性冲突消解（新值优先） | — |
| gaps | ✅ 基于完整图谱重新分析 | — |
| fill_gaps / audit_relations / repair / audit_repairs | ✅ 重新补齐与审核 | — |
| merge_export | ✅ 重新导出 CSV | — |
| neo4j_import | ✅ 重新导入 Neo4j | — |
| rag | ✅ 重建 Milvus | — |

> **原理**：`manual_updates/` 中的文件会复制到 `raw_docs/`（处理后归档到 `manual_updates/processed/`），ingest 自动跳过已解析文件（按文件名检测），只解析新文件并追加。下游 terms/facts/relations 用 `--resume` 跳过已有缓存；gaps 及之后步骤基于完整数据重跑。

### 3.3 Agent 监督运行（自动诊断/修复）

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

- 三种模式：`observe`（只观察不操作）/ `safe`（安全重试，默认）/ `auto`（自动修复）
- 诊断流程：规则优先诊断 →（可选）LLM 二次诊断 → 策略决策 → 执行修复 → 验证
- 可识别失败类型：依赖缺失、配置缺失、编码错误、临时文件、LLM 瞬态失败、连接失败、嵌入模型缺失、修复状态过期、Neo4j 未解析边、代码错误
- Pi Agent 实时输出：`invoke_pi` 用 Popen + 独立线程逐行流式输出 stdout/stderr

---

## 4. 每步流程详细说明

管道共 15 步，按顺序执行。`ingest` 与必备步骤固定；`validate`、`fill_gaps`、`audit_relations`、`repair_relations`、`audit_repairs`、`neo4j_import`、`rag` 为可选。

#### 1. ingest — 解析原始文档

- 作用：解析 `raw_docs`（PDF/DOCX/PPTX/XLSX/MD/图片）为结构化段落与表格
- 命令：`python -m ingest.cli --client-dir <dir>`
- 输出：`document_outline.json`、`ingest_summary.json`、`chunks/text_sections.json`、`chunks/parameters.json`
- 详情：PDF/DOCX/PPTX/XLSX/图片优先使用 MinerU 后端（图片自动 OCR），MD/TXT 用内置 parser；支持断点（已解析文件按文件名跳过）

#### 2. validate — 校验解析质量（可选）

- 作用：校验解析出的段落、页面、表格是否可用
- 命令：`python -m ingest.cli --client-dir <dir> --validate`

#### 3. document_routing — 文档路由（full/brief）

- 作用：对每份文档判断走「全文」或「摘要」两种模式，此阶段不修改原始 sections，只写入第二份 section 文件供下游抽取
- 命令：`python -m ingest.document_routing.orchestrator --client-dir <dir> --resume --execute`
- 关键设计：
  - `brief` 仅用于「单条证据型文档」——专利证书、合规证书、许可证、奖项、注册提取、测试/评估报告，压缩为 1-2 句带溯源的事实
  - 其余（公司介绍、产品技术说明、能力描述、流程、案例、对比、战略、通讯录、规格矩阵、宣传材料、视频字幕、演讲稿等）一律 `full`
  - 存疑时默认 `full`；用文件名/标题/标题层级作提示，但以内容样本为准
  - 输出：`document_routing.json` + `chunks/routed_text_sections.json`

#### 4. terms — 术语抽取（实体池唯一入口）

- 命令：`python -m ingest.term_extraction.orchestrator --client-dir <dir> --execute --resume`
- 输出：`term_glossary.json`
- 关键设计：
  - 自包含 prompt（文档文本内联在 prompt 中）
  - **标题结构分析 + 主题分组切片**（与 facts/relations 共用，详见第 5 节）
  - 按 source_file 聚合，再按 `--max-chars`（默认 2000）自动拆分，超限 part 递归拆成 subpart
  - 单文档失败不影响 Pipeline 继续；JSON 恢复处理 reasoning 模型截断输出
  - `--resume` 跳过已处理文档；`--force` 强制忽略缓存重新调用 LLM

#### 5. facts — 事实三元组抽取

- 命令：`python -m ingest.fact_extraction.orchestrator --client-dir <dir> --execute --resume`
- 输出：`knowledge_graph.json`
- 关键设计：
  - 直接 LLM API 调用（`ingest/llm/client.py`，零依赖 stdlib only，OpenAI 兼容）
  - **标题结构分析 + 主题分组切片**（与 terms/relations 共用），`max_chars` 默认 1000（比 terms 更细）
  - **section 超长拆分**四层递进：整段 ≤ max_chars 直接返回 → 按 paragraph 累积超限关闭 → 单 paragraph 仍超限 `_split_text()` 按行→句子→硬切 → `_merge_overlap()` 前 chunk 尾部 80 字作「上文：」前缀
  - 每个 chunk 只匹配当前片段中出现的术语作为 subject 候选
  - **主体实体自动注入** `_detect_primary_entity()`：通过文档频率×5 + 中文名含「公司」+10 等评分自动识别客户公司实体，即使文档未显式提及公司名也注入，使使命/愿景/价值观等隐含属性能关联到公司
  - **实体池锁定**：术语阶段为唯一实体入口；事实阶段不可建新实体，仅允许为显式联系方式（如「咨询热线:400-999-8488」）创建 contact 实体
  - 失败 chunk 递归拆小重试（深度限制 3 层）；断点续跑用 `.fact.response.json` 缓存

#### 6. relations — 概念关系抽取

- 命令：`python -m ingest.relation_extraction.orchestrator --client-dir <dir> --execute --resume`
- 输出：合并进 `knowledge_graph.json`
- 关键设计：
  - 6 种关系类型：`is_a`、`depends_on`、`enhances`、`competes_with`、`synonym_of`、`part_of`
  - 标题结构分析 + 主题分组切片（共用），`max_chars` 默认 1000（CLI 可覆盖到 4000）
  - section 超长拆分 + 80 字 overlap + 递归拆小（与 facts 相同）；少于两个实体的 chunk 直接跳过
  - 断点续跑用 `.relation.response.json` 缓存

#### 7. resolve_conflicts — 新旧材料冲突消解

- 作用：解决增量更新中新旧材料之间的实体与属性冲突
- 命令：`python -m ingest.conflict_resolution --client-dir <dir>`
- 关键设计：
  - 读取 `.incremental_manifest.json` 获取新文件列表
  - **确定性边冲突检测**：同源同关系但不同目标的新旧边，移除旧边
  - **LLM 语义冲突检测**：对每个实体将所有新旧边和观察值交给 LLM，检测语义否定/矛盾（如「有A产品」被「没有A产品」否定），移除被否定的旧事实

#### 8. gaps — 知识缺口检测

- 命令：`python -m ingest.gap_detection.orchestrator --client-dir <dir> --execute --resume`
- 输出：`knowledge_gaps.json`
- 结构性缺口类型：`missing_definition`、`missing_variant`、`no_semantic_relations`、`low_connectivity`、`orphan_entity`
- 优先级顺序：`missing_definition > orphan_entity > no_semantic_relations > low_connectivity > missing_variant`

#### 9. fill_gaps — AI 自动补齐缺口（可选）

- 命令：`python -m ingest.kg_construction.fill_gaps --client-dir <dir> --api-key <key> --base-url <url> --model <model> --gap-scope core`
- 补齐范围：`core` 只处理优先级 0-2（missing_definition、orphan_entity、no_semantic_relations）；`all` 处理优先级 0-4（额外含 low_connectivity、missing_variant）
- 关键设计：
  - 每 10 个 gap 保存 checkpoint（`knowledge_graph_enhanced_partial.json`）；支持逗号分隔模型回退
  - `knowledge_graph.json` 永不修改，所有变更写入 `knowledge_graph_enhanced.json`
  - AI 生成的观察用 `定义(补齐):` 或 `变体(补齐):` 前缀；AI 边必须含 `confidence: "ai_generated"`

#### 10. audit_relations — 审计 AI 补齐边（可选）

- 命令：`python -m ingest.kg_construction.audit_relations --client-dir <dir> --api-key <key> --base-url <url> --model <model>`
- 关键设计：
  - 只审核 `confidence == "ai_generated"` 的边（定义和别名的幻觉率 <5%，不需审计）
  - 跨模型审核（用不同于生成时的模型）；审计结果写 `audit_verdict: "pass"|"reject"` + `audit_reason` 到边对象

#### 11. repair_relations — 为被拒边生成修复候选（可选）

- 命令：`python -m ingest.kg_construction.repair_relations --client-dir <dir> --api-key <key> --base-url <url>`
- 关键设计：
  - 被拒边永不覆盖，只能反转端点方向和/或改变关系类型（受 `VALID_RELATIONS` 白名单约束）
  - 修复候选标记 `audit_verdict: "pending"`，必须有唯一 `candidate_id`

#### 12. audit_repairs — 终审修复候选（可选）

- 命令：`python -m ingest.kg_construction.audit_relations --client-dir <dir> --only-pending --api-key <key> --base-url <url> --model <model>`
- 关键设计：跨模型循环——模型A补齐 → 模型B审计与修复 → 模型A终审；只有通过的修复边最终保留

#### 13. merge_export — 导出 CSV

- 命令：`python -m ingest.kg_construction.merge_and_export --client-dir <dir>`
- 关键设计：
  - 自动检测 `knowledge_graph_enhanced.json` → 回退 `knowledge_graph.json`；可合并 legacy `knowledge_gaps_filled.json`
  - `reject` 和 `pending` 的边不导出；输出 `import/entities.csv`、`import/edges.csv`

#### 14. neo4j_import — 导入 Neo4j（可选）

- 命令：`python -m ingest.kg_construction.import_to_neo4j --uri bolt://192.168.77.187:7687 --user neo4j --password <pwd> --client-dir <dir>`
- 关键设计：按 client_id 逻辑隔离，只清空当前客户数据；自动创建索引和关系

#### 15. rag — 构建 Milvus RAG（可选）

- 命令：`python -m ingest.rag_build.build_rag --client-dir <dir> --milvus-host 192.168.77.187 --milvus-port 19530 --skip-test`
- 关键设计：BAAI/bge-base-zh 生成 embedding；IVF_FLAT 索引 + COSINE 相似度；按客户隔离 collection；支持整库重建（`--rag-rebuild`）和增量复用

---

## 5. 标题结构分析与切片逻辑

terms/facts/relations 三个抽取阶段共用同一套标题分析和切片逻辑，确保 LLM 处理每个 chunk 时能正确理解内容归属关系。

### 5.1 为什么需要标题分析

MinerU 等解析器提取文本时，所有标题通常被压平成同一 `level`（如 `level=2`），丢失了层级关系。例如产品手册中「E101一体式电涡流传感器」（主题标题）和「产品参数」（子标题）都是 level=2，但语义层级不同。标题分析通过 LLM 或规则恢复这种层级关系。

### 5.2 流程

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

### 5.3 各阶段参数对比

| 参数 | term_extraction | fact_extraction | relation_extraction |
|------|----------------|----------------|-------------------|
| 标题结构分析 | ✅ LLM + 规则回退 | ✅ LLM + 规则回退 | ✅ LLM + 规则回退 |
| max_chars | 2000 | 1000 | 1000（CLI 可覆盖到 4000） |
| overlap_chars | 无 | 80 | 80 |
| 递归拆小深度 | ≤2 | ≤3 | ≤3 |
| 拆小后过滤 | 无 | 无 | 实体<2 的子 chunk 丢弃 |

### 5.4 上下文传递机制

| 场景 | 机制 |
|------|------|
| 同一 section 超长拆分 | 80 字 overlap：「上文：…」前缀 |
| 同主题组内子标题 | `[上下文: E101一体式电涡流传感器]` 前缀 |
| 不同主题组之间 | 无 overlap（合理，不同产品间不需要衔接） |

### 5.5 `--force` 与缓存

- `--resume` 单独使用：复用 `.response.json` 缓存文件，跳过已处理的 chunk
- `--force`：不仅让 pipeline 不跳过步骤，还让 term/fact/relation 三个模块忽略缓存文件，强制重新调用 LLM
- 适用于修改了 system prompt 或标题分析逻辑后需要重新生成所有响应的场景

---

## 6. 目录结构与各文件职责

### 6.1 核心目录树

```
ingest/
├── cli.py                      # Layer 1 文档解析入口（ingest 步骤）
├── models.py                   # ParsedDoc, Section, Table 等数据类
├── outline.py                  # 跨文档目录索引
├── quality.py                  # 解析质量评估
├── validate.py                 # 输出校验
├── section_text.py             # section/表格渲染为文本的辅助函数
├── entity_resolution.py        # 实体解析（别名提取、ID规范化、引用解析）
├── extraction_input.py         # 抽取输入准备
├── conflict_resolution.py      # 增量更新冲突解决（确定性边冲突 + LLM 语义冲突）
├── incremental_update.py       # 增量更新编排器
├── pipeline.py                 # 端到端 pipeline 编排器（15 步）
├── document_routing/           # 文档路由（full/brief 模式）
├── parsers/                    # docx/pdf/pptx/xlsx/md/txt 解析器 + mineru_adapter
├── term_extraction/            # 术语抽取（models/orchestrator/prompts/service）
├── fact_extraction/            # 事实三元组抽取（models/orchestrator/service）
├── relation_extraction/        # 概念关系抽取（orchestrator/service）
├── gap_detection/              # 知识缺口检测（models/orchestrator/service）
├── kg_construction/            # 知识图谱构建（补齐/审计/修复/导出/导入/可视化）
├── rag_build/                  # Milvus RAG 构建（build_rag/test_rag）
├── article_generation/         # 文章生成与评估
├── agent/                      # Pipeline Supervisor Agent
└── llm/client.py               # 零依赖 OpenAI 兼容 HTTP 客户端

clients/{name}/
├── raw_docs/                   # 源文档
├── manual_updates/             # 增量更新用（处理后归档到 processed/）
└── knowledge/                  # 结构化输出（见第 7 节）
```

### 6.2 各文件/模块与运行命令

| 文件/模块 | 作用 | 运行命令 |
|-----------|------|----------|
| `ingest/pipeline.py` | 端到端编排器：15 步、状态跟踪、日志、续跑/强制 | `python -m ingest.pipeline` |
| `ingest/cli.py` | 文档解析入口（ingest）与 `--validate` | `python -m ingest.cli --client-dir clients/x` |
| `ingest/incremental_update.py` | 增量更新编排器 | `python -m ingest.incremental_update` |
| `ingest/conflict_resolution.py` | 新旧材料冲突消解 | `python -m ingest.conflict_resolution --client-dir clients/x` |
| `ingest/document_routing/` | 全文/摘要路由 | `python -m ingest.document_routing.orchestrator --client-dir clients/x --resume --execute` |
| `ingest/term_extraction/` | 术语抽取（实体池入口） | `python -m ingest.term_extraction.orchestrator --client-dir clients/x --execute --resume` |
| `ingest/fact_extraction/` | 事实三元组抽取 | `python -m ingest.fact_extraction.orchestrator --client-dir clients/x --execute --resume` |
| `ingest/relation_extraction/` | 概念关系抽取 | `python -m ingest.relation_extraction.orchestrator --client-dir clients/x --execute --resume` |
| `ingest/gap_detection/` | 结构/语义缺口检测 | `python -m ingest.gap_detection.orchestrator --client-dir clients/x --execute --resume` |
| `ingest/kg_construction/fill_gaps.py` | LLM 缺口补齐（模型回退、断点续跑） | `python -m ingest.kg_construction.fill_gaps --client-dir clients/x --api-key <k>` |
| `ingest/kg_construction/audit_relations.py` | 关系边审计（含 `--only-pending` 终审） | `python -m ingest.kg_construction.audit_relations --client-dir clients/x --api-key <k> --base-url <url> --model <m>` |
| `ingest/kg_construction/repair_relations.py` | 被拒边受约束修复 | `python -m ingest.kg_construction.repair_relations --client-dir clients/x --api-key <k> --base-url <url>` |
| `ingest/kg_construction/merge_and_export.py` | 合并导出 CSV（过滤 reject/pending） | `python -m ingest.kg_construction.merge_and_export --client-dir clients/x` |
| `ingest/kg_construction/import_to_neo4j.py` | 导入 Neo4j（只清当前 client） | `python -m ingest.kg_construction.import_to_neo4j --uri <uri> --password <pwd> --client-dir clients/x` |
| `ingest/kg_construction/visualization.py` | 本地图谱可视化 FastAPI | `python -m ingest.kg_construction.visualization --port 8222` |
| `ingest/kg_construction/query.py` | Neo4j 图谱统计查询 | `python -m ingest.kg_construction.query --uri <uri> --password <pwd>` |
| `ingest/kg_construction/build_chroma.py` | Chroma 向量库构建（旧版辅助） | `python -m ingest.kg_construction.build_chroma` |
| `ingest/rag_build/build_rag.py` | 构建 Milvus RAG collection | `python -m ingest.rag_build.build_rag --client-dir clients/x --milvus-host <host> --milvus-port <port> --skip-test` |
| `ingest/rag_build/test_rag.py` | RAG 检索交互测试 | `python -m ingest.rag_build.test_rag` |
| `ingest/agent/` | Pipeline Supervisor Agent | `python -m ingest.agent --mode safe [-- pipeline 参数]` |
| `ingest/article_generation/generate.py` | 两步生成文章（图谱骨架 + RAG 润色） | `python -m ingest.article_generation.generate --text-file topic.txt --neo4j-password <pwd>` |
| `ingest/article_generation/evaluate.py` | 文章质量评估 | `python -m ingest.article_generation.evaluate --topic topic.txt --original original_article.txt --generated article_output.txt --output evaluation.txt --neo4j-password <pwd>` |
| `ingest/article_generation/verify_fact.py` | 输入一段话结合图谱判断合理性 | `python -m ingest.article_generation.verify_fact --text "待核查文字" --neo4j-password <pwd>` |
| `ingest/article_generation/extract_topic.py` | 从原文提取实体密集型摘要 | `python -m ingest.article_generation.extract_topic --input original_article.txt --output topic.txt` |

### 6.3 根目录与 scripts/

| 文件/目录 | 作用 | 运行命令 |
|-----------|------|----------|
| `.env` | 环境配置 | — |
| `requirements.txt` | Python 依赖清单 | `pip install -r requirements.txt` |
| `models.json` | Pi Agent provider/model 配置 | — |
| `settings.json` | Claude Code CLI 配置 | — |
| `import_crawl.py` | 爬取结果导入 / 检索 Milvus 辅助脚本 | `python import_crawl.py ...` |
| `AGENTS.md` / `CLAUDE.md` | 面向 AI 智能体的工程规范 | — |
| `scripts/setup_agents.ps1` / `.sh` | 一键配置 Pi / Claude 环境 | 见 2.5 |
| `scripts/compare_kg_clients.py` | 对比多客户知识图谱 | `python scripts/compare_kg_clients.py` |
| `scripts/testapi.py` | 本地 LLM API 连通性测试 | `python scripts/testapi.py` |
| `scripts/term_extraction_cli.py` | 术语抽取命令行工具 | `python scripts/term_extraction_cli.py` |
| `scripts/export_enhanced.py` | 精简版导出（支持 `--filter-reject`） | `python scripts/export_enhanced.py --filter-reject` |
| `scripts/export_neo4j.py` | 备用 Neo4j 导出工具 | `python scripts/export_neo4j.py` |
| `scripts/diagnostics/` | 边分析、缺口分析、数据检查、embedding 测试 | `python scripts/diagnostics/<file>.py` |
| `scripts/probes/` | API 探针、术语抽取探针 | `python scripts/probes/<file>.py` |
| `scripts/KG_Supplementary_Materials/` | 文章生成用行业补充材料 | — |
| `docker-build/` | Docker MCP（8500）+ 可视化（8501）构建 | 见 8.2 |
| `sources/` | 原始样例材料 | — |
| `knowledge-gap-assessment/` | 知识缺口评估工具 | — |
| `article_generator/` | 历史遗留：旧版文章生成（引用已废弃 MCP 端口，建议改用 `ingest/article_generation/`） | — |

---

## 7. 客户端目录结构

```
clients/{client_id}/
├── raw_docs/                  # 原始材料（PDF/DOCX/PPTX/XLSX/MD/图片）
├── manual_updates/            # 增量更新材料
│   └── processed/             # 已处理归档
└── knowledge/
    ├── document_outline.json
    ├── ingest_summary.json
    ├── document_routing.json
    ├── term_glossary.json            # 术语表（实体池快照）
    ├── knowledge_graph.json          # 原始知识图谱（只读）
    ├── knowledge_graph_enhanced.json # LLM 补齐 + 审计结果
    ├── knowledge_graph_enhanced_partial.json  # 断点续跑检查点
    ├── knowledge_graph_repair_report.json    # 修复报告
    ├── knowledge_gaps.json           # 缺口报告 + 问题
    ├── .pipeline_state.json          # pipeline 状态
    ├── .pipeline_logs/               # 每步日志
    ├── chunks/
    │   ├── text_sections.json
    │   ├── parameters.json
    │   ├── routed_text_sections.json
    │   ├── prompts/  facts/  relations/  gaps/   # 各阶段 prompt / response 缓存
    ├── mineru/                       # MinerU 解析缓存
    └── import/
        ├── entities.csv              # id, name, type, observations
        └── edges.csv                 # id, source, relation, target, confidence, source_file, context, audit_verdict
```

---

## 8. 服务与端口

### 8.1 速查表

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

### 8.2 Docker 部署（MCP 8500 + 可视化 8501）

单容器同时提供 MCP 服务和知识图谱可视化，配置在 `docker-build/` 目录：

```bash
docker compose -f docker-build/docker-compose.yml up -d --build   # 构建并启动
docker logs -f geo-neo4j-rag-mcp                                  # 查看日志
docker compose -f docker-build/docker-compose.yml down            # 停止
```

> 容器使用离线 wheel 安装 + HuggingFace 离线模式，适合内网部署；启动时预加载 BGE 模型，避免 `search_rag` 首次调用超时。详见 `docker-build/README.md`。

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

### 8.3 MCP 可用工具（11 个）

| 工具 | 说明 |
|------|------|
| `get_schema` | 获取数据库 schema（标签/关系类型/属性） |
| `read_cypher` | 执行只读 Cypher 查询 |
| `write_cypher` | 执行写入 Cypher 查询（可设 `NEO4J_READ_ONLY=true` 禁用） |
| `list_clients` | 列出所有客户知识图谱 |
| `get_client_summary` | 客户知识图谱统计概览 |
| `query_kg` | 按关键词查询知识图谱实体和关系 |
| `search_rag` | 语义搜索原始文档向量库（返回 chunk id） |
| `insert_rag` | 批量插入 RAG chunk（自动建库 + upsert 去重） |
| `delete_rag` | 删除 RAG 数据（按 id/来源/关键词/表达式） |
| `export_rag` | 导出 RAG 全部 chunk（含 id、text、entities） |
| `count_rag` | RAG 条数统计 + source_file 分布 |

可视化（8501）提供客户端列表、图谱子图查询、客户端删除等 REST 端点（如 `GET /api/clients`、`GET /api/graph`、`DELETE /api/clients/{client_id}`）。

---

## 9. 重要约束

- 实体池锁定：术语抽取阶段为唯一实体入口；事实/关系阶段不可创建新实体，仅允许为显式联系方式（如「咨询热线:400-999-8488」）创建 contact 实体
- `term_glossary.json` 作为纯术语快照保留，事实/关系阶段不覆写
- 主体实体自动检测：事实抽取时通过文档频率+名称评分自动识别客户公司实体，即使文档未提公司名也注入实体列表
- 缺口处理优先级：`missing_definition > orphan_entity > no_semantic_relations > low_connectivity > missing_variant`
- 禁止关联扩展：只能使用原文中明确提到的概念查找知识图谱实体，不可因图谱中 A 与 B 有关联就引入 B 的内容
- 生成文章中禁止出现暴露知识图谱结构的表述（如 `--[relation]-->`、`正如知识图谱中...`），需将关系内化为自然语言
- 原始 `knowledge_graph.json` 文件只读，所有变更写入 `knowledge_graph_enhanced.json`
- AI 生成的观察用 `定义(补齐):` 或 `变体(补齐):` 前缀区分；AI 生成的边必须含 `confidence: "ai_generated"`（区别于原始边的 `confidence: "medium"`）
- 审计结果写入边对象的 `audit_verdict`（"pass"/"reject"）和 `audit_reason` 字段
- `reject` 和 `pending` 的边不会导出到 CSV
- 所有结构化抽取的 LLM 调用禁用 thinking 模式（`thinking: {"type": "disabled"}`），防止 JSON 截断
- Neo4j 按客户隔离，只清空当前客户的数据
- 不编辑 `.env` 密钥、API key 或密码
- 不删除 `clients/*/raw_docs` 文件（除 `~$` Office 临时文件）
- 不清空所有 Neo4j 数据
- 不重装 Torch、CUDA、Docker 或系统包
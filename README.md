# doc2geo — Generative Engine Optimization Content Engine

将客户技术文档自动转化为 AI 搜索引擎优化的内容资产。

## 架构

```
┌─────────────────────────────────────────────────────────┐
│                    Layer 3: Web Service (未来)           │
│            FastAPI 桥接层 → claude --goal 调用           │
├─────────────────────────────────────────────────────────┤
│              Layer 2: Claude Code AI Orchestration       │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌─────────┐ │
│  │  Skills  │  │  MCP     │  │  Goals   │  │ Sub-    │ │
│  │          │  │  Server  │  │          │  │ agents  │ │
│  └──────────┘  └──────────┘  └──────────┘  └─────────┘ │
│         Claude Code CLI 作为 AI 框架调度器               │
│         subprocess 调用自身 LLM 能力完成语义抽取         │
│         Python 模块是纯数据处理层（不调任何 LLM API）    │
├─────────────────────────────────────────────────────────┤
│              Layer 1: Deterministic Parse                │
│    docx/pdf/pptx/xlsx → Section/Table/Outline 结构化    │
│    纯 Python 解析器，无 LLM 参与                         │
└─────────────────────────────────────────────────────────┘
```

### Layer 1: 文档解析（确定性）

纯 Python 解析管道，无 LLM 参与。将原始文档转化为结构化 JSON。

| 格式 | 解析器 | 依赖 |
|------|--------|------|
| .docx | `docx_parser.py` | python-docx |
| .pdf  | `pdf_parser.py`  | PyMuPDF + pdfplumber |
| .pptx | `pptx_parser.py` | python-pptx |
| .xlsx | `xlsx_parser.py` | openpyxl |

```bash
.venv/bin/python -m ingest.cli --client-dir clients/baishan
```

输出到 `clients/{name}/knowledge/`：
- `document_outline.json` — 跨文档目录索引
- `chunks/text_sections.json` — 结构化文本段落
- `chunks/parameters.json` — 表格参数

### Layer 2: Claude Code AI Orchestration

**核心设计**：Claude Code CLI 不是"被调用的工具"，而是整个 AI 层的**框架调度器**。它调度自身 LLM 能力 + Skills + MCP + Goals + Sub-agents 完成语义抽取工作。Python 模块只做数据 I/O、prompt 构造和去重合并——不调任何 LLM API。

```
┌──────────────────────────────────────────────────┐
│              Claude Code CLI                     │
│                                                   │
│  claude -p <self-contained-prompt>                │
│       ↓                                          │
│  ① 自身 LLM 能力 → 术语提取                      │
│  ② Skills (term-extraction) → 工作流指南         │
│  ③ MCP (filesystem) → 读写 parsed data/glossary │
│  ④ Goals → --goal term-extraction 入口          │
│  ⑤ Sub-agents → 规划/评审/执行                   │
│       ↓                                          │
│  返回结构化 JSON 给 Python 调用方                 │
└──────────────────────────────────────────────────┘
```

**工作流**：

```bash
# 1. 仅构建 prompt（审查 prompt 内容）
.venv/bin/python -m ingest.term_extraction.orchestrator --client-dir clients/baishan

# 2. 全自动执行：build → claude -p → dedup → save
.venv/bin/python -m ingest.term_extraction.orchestrator --client-dir clients/baishan --execute

# 3. 指定模型
.venv/bin/python -m ingest.term_extraction.orchestrator \
  --client-dir clients/baishan --execute --model deepseek-v4-flash
```

输出：`clients/{name}/knowledge/term_glossary.json`

**Orchestrator 模块详解**（`ingest/term_extraction/orchestrator.py`）：

```
build_prompts()      → text_sections.json → 分组/分块 → 自包含 prompt
     ↓
save_prompts()       → 写入 clients/.../prompts/*.prompt.md
     ↓
execute_prompt()     → subprocess claude -p → JSON 返回
     ↓
extract_json()       → 去除 markdown fence → 纯 JSON
     ↓
parse_llm_terms()    → Term 对象 → 跨文档去重 → 合并
     ↓
build_and_save()     → term_glossary.json
```

关键设计决策：
- **自包含 prompt**：文档文本内联在 prompt 中，LLM 调用无需额外文件读取
- **双格式兼容**：同时处理 `{"terms": [...]}` 和裸 `[...]` 两种 LLM 输出格式
- **自动分块**：大文档按 `--max-chars` 边界自动拆分（默认 10000 字符）
- **容错执行**：单文档失败不影响 Pipeline 继续执行
- **JSON 恢复**：`_try_recover_json()` 处理 reasoning 模型截断输出
- **空响应重试**：token 耗尽时自动以更大预算重试

### Phase 2b: 事实卡片抽取（已完成）

从文档中提取 subject-predicate-object 三元组，引用术语库实体，构建知识图谱。

```bash
.venv/bin/python -m ingest.fact_extraction.orchestrator --client-dir clients/baishan --execute --resume
```

输出：`knowledge_graph.json`（591 entities, 1389 edges, 11 种 predicate 类型）

关键设计：
- **直接 LLM API 调用**：`ingest/llm/client.py` 零依赖（stdlib only），OpenAI 兼容
- **知识图谱格式**：entity + edge 设计，兼容 MCP/Neo4j/RDF
- **双向同步**：`save_graph()` + `derive_term_glossary()` 保持图谱与术语表一致
- **断点续跑**：`.fact.response.json` 缓存，`--resume` 跳过已处理文档

### Phase 2c: 概念关系抽取（已完成）

抽取术语间的语义关系（`is_a`, `depends_on`, `enhances`, `competes_with`, `synonym_of`, `part_of`）。
6 种关系类型已在 `fact_extraction/models.py` 中定义。成本约 ¥1，新增 305 条关系边。

```bash
.venv/bin/python -m ingest.relation_extraction.orchestrator --client-dir clients/baishan --execute --resume
```

### Phase 3: 知识缺口探测（已完成）

自动识别知识图谱中的结构性缺口（孤立实体、缺少定义、低连接度等），生成待补充问题列表。

```bash
# 结构性缺口分析（仅代码，零 API 成本）
.venv/bin/python -m ingest.gap_detection.orchestrator --client-dir clients/baishan

# 含 LLM 语义分析
.venv/bin/python -m ingest.gap_detection.orchestrator --client-dir clients/baishan --execute
```

输出：`knowledge_gaps.json`（830 个结构性缺口 + 893 个客户端问题）

### Layer 3: Web Service（规划中）

FastAPI 薄桥接层，subprocess → `claude --goal` → 返回结果。不承载 AI 逻辑。

## 项目结构

```
ingest/
├── cli.py                     # Layer 1 入口
├── models.py                  # ParsedDoc, Section, Table
├── outline.py                 # 跨文档目录
├── quality.py                 # 解析质量评估
├── validate.py                # 输出校验
├── parsers/
│   ├── docx_parser.py
│   ├── pdf_parser.py
│   ├── pptx_parser.py
│   └── xlsx_parser.py
├── term_extraction/           # Phase 2a: 术语抽取
│   ├── models.py              # Term, Glossary
│   ├── orchestrator.py        # 编排器
│   └── service.py             # 解析/去重/持久化
├── fact_extraction/           # Phase 2b: 事实卡片
│   ├── models.py              # GraphEntity, GraphEdge, KnowledgeGraph
│   ├── orchestrator.py        # 编排器
│   └── service.py             # 解析/去重/持久化/JSON恢复
├── relation_extraction/        # Phase 2c: 概念关系抽取
│   ├── orchestrator.py        # 管线编排
│   └── service.py             # 实体解析/JSON解析
├── gap_detection/              # Phase 3: 知识缺口探测
│   ├── models.py              # KnowledgeGap, ClientQuestion, GapReport
│   ├── orchestrator.py        # 管线编排
│   └── service.py             # 结构性检测/LLM prompt/问题生成
└── llm/                       # 零依赖 LLM API 客户端
    └── client.py              # OpenAI 兼容 HTTP 调用

clients/{name}/
├── raw_docs/                  # 源文档
└── knowledge/                 # 结构化输出
    ├── document_outline.json
    ├── knowledge_graph.json   # 知识图谱（entities + edges）
    ├── term_glossary.json     # 术语表（从图谱派生）
    ├── knowledge_gaps.json    # Phase 3: 缺口报告 + 问题
    └── chunks/
        ├── text_sections.json
        ├── parameters.json
        ├── prompts/           # Phase 2a 缓存
        ├── facts/             # Phase 2b 缓存
        │   ├── *.fact.prompt.md
        │   └── *.fact.response.json
        ├── relations/         # Phase 2c 缓存
        │   ├── *.relation.prompt.md
        │   └── *.relation.response.json
        └── gaps/              # Phase 3 缓存
            └── *.semantic.response.json
```

## 环境

- Python 3.12 | 包管理：`uv`
- Claude Code CLI（AI 框架调度器）

```
## 客户端规范

```
clients/{name}/
├── raw_docs/        # 源文档（.docx/.pdf/.pptx/.xlsx）
└── knowledge/       # 管道输出
```

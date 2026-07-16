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
- **自包含 prompt**：文档文本内联在 prompt 中，`claude -p` 无需读文件、无需 tool approval
- **双格式兼容**：同时处理 `{"terms": [...]}` 和裸 `[...]` 两种 LLM 输出格式
- **自动分块**：大文档按 `--max-chars` 边界自动拆分（默认 10000 字符）
- **容错执行**：单文档失败不影响其他文档，Pipeline 继续执行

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
└── term_extraction/
    ├── orchestrator.py        # Layer 2 编排器（核心）
    ├── service.py             # 术语解析/去重/持久化
    ├── models.py              # Term, Glossary
    └── prompts.py

clients/{name}/
├── raw_docs/                  # 源文档
└── knowledge/                 # 结构化输出
    ├── document_outline.json
    ├── chunks/
    │   ├── text_sections.json
    │   ├── parameters.json
    │   └── prompts/
    └── term_glossary.json

sample/                        # Layer 3 原型
scripts/
└── term_extraction_cli.py
```

## 环境

- Python 3.12 | 包管理：`uv`
- Claude Code CLI（AI 框架调度器）
- `ANTHROPIC_MODEL` 环境变量控制模型

## 客户端规范

```
clients/{name}/
├── raw_docs/        # 源文档（.docx/.pdf/.pptx/.xlsx）
└── knowledge/       # 管道输出
```

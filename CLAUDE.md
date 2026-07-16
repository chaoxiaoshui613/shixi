# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

GEO (Generative Engine Optimization) content generation engine. Ingests client technical documentation (docx, pdf, pptx, xlsx) and automatically produces structured knowledge assets optimized for AI search engine citation.

### Key Concepts

- **冷启动知识注入**: System has zero domain knowledge about the client's industry. All knowledge comes from client-provided documentation.
- **三层结构化摄取**: Parse (deterministic) → Claude Code AI Orchestration (semantic extraction) → Web Service (future)
- **知识缺口探测**: System self-identifies what it doesn't know and generates questions for the client.
- **GEO写作范式**: Answer-first, structured + extractable, EEAT signals, schema.org markup.

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│              Layer 3: Web Service (规划中)               │
│            FastAPI 薄桥接层 → claude --goal 调用         │
├─────────────────────────────────────────────────────────┤
│           Layer 2: Claude Code AI Orchestration          │
│  orchestrator.py → subprocess claude -p → JSON return   │
│  service.py 负责: parse_llm_terms / dedup / save        │
│  Claude Code CLI 作为 AI 框架调度器                      │
│  自身 LLM + Skills + MCP + Goals + Sub-agents           │
├─────────────────────────────────────────────────────────┤
│           Layer 1: Deterministic Parse                   │
│  docx/pdf/pptx/xlsx → Section/Table/Outline 结构化      │
│  纯 Python 解析器，无 LLM 参与                           │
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
- `ingest_summary.json` — 解析质量摘要

### Layer 2: Claude Code AI Orchestration

**核心设计**：Claude Code CLI 不是"被调用的工具"，而是整个 AI 层的**框架调度器**。它调度自身 LLM 能力 + Skills + MCP + Goals + Sub-agents 完成语义抽取工作。Python 模块只做数据 I/O、prompt 构造和去重合并——不调任何 LLM API。

**Orchestrator 管道**：

```
text_sections.json
    ↓
build_prompts()      → 按 source_file 分组，大文档自动分块
    ↓
save_prompts()       → 写入 prompts/*.prompt.md（审查用）
    ↓
[--execute]
    ↓
execute_prompt()     → subprocess claude -p <self-contained-prompt>
    ↓
extract_json()       → 去除 markdown fence → 纯 JSON
    ↓
parse_llm_terms()    → Term 对象（含 category 归一化）
    ↓
dedup_and_merge()    → 同名保留最长解释，合并 sources/variants
    ↓
build_and_save()     → term_glossary.json
```

**关键设计决策**：
- **自包含 prompt**：文档文本内联，`claude -p` 无需读文件、无需 tool approval
- **双格式兼容**：同时处理 `{"terms": [...]}` 和裸 `[...]` 两种 LLM 输出格式
- **自动分块**：大文档按 `--max-chars` 边界自动拆分（默认 10000 字符）
- **Category 归一化**：LLM 输出的中文分类（"产品服务"）映射到 4-value taxonomy（acronym/concept/product/jargon）
- **断点续跑**：`--resume` 自动跳过已缓存的 prompt（`.response.json`），支持中断后重跑
- **容错执行**：单文档失败不影响其他文档，Pipeline 继续执行

**Orchestrator CLI**：

```bash
# 仅构建 prompts（审查用，不执行）
.venv/bin/python -m ingest.term_extraction.orchestrator --client-dir clients/baishan

# 构建 + 执行 + 去重 + 保存
.venv/bin/python -m ingest.term_extraction.orchestrator --client-dir clients/baishan --execute

# 断点续跑（跳过已缓存的 prompt）
.venv/bin/python -m ingest.term_extraction.orchestrator --client-dir clients/baishan --execute --resume

# 指定 LLM 模型
.venv/bin/python -m ingest.term_extraction.orchestrator \
  --client-dir clients/baishan --execute --model deepseek-v4-flash

# 调整分块大小 + 跳过特定文档
.venv/bin/python -m ingest.term_extraction.orchestrator \
  --client-dir clients/baishan --execute --max-chars 8000 --skip doc1.pdf doc2.docx
```

输出：`clients/{name}/knowledge/term_glossary.json`

**LLM 配置**（环境变量）：

```bash
# 通过环境变量控制后端 LLM
export ANTHROPIC_MODEL=deepseek-v4-flash   # 默认模型
export ANTHROPIC_BASE_URL=https://api.deepseek.com/v1  # DeepSeek API 兼容端点

# 或通过 --model 参数覆盖
.venv/bin/python -m ingest.term_extraction.orchestrator \
  --client-dir clients/baishan --execute --model sonnet
```

## Project Structure

```
ingest/
├── cli.py                     # Layer 1 入口
├── models.py                  # ParsedDoc, Section, Table
├── outline.py                 # 跨文档目录
├── quality.py                 # 解析质量评估
├── validate.py                # 输出校验
├── parsers/
│   ├── __init__.py            # parse_one() 调度器
│   ├── docx_parser.py
│   ├── pdf_parser.py
│   ├── pptx_parser.py
│   └── xlsx_parser.py
└── term_extraction/           # Layer 2 数据处理
    ├── __init__.py
    ├── models.py              # Term, Glossary dataclasses
    ├── orchestrator.py        # 核心编排器（build/execute/dedup/save）
    ├── service.py             # 术语解析/去重/持久化
    └── prompts.py             # (旧) prompt 模板，当前由 orchestrator 内联

clients/{name}/
├── raw_docs/                  # 源文档（输入）
└── knowledge/                 # 输出
    ├── document_outline.json
    ├── ingest_summary.json
    ├── chunks/
    │   ├── text_sections.json
    │   ├── parameters.json
    │   └── prompts/           # 生成的 prompts + 缓存响应
    │       ├── *.prompt.md
    │       └── *.response.json
    └── term_glossary.json

sources/                       # 样本语料（白山云 23 份文档）
```

## Running

```bash
# Layer 1: 解析文档
.venv/bin/python -m ingest.cli --client-dir clients/baishan

# Layer 2: 术语提取（仅构建 prompt）
.venv/bin/python -m ingest.term_extraction.orchestrator --client-dir clients/baishan

# Layer 2: 术语提取（全自动）
.venv/bin/python -m ingest.term_extraction.orchestrator --client-dir clients/baishan --execute --resume
```

## Key Design Decisions

- **Font-size heading detection**: Chinese docs rarely use proper heading styles. Both DOCX and PDF parsers infer heading level from font size thresholds, calibrated from real data.
- **DOCX paragraph/table interleaving**: Uses `body.iterchildren()` at the XML level to preserve proper document order of mixed paragraphs and tables.
- **PDF dual strategy**: Try `fitz.get_toc()` first (fast, authoritative). If empty (common in Chinese PDFs), fall back to font-size analysis from page dict.
- **No LLM in ingest**: The ingest phase is purely deterministic. Semantic extraction (glossaries) is a separate stage.
- **Self-contained prompts**: Document text is inlined in the prompt so `claude -p` requires no file reads — avoids tool approval overhead.
- **Response caching**: Each prompt response is cached as `.response.json`; `--resume` skips already-cached prompts, enabling interruptible pipelines.
- **Category normalization**: LLM may output Chinese category labels like "产品服务"; `_normalize_category()` maps them to the standard 4-value taxonomy.
- **Client directory convention**: Each client gets a `clients/{name}/` directory with `raw_docs/` input and `knowledge/` output.

### DOCX Heading Thresholds

| Level | Font Size | Conditions |
|-------|-----------|------------|
| H1 | ≥22pt | |
| H2 | ≥16pt | |
| H3 | ≥14pt | Also: text <50 chars, not ending in Chinese punctuation |

### PDF Heading Thresholds

| Level | Font Size | Conditions |
|-------|-----------|------------|
| H1 | ≥24pt | |
| H2 | ≥18pt | |
| H3 | ≥15pt | Filters: skip single-char, symbol-only, short numeric-only lines |

## Current Phase: Term Glossary Extraction

Phase 2a in progress. The orchestrator pipeline is functional:
- Builds prompts from parsed `text_sections.json`
- Executes via `claude -p` subprocess targeting an LLM backend
- Parses, deduplicates, and saves to `term_glossary.json`
- Supports resume (`--resume`) and model selection (`--model`)

### Next Phases (Planned)

- **Fact cards + concept relationships**: Agent-based semantic extraction, review chain
- **Knowledge gap detection**: Self-identify missing information, generate client questions
- **GEO content generation**: Multi-agent article generation optimized for AI search
- **Extractability verification**: Feedback loop verifying generated content is AI-search-engine friendly

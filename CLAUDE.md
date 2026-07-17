# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.
Language: 使用中文沟通。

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

**Phase 2a: 术语提取管道**：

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

**Phase 2b: 事实卡片抽取管道**：

```
text_sections.json + knowledge_graph.json (或 term_glossary.json)
    ↓
import_from_glossary()  → term → GraphEntity + GraphEdge (has_definition 等)
    ↓
build_fact_prompts()     → 按 source_file 分组，591 entities 内联
    ↓
[save_prompts]           → 写入 chunks/facts/*.fact.prompt.md
    ↓
[--execute]
    ↓
llm.chat()               → 直接 HTTP 调用 LLM API (OpenAI 兼容，零依赖)
    ↓
parse_llm_facts()        → 提取 facts[] ← _try_recover_json() 容错
    ↓
dedup_facts()            → edge_id() 哈希去重（非 ASCII 名 hash-only 降级）
    ↓
merge_into_graph()       → 同 document 增量合并 → save_graph()
    ↓
derive_term_glossary()   → 知识图谱 → term_glossary.json 双向同步
```

**关键设计决策**：
- **自包含 prompt**：文档文本内联，`claude -p` / LLM API 无需额外文件读取
- **双阶段架构差异**：Phase 2a 通过 `claude -p` 子进程调用；Phase 2b 通过 `ingest/llm/client.py` 直接 HTTP 调用，零依赖（仅 stdlib `urllib`）
- **双格式兼容**：同时处理 `{"terms": [...]}` 和裸 `[...]` 输出格式 (Phase 2a)
- **JSON 恢复容错**：`_try_recover_json()` 处理截断 JSON（reasoning tokens 耗尽），自动修正缺失引号、多余逗号
- **自动分块**：大文档按 `--max-chars` 边界自动拆分（默认 10000 字符）
- **Category 归一化**：LLM 输出的中文分类 → 4-value taxonomy（acronym/concept/product/jargon）
- **断点续跑**：`--resume` 跳过已缓存的 prompt（`.response.json` / `.fact.response.json`），支持中断重跑
- **容错执行**：单文档失败不影响 Pipeline
- **空响应重试**：reasoning 模型 token 耗尽时自动以 max_tokens=16384 重试
- **知识图谱格式**：entity + edge 设计，兼容 MCP/Neo4j/RDF

**Phase 2a CLI**：

```bash
.venv/bin/python -m ingest.term_extraction.orchestrator --client-dir clients/baishan --execute --resume
```

**Phase 2b CLI**：

```bash
.venv/bin/python -m ingest.fact_extraction.orchestrator --client-dir clients/baishan --execute --resume
```

输出：
- `clients/{name}/knowledge/term_glossary.json` — Phase 2a
- `clients/{name}/knowledge/knowledge_graph.json` — Phase 2b
- `clients/{name}/knowledge/chunks/facts/*.fact.response.json` — 缓存

**LLM 配置**：

```bash
export LLM_API_KEY=sk-xxx
export LLM_BASE_URL=https://api.deepseek.com/v1
# Phase 2b 默认模型 deepseek-v4-flash，可通过 --model 覆盖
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
├── term_extraction/           # Phase 2a: 术语抽取
│   ├── models.py              # Term, Glossary dataclasses
│   ├── orchestrator.py        # build/execute/dedup/save
│   └── service.py             # 术语解析/去重/持久化
├── fact_extraction/           # Phase 2b: 事实卡片抽取
│   ├── models.py              # GraphEntity, GraphEdge, KnowledgeGraph
│   ├── orchestrator.py        # build/execute/dedup/merge/save
│   └── service.py             # 事实解析/去重/持久化/JSON恢复
├── relation_extraction/       # Phase 2c: 概念关系抽取
│   ├── orchestrator.py        # process_relations pipeline
│   └── service.py             # 实体解析/JSON 解析
├── gap_detection/             # Phase 3: 知识缺口探测
│   ├── models.py              # KnowledgeGap, ClientQuestion, GapReport
│   ├── orchestrator.py        # process_gaps pipeline
│   └── service.py             # 结构性检测/LLM prompt/问题生成
└── llm/                       # 零依赖 LLM API 客户端
    └── client.py              # OpenAI 兼容 HTTP 调用（stdlib only）

clients/{name}/
├── raw_docs/                  # 源文档（输入）
└── knowledge/                 # 输出
    ├── document_outline.json
    ├── ingest_summary.json
    ├── knowledge_graph.json   # 知识图谱（entities + edges）
    ├── term_glossary.json     # 术语表（从图谱派生）
    ├── knowledge_gaps.json    # Phase 3: 缺口报告 + 问题
    └── chunks/
        ├── text_sections.json
        ├── parameters.json
        ├── prompts/           # Phase 2a prompts + 缓存
        │   └── *.response.json
        ├── facts/             # Phase 2b prompts + 缓存
        │   ├── *.fact.prompt.md
        │   └── *.fact.response.json
        ├── relations/         # Phase 2c prompts + 缓存
        │   ├── *.relation.prompt.md
        │   └── *.relation.response.json
        └── gaps/              # Phase 3 prompts + 缓存
            └── *.semantic.response.json

sources/                       # 样本语料（白山云 23 份文档）
```

## Running

```bash
# Layer 1: 解析文档
.venv/bin/python -m ingest.cli --client-dir clients/baishan

# Phase 2a: 术语提取
.venv/bin/python -m ingest.term_extraction.orchestrator --client-dir clients/baishan --execute --resume

# Phase 2b: 事实卡片抽取
.venv/bin/python -m ingest.fact_extraction.orchestrator --client-dir clients/baishan --execute --resume

# Phase 2c: 概念关系抽取
.venv/bin/python -m ingest.relation_extraction.orchestrator --client-dir clients/baishan --execute --resume

# Phase 3: 知识缺口探测
.venv/bin/python -m ingest.gap_detection.orchestrator --client-dir clients/baishan

# Phase 3 (含 LLM 语义分析):
.venv/bin/python -m ingest.gap_detection.orchestrator --client-dir clients/baishan --execute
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

## Phase Status

| Phase | Status | Output | Description |
|-------|--------|--------|-------------|
| 1 | ✅ Complete | `text_sections.json`, `parameters.json` | 确定性文档解析 |
| 2a | ✅ Complete | `term_glossary.json` (591 terms) | 术语提取 |
| 2b | ✅ Complete | `knowledge_graph.json` (591 entities, 1389 edges) | 事实卡片抽取 |
| 2c | ✅ Complete | `knowledge_graph.json` (+305 edges = 1709 total) | 概念关系抽取 |
| 3 | ✅ Complete | `knowledge_gaps.json` (830 gaps, 893 questions) | 知识缺口探测 |
| 4 | 🔜 Planned | — | GEO 内容生成 |
| 5 | ❍ Planned | — | Web Service 桥接层 |

### Future Phases

- **GEO content generation**: Multi-agent article generation optimized for AI search
- **Extractability verification**: Feedback loop verifying generated content is AI-search-engine friendly

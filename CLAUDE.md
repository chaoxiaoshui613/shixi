# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

GEO (Generative Engine Optimization) content generation engine. Ingests client technical documentation (docx, pdf, pptx) and automatically produces articles optimized for AI search engine citation.

### Key Concepts

- **冷启动知识注入**: System has zero domain knowledge about the client's industry. All knowledge comes from client-provided documentation.
- **三层结构化摄取**: Facts → Concepts → Relationships extraction from raw docs.
- **知识缺口探测**: System self-identifies what it doesn't know and generates questions for the client.
- **GEO写作范式**: Answer-first, structured + extractable, EEAT signals, schema.org markup.

## Tooling & Environment

- **Python**: 3.12 (system `/usr/bin/python3.12`)
- **Package manager**: `uv` (at `/home/zhang/.local/bin/uv`)
- **Virtual env**: `.venv/` at project root
  - Activate: `source .venv/bin/activate`
  - Install: `uv pip install <package>`
  - Run scripts: `.venv/bin/python script.py`

### Document Parsing Libraries (installed)

| Library | Format | Key Usage |
|---------|--------|-----------|
| `python-docx` | .docx | Paragraphs, tables, run-level font detection |
| `pdfplumber` | .pdf | Text extraction, table detection |
| `PyMuPDF (fitz)` | .pdf | Layout analysis, font size/name detection for heading hierarchy |
| `python-pptx` | .pptx | Slide-by-slide text extraction |
| `openpyxl` | .xlsx | Parameter sheets (fallback) |

## Client Document Corpus

`sources/` contains 23 documents from 白山云 (Baishan Cloud), covering:
- Security services overview & capabilities
- Zero Trust Access 2.0
- Web security acceleration
- Penetration testing services
- SDK integration
- Compliance certifications (CCRC)
- Competitor comparisons
- Customer case studies

## Architecture

```
ingest/                →  Layer 1: Parse — deterministic, no LLM
  __init__.py
  cli.py               →  process_client() + argparse entrypoint
  models.py            →  ParsedDoc, Section, Table, to_json()
  outline.py           →  build_outline() — cross-doc section/table index
  quality.py           →  evaluate() — auto quality assessment per doc
  parsers/
    __init__.py        →  parse_one() dispatcher + SUPPORTED registry
    docx_parser.py     →  python-docx + XML-level body.iterchildren()
    pdf_parser.py      →  PyMuPDF (TOC + font fallback) + pdfplumber tables
    pptx_parser.py     →  python-pptx slide-by-slide + GroupShape recursion
    xlsx_parser.py     →  openpyxl sheet-by-sheet + merged-cell fill
  term_extraction/     →  Data models + dedup logic (pure data, NO LLM calls)
    models.py          →  Term, Glossary dataclasses + JSON serialization
    prompts.py         →  Build LLM-friendly prompts from parsed sections
    dedup.py           →  Cross-document term dedup and merge
    service.py         →  Read chunks → group → call extractor → dedup → save

clients/{name}/        →  Per-client data (not in repo)
  raw_docs/            →  Source documents (input)
  knowledge/           →  Layer 1+2 output
    document_outline.json
    chunks/
      parameters.json  →  All extracted tables
      text_sections.json → All extracted sections
    ingest_summary.json
    term_glossary.json →  Layer 2 output: extracted term glossary

sources/               →  Sample client corpus (白山云)
```

### Layer 2: Claude Code AI Orchestration

Claude Code CLI 作为 AI 框架调度器，调动自身 LLM 能力 + Skills + MCP + Goals + Sub-agents 完成语义抽取工作。Python 模块（`ingest/term_extraction/`）是纯数据处理层，不调任何 LLM API。

| 组件 | 位置 | 角色 |
|------|------|------|
| **Skill** | `~/.claude/skills/ecc/term-extraction/SKILL.md` | 可执行工作流指南 |
| **Goal** | `~/.claude/goals/term-extraction.md` | `claude --goal term-extraction` 入口 |
| **MCP** | filesystem + 自定义 | 读写 parsed data / glossary |
| **Sub-agents** | 规划/评审/执行 | 多 Agent 交叉验证 |

### Layer 3: Web Service (未来)

FastAPI 薄桥接层，subprocess → `claude --goal` → 返回结果。不承载 AI 逻辑。

### Ingest Pipeline

1. **CLI** (`ingest/cli.py:process_client`) scans `clients/{name}/raw_docs/` for supported files
2. **Parser** (per-format) extracts sections (heading + paragraphs + tables) + standalone tables
3. **Quality** check runs on each parsed doc, flags warnings (empty sections, no paragraphs)
4. **Outline** merges all docs into a cross-document section/table index
5. **Output** written as structured JSON to `clients/{name}/knowledge/`

## Key Design Decisions

- **Font-size heading detection**: Chinese docs rarely use proper heading styles. Both DOCX and PDF parsers infer heading level from font size thresholds, calibrated from real data.
- **DOCX paragraph/table interleaving**: Uses `body.iterchildren()` at the XML level to preserve proper document order of mixed paragraphs and tables.
- **PDF dual strategy**: Try `fitz.get_toc()` first (fast, authoritative). If empty (common in Chinese PDFs), fall back to font-size analysis from page dict.
- **No LLM in ingest**: The ingest phase is purely deterministic — parsing, structure extraction, quality metrics. Semantic extraction (glossaries, relationships) is a separate stage.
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

## Running

```bash
.venv/bin/python -m ingest.cli --client-dir clients/baishan
```

## Current & Next Phases

### Phase 2a in progress: Term Glossary Extraction

Driver: `claude --goal term-extraction` (via Claude Code CLI)

- Skill + Goal 驱动 Claude Code 作为 AI 调度器完成术语抽取
- Python 模块仅做数据格式、prompt 构造、去重——不调 LLM
- 输出: `clients/{name}/knowledge/term_glossary.json`

### Phases (Planned)

- **Fact cards + concept relationships**: Agent-based semantic extraction, review chain with DeepSeek MCP
- **Knowledge gap detection**: Self-identify missing information, generate client questions
- **GEO content generation**: Multi-agent article generation optimized for AI search
- **Extractability verification**: Feedback loop verifying generated content is AI-search-engine friendly

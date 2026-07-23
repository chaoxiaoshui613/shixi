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

---

### Phase 4: 知识缺口自动补齐（`fill_gaps_v2.py`）

使用阿里云百联（DashScope）API 自动填补知识图谱的结构性缺口。支持模型回退、断点续跑、两阶段处理。

```bash
# 基本用法（使用默认模型 qwen-plus）
python fill_gaps_v2.py \
  --client-dir clients/baishan \
  --api-key <your-dashscope-api-key>

# 指定模型列表（自动回退）
python fill_gaps_v2.py \
  --client-dir clients/baishan \
  --api-key <key> \
  --model "qwen3.5-plus-2026-04-20,deepseek-v4-flash,qwen3.7-max"

# 仅处理前 50 个缺口（测试/分批运行）
python fill_gaps_v2.py \
  --client-dir clients/baishan \
  --api-key <key> \
  --limit 50
```

**Pipeline：**
```
read knowledge_graph.json + knowledge_gaps.json
    ↓
sort gaps → Phase 1 (definitions/variants) + Phase 2 (relations)
    ↓
for each gap:
    build_context_entities() → _call_llm() → apply_result()
    ↓
save checkpoint every 10 gaps → knowledge_graph_enhanced_partial.json
    ↓
write knowledge_graph_enhanced.json (original is read-only)
```

**关键设计决策：**
- **两阶段处理**：Phase 1（missing_definition + missing_variant）必须在 Phase 2（关系缺口）之前。先补全定义再推断关系，否则 LLM 缺乏实体上下文，推理质量差。
- **断点续跑**：每处理 10 个缺口自动保存 `knowledge_graph_enhanced_partial.json`，重启时自动检测并恢复。
- **模型回退**：支持逗号分隔的模型列表，主模型失败时自动切换到下一个。
- **原始文件只读**：`knowledge_graph.json` 永不修改，所有变更写入 `knowledge_graph_enhanced.json`。
- **Variant 只写 observations**：别名信息写入 `observations`（`变体(补齐): ...`），不生成 `has_variant` 边，避免指向不存在的实体。

输出：`knowledge_graph_enhanced.json`（591 实体，新增 observations + edges）

---

### Phase 5: 合并导出与可视化（`merge_and_export.py` + `import_to_neo4j.py` + `kg_server.py`）

将增强后的知识图谱导出为 CSV，导入 Neo4j，并通过 Web UI 可视化。

```bash
# 1. 合并并导出 CSV
python merge_and_export.py --client-dir clients/baishan
# 自动检测 knowledge_graph_enhanced.json → 回退到 knowledge_graph.json

# 2. 导入 Neo4j
python import_to_neo4j.py \
  --uri bolt://192.168.77.187:7687 \
  --user neo4j \
  --password <password> \
  --client-dir clients/baishan

# 3. 启动可视化服务
python kg_server.py --password <password>
# 打开 http://localhost:8900
```

**`merge_and_export.py` Pipeline：**
```
resolve knowledge graph file (enhanced → original → legacy filled)
    ↓
merge legacy filled gaps (if knowledge_gaps_filled.json exists)
    ↓
write entities.csv  (id, name, type, observations as JSON array)
write edges.csv     (id, source, relation, target, confidence, source_file, context)
```

**`import_to_neo4j.py` Pipeline：**
```
drop existing index → clear all data → create new index
    ↓
CREATE (n:Entity ...)  for each row in entities.csv
    ↓
MATCH (s), (t) CREATE (s)-[r:RELATION ...]->(t)  for each row in edges.csv
```

**`kg_server.py`（FastAPI + D3.js）：**
- 6 个 REST endpoint：stats, entities, graph, entity/{id}, neighbors, /
- 两种图模式：全图采样（top-N 连接度）/ 中心节点 neighborhood（depth 1/2）
- 左侧面板：实体列表 + 搜索 + 类型过滤
- 中间：D3.js force-directed 图（可拖拽、缩放）
- 右侧面板：选中实体详情 + 关系列表

### Layer 3: Web Service（规划中）

FastAPI 薄桥接层，subprocess → `claude --goal` → 返回结果。不承载 AI 逻辑。

---

### Phase 6: 知识图谱关系审计（`audit_relations.py`）

用不同的 LLM 模型审核 AI 生成的关系边是否合理，防止幻觉。

```bash
# 审计所有 AI 生成边
python audit_relations.py \
  --client-dir clients/baishan \
  --api-key <your-dashscope-api-key> \
  --model deepseek-v4-flash

# 仅审计前 30 条（测试）
python audit_relations.py \
  --client-dir clients/baishan \
  --api-key <key> \
  --model deepseek-v4-flash \
  --limit 30
```

**Pipeline：**
```
read knowledge_graph_enhanced.json
    |
filter edges with confidence == "ai_generated"
    |
for each batch (15 edges):
    build context (source/target entity info)
    send to audit LLM (different model)
    LLM returns verdict per edge: pass / reject + reason
    |
tag edges directly in enhanced.json:
    audit_verdict: "pass" | "reject"
    audit_reason: "..."
    audit_model: "deepseek-v4-flash"
```

**关键设计：**
- **只审计关系边**：定义和别名的幻觉率 <5%，不需要审计
- **跨模型审计**：用不同于生成时的模型来审核，降低同模型同幻觉风险
- **直接打标签**：审计结果写入 `knowledge_graph_enhanced.json` 的边对象上，不生成额外文件
- **过滤集成**：`merge_and_export.py` 和 `export_enhanced.py` 导出时自动过滤 `audit_verdict == "reject"` 的边

---

### Phase 7: 基于知识图谱的文章生成与评估

用 LLM 结合 Neo4j 知识图谱自动生成技术文章，并评估生成质量。

#### 7.1 提取实体密集型摘要（`extract_topic.py`）

从原文中自动提取保留所有技术实体名的结构化摘要。

```bash
python extract_topic.py --input original_article.txt --output topic.txt
```

**设计原则：**
- 保留所有技术实体名（产品名、协议名、标准名、工具名）
- 保留关键数据/指标
- 去掉修饰性文字和重复论述
- 输出长度为原文的 20%-30%

#### 7.2 知识图谱辅助生成文章（`generate_article.py`）

从 Neo4j 查询与主题相关的实体和关系，结合 LLM 生成文章。

```bash
# 从 topic.txt 读取摘要，生成文章
python generate_article.py \
  --text-file topic.txt \
  --neo4j-password <password>

# 指定输出文件
python generate_article.py \
  --text-file topic.txt \
  --neo4j-password <password> \
  --output article_output.txt

# 使用完整上下文模式
python generate_article.py \
  --text-file topic.txt \
  --neo4j-password <password> \
  --context-level full --max-tokens 6000
```

**Pipeline：**
```
read topic.txt (用户输入的摘要)
    |
extract keywords from topic text
    |
query Neo4j: only entities matching keywords + their relations
    |
call LLM with topic + filtered KG context
    |
write article_output.txt
```

**关键设计：**
- **关键词匹配过滤**：只查询与主题关键词匹配的实体，不传入全部图谱，防止模型看到不相关实体后自行编造关联
- **事实约束提示词**：6 条硬性规则，禁止编造品牌/体系名称，禁止自行推断实体关系
- **输入输出均为 txt**：输入 topic.txt，输出 article_output.txt

#### 7.3 文章质量评估（`evaluate_article.py`）

用另一个 LLM 模型对比原文和生成文章，输出结构化评审报告。

```bash
python evaluate_article.py \
  --topic topic.txt \
  --original original_article.txt \
  --generated article_output.txt \
  --output evaluation.txt \
  --neo4j-password <password>
```

**评估维度：**
| 维度 | 说明 |
|------|------|
| 事实准确性 | 生成文章中的技术描述是否与原文一致 |
| 完整性 | 原文关键信息是否都被覆盖 |
| 一致性 | 是否偏离原文核心观点 |
| 知识图谱利用 | 是否正确使用了图谱中的实体和关系 |
| 专业深度 | 技术深度是否与原文匹配 |

**输出格式：**
```
【结论】：通过 / 需修改 / 不通过
各维度评分（1-10）+ 理由
具体事实错误 / 遗漏列表
改进建议
```

#### 7.4 事实校验（`verify_fact.py`）

输入一段话，结合知识图谱判断是否合理。

```bash
# 直接输入
python verify_fact.py \
  --text "YUNDUN Web安全加速产品支持定向威胁诱捕" \
  --neo4j-password <password>

# 从文件读取
python verify_fact.py \
  --text-file claim.txt \
  --neo4j-password <password> \
  --output result.txt
```

**Pipeline：**
```
input text → extract keywords → query Neo4j (matching entities + relations)
    |
call LLM with text + KG facts
    |
output: 结论 (合理/部分合理/不合理/无法确认) + 置信度 + 详细分析
```

#### 7.5 完整工作流

```bash
cd E:\work\doc2geo

# Step 1: 从原文提取实体密集型摘要
python extract_topic.py --input original_article.txt --output topic.txt

# Step 2: 基于知识图谱生成文章
python generate_article.py --text-file topic.txt --neo4j-password <password>

# Step 3: 评估生成质量
python evaluate_article.py --neo4j-password <password>

# Step 4: （可选）单独校验某段话的事实
python verify_fact.py --text "某段待核查的文字" --neo4j-password <password>
```

---

### Phase 8: Neo4j 图谱查询（`query_neo4j.py`）

查询 Neo4j 中知识图谱的综合统计信息。

```bash
python query_neo4j.py \
  --uri bolt://192.168.77.187:7687 \
  --password <password>
```

**查询内容：**
- 节点总数、关系总数
- 实体类型分布
- 关系类型分布（Top 15）
- AI 生成边的审计状态（通过/拒绝/未审计）
- Top 10 高连接度实体
- 孤立节点
- 数据健康评分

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
├── export_enhanced.py         # 精简版导出（支持 --filter-reject 过滤）
└── llm/                       # 零依赖 LLM API 客户端
    └── client.py              # OpenAI 兼容 HTTP 调用

clients/{name}/
├── raw_docs/                  # 源文档
└── knowledge/                 # 结构化输出
    ├── document_outline.json
    ├── knowledge_graph.json           # 原始知识图谱（只读）
    ├── knowledge_graph_enhanced.json  # Phase 4: LLM 补齐后的图谱
    ├── knowledge_graph_enhanced_partial.json  # 断点续跑检查点
    ├── term_glossary.json             # 术语表（从图谱派生）
    ├── knowledge_gaps.json            # Phase 3: 缺口报告 + 问题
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

# 项目根目录工具脚本
fill_gaps_v2.py              # Phase 4: LLM 自动补齐缺口
audit_relations.py           # Phase 6: AI 生成关系审计
merge_and_export.py          # Phase 5: 合并导出 CSV（支持 audit reject 过滤）
import_to_neo4j.py           # Phase 5: 导入 Neo4j
kg_server.py                 # Phase 5: FastAPI 可视化后端
kg_viewer.html               # Phase 5: D3.js 可视化前端
query_neo4j.py               # Phase 8: Neo4j 图谱统计查询
generate_article.py          # Phase 7: 知识图谱辅助文章生成
evaluate_article.py          # Phase 7: 文章质量评估
verify_fact.py               # Phase 7: 事实校验
extract_topic.py             # Phase 7: 从原文提取实体密集型摘要
testapi.py                   # 本地 LLM API 调用测试
```

## 环境

- Python 3.12 | 包管理：`uv`
- Claude Code CLI（AI 框架调度器）

## 脚本清单

### 根目录工具脚本

| 脚本 | 说明 | 运行方式 |
|------|------|----------|
| `fill_gaps_v2.py` | 使用阿里云百联 API 自动填补知识图谱结构性缺口，支持模型回退、断点续跑 | `python fill_gaps_v2.py --client-dir clients/baishan --api-key <key>` |
| `audit_relations.py` | 用不同 LLM 审核 AI 生成的关系边（`confidence == "ai_generated"`），防止幻觉，结果直接打标签到 enhanced.json | `python audit_relations.py --client-dir clients/baishan --api-key <key> --model deepseek-v4-flash` |
| `merge_and_export.py` | 合并增强后的知识图谱并导出为 CSV，自动过滤 `audit_verdict == "reject"` 的边。支持合并旧版 `knowledge_gaps_filled.json` | `python merge_and_export.py --client-dir clients/baishan` |
| `import_to_neo4j.py` | 将 entities.csv 和 edges.csv 导入 Neo4j 图数据库，自动创建索引和关系 | `python import_to_neo4j.py --uri bolt://192.168.77.187:7687 --password <password>` |
| `kg_server.py` | 启动 FastAPI 可视化后端服务，开放 6 个 REST API 端点 | `python kg_server.py --password <password>`（打开 http://localhost:8900） |
| `kg_viewer.html` | D3.js 力导向图可视化前端，支持实体搜索、类型过滤、拖拽缩放、详情面板（含来源信息） | 由 `kg_server.py` 自动托管，浏览器打开 http://localhost:8900 |
| `query_neo4j.py` | 查询 Neo4j 中知识图谱的综合统计信息，含节点/关系分布、审计状态、健康评分 | `python query_neo4j.py --uri bolt://192.168.77.187:7687 --password <password>` |
| `generate_article.py` | 从 Neo4j 查询与主题相关的实体和关系，结合本地 LLM 生成技术文章。支持关键词匹配过滤+1-hop邻居查询 | `python generate_article.py --text-file topic.txt --neo4j-password <password>` |
| `evaluate_article.py` | 用另一个 LLM 对比原文和生成文章，输出结构化评审报告（5 维度评分 + 事实错误/遗漏列表） | `python evaluate_article.py --topic topic.txt --original original_article.txt --generated article_output.txt --output evaluation.txt --neo4j-password <password>` |
| `verify_fact.py` | 输入一段话，结合知识图谱判断是否合理（结论：合理/部分合理/不合理/无法确认） | `python verify_fact.py --text "待核查文字" --neo4j-password <password>` |
| `extract_topic.py` | 从原文中自动提取实体密集型摘要，保留所有技术实体名、协议名、标准名，去掉修饰性文字 | `python extract_topic.py --input original_article.txt --output topic.txt` |
| `testapi.py` | 本地 LLM API 调用测试脚本 | `python testapi.py`（查看 API 连接状态） |

### ingest/ 目录工具脚本

| 脚本 | 说明 | 运行方式 |
|------|------|----------|
| `ingest/cli.py` | Layer 1 文档解析入口，批量解析 docx/pdf/pptx/xlsx 为结构化 JSON | `.venv/bin/python -m ingest.cli --client-dir clients/baishan` |
| `ingest/term_extraction/orchestrator.py` | Phase 2a 术语抽取，从文档中提取技术术语表 | `.venv/bin/python -m ingest.term_extraction.orchestrator --client-dir clients/baishan --execute` |
| `ingest/fact_extraction/orchestrator.py` | Phase 2b 事实卡片抽取，提取 subject-predicate-object 三元组构建知识图谱 | `.venv/bin/python -m ingest.fact_extraction.orchestrator --client-dir clients/baishan --execute --resume` |
| `ingest/relation_extraction/orchestrator.py` | Phase 2c 概念关系抽取，抽取实体间语义关系（is_a, depends_on 等 6 种） | `.venv/bin/python -m ingest.relation_extraction.orchestrator --client-dir clients/baishan --execute --resume` |
| `ingest/gap_detection/orchestrator.py` | Phase 3 知识缺口探测，自动识别孤立实体、缺少定义、低连接度等结构性缺口 | `.venv/bin/python -m ingest.gap_detection.orchestrator --client-dir clients/baishan` |
| `ingest/export_enhanced.py` | 精简版导出工具，读取 `knowledge_graph_enhanced.json` 直接导出 CSV，可选 `--filter-reject` 过滤 | `cd ingest && python export_enhanced.py --filter-reject` |
| `ingest/llm/client.py` | 零依赖（stdlib only）OpenAI 兼容 HTTP 客户端，供各 Phase 编排器调用 LLM API | 被其他脚本调用，不直接运行 |

### 客户端文件

| 文件 | 说明 | 路径 |
|------|------|------|
| `knowledge_graph.json` | 原始知识图谱（只读，由 Phase 2b/2c 生成） | `clients/{name}/knowledge/` |
| `knowledge_graph_enhanced.json` | Phase 4 LLM 补齐后的增强图谱（含 AI 生成边 + 审计标签） | `clients/{name}/knowledge/` |
| `knowledge_gaps.json` | Phase 3 缺口报告 + 客户端问题（830 个结构性缺口） | `clients/{name}/knowledge/` |
| `entities.csv` | 导出实体 CSV（id, name, type, observations） | `clients/{name}/knowledge/import/` |
| `edges.csv` | 导出关系 CSV（id, source, relation, target, confidence, source_file, context, audit_verdict） | `clients/{name}/knowledge/import/` |
| `topic.txt` | 用户输入的摘要，用于文章生成 | 项目根目录 |
| `original_article.txt` | 原文，用于评估对比 | 项目根目录 |
| `article_output.txt` | 知识图谱生成的文章 | 项目根目录 |
| `evaluation.txt` | 评估报告 | 项目根目录 |
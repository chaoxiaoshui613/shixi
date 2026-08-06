# doc2geo 新对话开场说明

把这份文档当作“项目总说明”。如果你要重新开一个对话，建议先让新对话阅读这份文件，再开始提问或改代码。

## 1. 项目一句话

`doc2geo` 的目标是把客户资料（PDF / PPT / Word / Excel / Markdown 等）自动转成结构化知识资产：

1. 先把原始文档解析成统一的 `text_sections.json`
2. 再抽取术语、事实三元组、概念关系
3. 再做知识缺口检测与补齐
4. 最后导出 Neo4j 和 Milvus RAG

当前项目里已经不再使用 Chroma，RAG 走的是 `Milvus`。

## 2. 整体流程

### 第 1 层：文档解析 ingest

输入是 `clients/<client>/raw_docs/` 下的原始材料。

作用不是做知识抽取，而是先把文档切成后续可处理的结构化切片。

输出主要有：

- `document_outline.json`
- `parameters.json`
- `text_sections.json`
- `ingest_summary.json`

其中：

- `text_sections.json` 是后续 terms / facts / relations 的主要输入
- `parameters.json` 保存表格结构化结果
- `document_outline.json` 保存文档标题层级

### 第 2 层：validate

只负责检查解析质量，不改数据。

它会看：

- section 是否过空
- paragraph 是否太少
- table 是否太多或太少
- 标题层级是否合理

它的意义是告诉你“这批材料适不适合继续往下抽取”，不是判断任务失败。

### 第 3 层：terms

这一步从 `text_sections.json` 里抽“术语表”。

它的目标不是总结全文，而是先把后面图谱会用到的实体底座整理出来：

- 产品名
- 技术名
- 缩写
- 行业术语
- 概念词

输出是 `term_glossary.json`。

重要点：

- 它会先把每个 section 渲染成自然语言文本
- 再按文档 / part 分块
- 如果某个块太长、返回空、或 JSON 不合法，就会缩小块继续重试

### 第 4 层：facts

这一步抽的是“原文里明确说出来的事实关系”。

它更像：

- 某实体提供什么能力
- 某产品支持什么场景
- 某技术适用于什么环境

它会先读 `term_glossary.json` 作为实体底座，再结合 `text_sections.json` 找证据。

输出是合并到 `knowledge_graph.json` 里的事实边。

特点：

- 不是单纯按 section 一刀切
- 会先按文档聚合，再粗切，再在失败时递归拆分
- 支持 chunk 级缓存和断点续跑

### 第 5 层：relations

这一步抽的是“术语之间更抽象的概念关系”。

它更偏向图谱结构，不是原文逐句陈述。

常见关系包括：

- `is_a`
- `part_of`
- `depends_on`
- `supports`
- `uses`
- `provides`
- `requires`

输出同样并入 `knowledge_graph.json`。

### 第 6 层：gaps

这一步不补齐，只负责找缺口。

典型缺口：

- `missing_definition`
- `orphan_entity`
- `no_semantic_relations`
- `low_connectivity`
- `missing_variant`

输出是 `knowledge_gaps.json`。

### 第 7 层：fill_gaps

这一步开始真正补图谱。

它会读取 `knowledge_graph.json` 和 `knowledge_gaps.json`，然后用模型生成补齐内容，写入 `knowledge_graph_enhanced.json`。

现在支持的补齐范围不是硬编码死的，可以按 scope 控制：

- `core`：优先补前几类更关键的缺口
- `all`：把所有缺口都尽量补

### 第 8 层：audit_relations

这一步是审核 AI 补出来的边。

作用是防止模型乱补、反向、胡连。

审核结果会写回增强图谱，常见 verdict：

- `pass`
- `reject`
- `pending`

### 第 9 层：repair_relations

这一步只处理被拒绝的边。

会根据拒绝原因生成受约束的修复候选，比如：

- 方向错了就尝试反向
- 关系类型不对就换一种更合适的关系

修复候选后还要再走二次审核。

### 第 10 层：merge_export

把增强图谱整理成外部导入格式：

- `entities.csv`
- `edges.csv`

### 第 11 层：neo4j_import

把 CSV 导入 Neo4j。

当前逻辑是按 `client_id` 隔离数据，避免不同客户互相覆盖。

### 第 12 层：rag

基于 `text_sections.json` 构建 Milvus collection。

当前是 Milvus，不是 Chroma。

## 3. section 是什么

`section` 可以理解成“带标题的一小块材料”。

它通常包含：

- 一个标题
- 这个标题下的正文段落
- 这个标题附近的表格

`section_to_text()` / `section_body_blocks()` 会把这些结构渲染成可喂给模型的纯文本。

## 4. 当前比较关键的实现习惯

### 术语抽取

- 先把 section 渲染成文本
- 按文档聚合，再分块
- 遇到长块或坏 JSON 就递归拆分

### 事实抽取

- 不是固定一个 section 一个请求
- 会按文档聚合成大块，再按阈值切分
- 失败后只细分失败块

### 关系抽取

- 主要看术语间的结构关系
- 如果一个块里实体太少，可能直接跳过

### 图谱补齐

- `fill_gaps` 先生成候选
- `audit_relations` 再审核
- `repair_relations` 只修被拒绝边

## 5. 常见问题

- `deepseek-v4-flash` 有时会返回空内容或截断 JSON
- 这通常不是文档本身坏了，而是模型输出不稳定、超时、或 token 预算不合适
- 单个 section 太碎会让 token 利用率很差，所以现在事实和关系抽取都做了分块
- 你现在已经有多个客户目录，所有新客户都应该通过 `DOC2GEO_CLIENT_DIR` 隔离

## 6. 建议新对话一开始就读这份文件

可以直接把下面这段发给新对话：

```text
先阅读 docs/new_chat_brief.md，再结合 README.md 和 docs/pre_gap_pipeline_readme.md 理解项目。
我这个项目是文档解析 -> 术语抽取 -> 事实抽取 -> 关系抽取 -> gap 检测 -> gap 补齐 -> 审核 -> 导出 Neo4j / Milvus。
请优先理解每一步“做什么、怎么做、输出什么”，不要先讲命令。
```


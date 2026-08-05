# doc2geo 补 Gap 前流程说明

这份说明只讲一件事：从客户原始材料到 `gaps` 之前，系统每一步到底在做什么、怎么做、输出什么。

它不讲启动命令，不讲环境变量，不讲部署。

## 总览

输入是客户目录下的原始材料，通常包括：

- PDF
- Word
- PPT
- Excel
- Markdown

输出会一路流向这几个核心文件：

- `document_outline.json`
- `parameters.json`
- `text_sections.json`
- `term_glossary.json`
- `knowledge_graph.json`
- `knowledge_gaps.json`

整体逻辑是：

```text
原始材料
  -> ingest 结构化解析
  -> validate 质量检查
  -> terms 术语抽取
  -> facts 事实三元组抽取
  -> relations 概念关系抽取
  -> knowledge_graph.json
  -> gaps 缺口识别
  -> knowledge_gaps.json
```

---

## 1. ingest：把材料变成可处理的结构化切片

### 1.1 这一步干什么

`ingest` 的作用，是把客户给的原始文件统一拆成系统内部能继续处理的结构化数据。

它不是“抽知识”，而是先解决一个更基础的问题：

> 这份材料里，标题在哪，正文在哪，表格在哪，哪一段属于哪个小节。

### 1.2 它怎么做

系统会把每份材料解析成一组 `section`。

一个 `section` 代表的是：

- 一个标题
- 这个标题下面的正文段落
- 这个标题附近的表格

你可以把它理解成一个“带标题的小知识块”。

### 1.3 section 的结构

典型结构大致是这样：

```json
{
  "source_file": "见行科技（ACTUSTECH）品牌素材库.md",
  "heading": "一、企业基础信息",
  "level": 2,
  "paragraphs": [],
  "page_number": 3,
  "needs_llm_segmentation": false,
  "tables": [
    {
      "headers": ["项目", "内容"],
      "rows": [
        ["公司全称", "安徽见行科技有限公司"],
        ["品牌简称", "见行科技 / ACTUSTECH"],
        ["成立时间", "2019年1月2日"]
      ]
    }
  ]
}
```

### 1.4 `paragraphs` 是什么

`paragraphs` 是正文文本。

它保存的是从材料里直接提取出来的自然语言内容，比如：

```json
{
  "heading": "核心技术方向",
  "paragraphs": [
    "高精度电涡流位移传感",
    "内置温度补偿模块"
  ]
}
```

### 1.5 `tables` 是什么

`tables` 是结构化表格。

它的价值很大，因为很多客户材料真正有用的信息，往往就埋在表里，而不是散文式正文里。

例如：

```json
{
  "heading": "企业基础信息",
  "tables": [
    {
      "headers": ["项目", "内容"],
      "rows": [
        ["公司全称", "安徽见行科技有限公司"],
        ["品牌简称", "见行科技 / ACTUSTECH"]
      ]
    }
  ]
}
```

### 1.6 `ingest` 的输出

这一步会产出四个文件：

#### `document_outline.json`

记录文档的目录结构，主要看材料的层级是否被识别对了。

```json
[
  {
    "source_file": "产品介绍.pdf",
    "title": "产品介绍",
    "children": [
      {"heading": "产品概述", "level": 1, "page_number": 1},
      {"heading": "核心能力", "level": 2, "page_number": 3}
    ]
  }
]
```

#### `text_sections.json`

这是后续术语、事实、关系抽取的主输入。

它保存每个 section 的正文和表格，不负责总结，只负责把文档切成可处理的块。

#### `parameters.json`

保存所有表格的结构化摘要，便于后续复用。

```json
[
  {
    "source_file": "品牌素材库.md",
    "nearest_heading": "企业基础信息",
    "headers": ["项目", "内容"],
    "rows": [
      ["公司全称", "安徽见行科技有限公司"],
      ["品牌简称", "见行科技 / ACTUSTECH"]
    ]
  }
]
```

#### `ingest_summary.json`

保存这次解析的总览信息：

```json
{
  "files_processed": 1,
  "files_failed": 0,
  "total_sections": 58,
  "total_tables": 41
}
```

---

## 2. validate：检查解析结果是不是靠谱

### 2.1 这一步干什么

`validate` 不抽知识，也不改数据。

它只检查 `ingest` 出来的结果质量够不够后续使用。

### 2.2 它看什么

主要看这些：

- section 总数
- 空 section 比例
- paragraph 数量
- table 数量
- 标题层级是否合理
- 是否有明显异常的表格

### 2.3 为什么空 section 不一定是坏事

有些材料本身就是表格型材料。

比如：

- 企业信息页
- 资质页
- 参数页

这些 section 里可能没有正文段落，但有大量表格。

所以 `validate` 看的不是“有没有正文”，而是“这份材料是否整体可用”。

### 2.4 输出怎么看

典型报告会像这样：

```text
Sections: 58 (38 empty, 66%)
Paragraphs: 9 (592 chars, median 60)
Tables: 41 (0 poor quality)
Verdict: ISSUES
```

意思不是“解析失败”，而是“材料结构偏表格化，正文少，后面要更依赖表格信息”。

---

## 3. terms：从材料里抽术语表

### 3.1 这一步干什么

`terms` 的目标，是先把材料里的“实体词汇”找出来。

这些词汇后面会变成：

- 知识图谱里的实体
- facts 的 subject / object 候选
- relations 的可连接节点

它关注的是：

- 产品名
- 技术名
- 缩写
- 行业术语
- 领域概念

### 3.2 它怎么组织输入

`terms` 不是直接把原文件丢进去，而是先把 `text_sections.json` 里的 section 渲染成文本。

注意：术语抽取的内容来源就是 `text_sections.json` 本身，不经过任何压缩或摘要。

每个 section 会通过 `ingest/section_text.py` 中的 `section_to_text()` 函数渲染成纯文本。渲染时会保留标题，并把表格转成自然语言句子，最终变成类似这样的文本块：

```text
### 一、企业基础信息
项目为公司全称；内容为安徽见行科技有限公司。
项目为品牌简称；内容为见行科技 / ACTUSTECH。
```

注意两点：

- 标题会保留（渲染成 markdown 标题行，如 `## 一、企业基础信息`）
- 表格不会丢，而是被转成自然语言句子

### 3.3 为什么要把表格转成句子

因为术语抽取模型更擅长读自然语言。

如果直接把表格原样塞给模型，很多重要字段会被分散在行列结构里，不如一句一句更稳。

所以表格会被渲染成这种形式：

```text
项目为公司全称；内容为安徽见行科技有限公司。
项目为品牌简称；内容为见行科技 / ACTUSTECH。
```

### 3.4 它怎么切片

`terms` 的切片方式是：

1. 先按 `source_file` 聚合成整篇文档
2. 再把文档内容按长度切成若干个 part
3. 每个 part 都是一个独立的术语抽取任务

切分时尽量保留原来的行边界，避免把一句话硬截断。

切分的默认长度阈值由 `--max-chars` 参数控制，默认值是 **2000** 字符（不是 10000）。如果一个文档总长度不超过这个阈值，就整篇作为一个 prompt；如果超过了，就按行边界拆成多个 part。

### 3.5 失败了怎么办

如果某个 part 太长、模型返回空内容、或者返回了非法 JSON，系统会按顺序做这几件事：

1. **空响应重试**：如果 API 返回空内容（可能是 token 耗尽），系统会用 `compact_retry_prompt()` 构造一个更严格的提示词，以更大预算（`max_tokens=4096`）重试一次。
2. **JSON 解析失败重试**：如果返回的内容无法解析为 JSON，同样用 `compact_retry_prompt()` 重试，要求模型只返回最多 30 个高价值术语、每个解释不超过 45 个汉字。
3. **递归拆分**：如果重试后仍然失败，且当前 part 长度超过 700 字符、递归深度未超过 2 层，系统会把这个 part 拆成更小的 subpart，每个 subpart 独立重试，最后把结果合并。

所以 `terms` 的原则不是"一段失败就整篇重来"，而是：

> 先保留原文结构，失败后只缩小失败局部。

### 3.6 双格式兼容和 JSON 恢复

术语抽取的 LLM 输出可能有两种格式：

- 包装格式：`{"terms": [...]}`
- 裸数组格式：`[...]`

系统通过 `_parse_terms_response()` 同时兼容这两种格式，统一转换成 `{"terms": [...]}` 结构后再处理。

此外，`extract_json_from_response()` 函数会从模型回复中提取 JSON：

- 自动去除 markdown 代码块标记（```` ```json ... ``` ````）
- 从混合文本中找到第一个 `{` 或 `[` 和最后一个 `}` 或 `]`，截取出 JSON 片段

这能处理模型在 JSON 前后加了多余文字的情况。

### 3.7 `terms` 抽出来是什么

输出是 `term_glossary.json`。

示例：

```json
[
  {
    "term": "ACTUSTECH",
    "plain": "见行科技的品牌简称或英文标识。",
    "category": "acronym",
    "variants": ["见行科技", "安徽见行科技有限公司"]
  },
  {
    "term": "电涡流位移传感",
    "plain": "一种用于高精度位移测量的传感技术。",
    "category": "concept",
    "variants": []
  }
]
```

### 3.8 这一步的意义

术语表不是最后答案，但它决定了后面图谱能不能站起来。

它相当于先告诉系统：

- 哪些名字算实体
- 哪些别名可以合并
- 哪些词是后面抽事实和关系的主角

---

## 4. facts：抽“原文里明说的事实三元组”

### 4.1 这一步干什么

`facts` 负责抽“文档明说了什么”。

它更像是：

```text
某实体 -> 拥有什么能力 / 提供什么服务 / 适用什么场景 / 满足什么要求
```

它抽的是原文中较明确的事实，不是纯推理。

### 4.2 facts 和 terms 的关系

`facts` 不是重新发明实体。

它先读取 `term_glossary.json`，把里面的术语作为已知实体底座，再去原文里找这些实体之间的事实。

所以 facts 的核心是：

- 已知实体
- 原文证据
- 明确事实

### 4.3 facts 的输入长什么样

facts 读两类东西：

- `term_glossary.json`（通过 `knowledge_graph.json` 中的实体底座获取）
- `text_sections.json`

它会用 `ingest/section_text.py` 中的 `section_body_blocks()` 函数，把每个 section 的正文段落和表格一起渲染成连续文本，再送去模型。

### 4.4 facts 现在怎么切片

这一步现在不是"一个 section 一个 prompt"。

现在的逻辑是：

1. 按 `source_file` 把所有 section 聚合成一篇文档
2. 先用 `section_body_blocks()` 把 section / paragraph / table 全部渲染成连续文本
3. 再按 `max_chars`（默认 **5000**，可用环境变量 `DOC2GEO_FACT_MAX_CHARS` 覆盖）粗切成几个大块
4. 相邻 chunk 之间有 **80 字符**的重叠（`overlap_chars`，环境变量 `DOC2GEO_FACT_OVERLAP_CHARS`），避免事实被截断在边界上
5. 每个大块单独做事实抽取
6. 如果某个大块失败，再把这个失败块递归拆小（深度限制 3 层，文本超过 800 字符才会触发）

也就是说：

> 先粗切，后精拆。

不是把整篇文档直接硬切成很多碎片，也不是固定一 section 一次。

### 4.5 为什么这么做

因为 facts 需要上下文。

如果切得太碎：

- 一个事实的主体和客体容易被切开
- 证据句不完整
- 模型更容易胡猜

如果切得太大：

- token 太多
- 输出容易不稳定
- 单次调用失败成本太高

所以现在用的是折中方案：

- 先尽量保持大块上下文
- 出错后再只细拆失败块

### 4.6 facts 如何匹配实体

每个 chunk 里会先找出当前片段中出现的术语。

能命中的术语会列给模型当 subject 候选。

这意味着事实抽取不是"盲抽"，而是"围绕当前片段里的实体抽"。

### 4.7 facts 允许抽什么

facts 允许的对象，不一定非得是另一个已知实体。

它还可以是短文本描述，比如：

```text
达到±0.2 nm 精度
支持多通道同步测量
适用于真空环境
```

所以 facts 更像"原文事实卡片"。

当事实边引入了一个术语表里没有的新实体（比如新的 object），系统会自动为它创建实体节点（source 和 target 两端都会检查），避免出现"边指向了不存在的节点"的问题。

### 4.8 facts 的容错和断点续跑

facts 有几层容错机制：

- **多轮重试**：每个 chunk 最多尝试 3 次（初始 + 2 轮格式重试），每轮用更严格的提示词要求模型只返回合法 JSON。
- **JSON 恢复**：`_try_recover_json()` 函数能处理 reasoning 模型 token 耗尽导致的截断输出——它会尝试补全缺失的引号、移除多余的逗号，或者从截断的数组中抢救出已经完整的事实对象。
- **断点续跑**：每个 chunk 的 LLM 响应会缓存到 `.fact.response.json` 文件中。如果中途中断，用 `--resume` 重跑时会跳过已缓存的 chunk，只重跑失败或未完成的部分。

### 4.9 facts 输出是什么

输出仍然合并进 `knowledge_graph.json`。

一个事实三元组长这样：

```json
{
  "subject": "电涡流位移传感",
  "predicate": "supports",
  "object": "高精度位移测量",
  "confidence": "high",
  "context": "电涡流位移传感可用于高精度位移测量",
  "category": "capability"
}
```

### 4.10 facts 的意义

它把“术语表里的名词”变成“图谱里的可用边”。

---

## 5. relations：抽“术语之间的概念关系”

### 5.1 这一步干什么

`relations` 负责抽实体之间更抽象的连接关系。

它关注的不是一句话里是否出现了一个事实，而是：

- A 是否依赖 B
- A 是否属于 B
- A 是否支撑 B
- A 是否提供 B

### 5.2 facts 和 relations 的区别

可以简单理解成：

- `facts` 更偏“原文陈述”
- `relations` 更偏“图谱结构”

例如：

- facts 可能抽到：`电涡流位移传感 --supports--> 高精度位移测量`
- relations 可能抽到：`电涡流位移传感 --part_of--> 测量系统`

### 5.3 relations 的输入

它读：

- `knowledge_graph.json`（已有实体底座）
- `text_sections.json`（原文证据）

`knowledge_graph.json` 提供前面 terms 和 facts 已经积累的实体列表，`text_sections.json` 提供原文上下文。

### 5.4 relations 怎么切片

现在 relations 也不是"一个 section 一个任务"。

而是和 facts 一样的策略：文档聚合 + 粗切 + 递归拆小。

1. 先按 `source_file` 聚合整篇文档
2. 用 `section_body_blocks()` 渲染成连续文本
3. 按 `max_chars`（默认 1000，环境变量 `DOC2GEO_RELATION_MAX_CHARS`）粗切成大块，相邻块之间有 80 字符重叠（环境变量 `DOC2GEO_RELATION_OVERLAP_CHARS`）
4. 每个粗块里只保留当前片段能命中的实体
5. **少于两个实体的块直接跳过**（无法形成合法关系对）
6. 若该块失败，再递归拆小（深度限制 3 层）

### 5.5 为什么少于两个实体会跳过

因为 relations 要的是：

```text
实体 A  --关系-->  实体 B
```

如果一个片段只命中了 0 个或 1 个实体，就无法形成合法关系对。

所以这类片段会被跳过，避免浪费模型调用，也避免制造假关系。

### 5.6 relations 输出是什么

输出还是合并进 `knowledge_graph.json`。

示例：

```json
{
  "subject": "白山云",
  "relation": "provides",
  "object": "安全服务",
  "confidence": "high",
  "context": "白山云提供安全服务"
}
```

### 5.7 relations 的意义

它把“文档里提过的实体”连成网络，形成更像知识图谱的结构。

---

## 6. `knowledge_graph.json`：把术语、事实、关系合在一起

### 6.1 这一步是什么

这是前面三步的汇总结果。

它保存：

- 实体
- 实体解释
- 别名
- 事实边
- 概念关系边

### 6.2 实体从哪里来

主要来自三类：

- `terms` 抽出来的术语
- `facts` 中出现的新 object（系统会自动创建对应的实体节点）
- 后续补充进来的实体

每个实体的结构包含：

```json
{
  "id": "actustech",
  "name": "ACTUSTECH",
  "type": "acronym",
  "observations": ["见行科技的品牌简称或英文标识。"]
}
```

- `id`：实体的唯一标识，由实体名称标准化而来
- `name`：实体的显示名称
- `type`：实体类型（acronym / concept / product / jargon / term 等）
- `observations`：观察列表，存实体的定义和补充说明

### 6.3 边从哪里来

主要来自四类：

- 术语定义边（`has_definition`）：术语指向它的纯文本解释
- 术语别名边（`has_variant`）：术语指向它的别名或缩写
- facts 事实边：如 `provides`、`supports`、`used_in` 等
- relations 概念关系边：如 `depends_on`、`part_of`、`is_a` 等

每条边的结构包含：

```json
{
  "id": "actustech--a1b2c3d4",
  "source": "actustech",
  "relation": "has_definition",
  "target": "__text__",
  "confidence": "high",
  "source_file": "品牌素材库.md",
  "context": "见行科技的品牌简称或英文标识。"
}
```

- `id`：边的唯一标识，由 (source, relation, target) 三元组哈希生成
- `source`：起点实体 ID
- `relation` / `predicate`：关系类型
- `target` / `object`：终点实体 ID（定义边的 target 是特殊节点 `__text__`）
- `confidence`：置信度（high / medium / low）
- `source_file`：来源文件
- `context`：原文证据片段

### 6.4 这一步为什么重要

因为后面的 `gaps` 不是直接看原文，而是看图谱有没有空洞。

所以 `knowledge_graph.json` 是整个补 Gap 流程的中枢。

---

## 7. `knowledge_gaps.json`：找图谱里的缺口

### 7.1 这一步干什么

`gaps` 不负责补知识，只负责判断：

> 现在这张图谱哪里还不完整？

### 7.2 它看什么

`gaps` 会用 5 条程序化规则检测结构性缺口：

| 缺口类型 | 含义 | 严重度 |
|---|---|---|
| `missing_definition` | 实体没有定义（observations 为空） | high |
| `orphan_entity` | 实体完全孤立，没有任何边也没有定义 | high |
| `no_semantic_relations` | 实体只有定义/别名边，没有语义关系（如 provides、depends_on） | medium |
| `low_connectivity` | 实体连边太少（少于 3 条） | medium |
| `missing_variant` | 实体缺少别名或变体 | low |

优先级从高到低大致是：

```text
missing_definition > orphan_entity > no_semantic_relations > low_connectivity > missing_variant
```

其中 `orphan_entity` 最特殊：如果一个实体既没有边也没有定义，它会被标记为孤立实体，并且跳过其他规则的检查——因为连定义都没有的孤立实体，其他缺口类型已经没有意义了。

### 7.3 输出是什么

输出是 `knowledge_gaps.json`。

它通常会分成两部分：

- `structural_gaps`
- `questions`

示例：

```json
{
  "generated_at": "2026-08-04",
  "client": "jianxingkejitest",
  "structural_gaps": [
    {
      "id": "lowconn_C202",
      "type": "low_connectivity",
      "severity": "medium",
      "entity_id": "C202",
      "entity_name": "C202",
      "description": "'C202' has only 1 edge(s).",
      "evidence": "1 incident edges"
    }
  ],
  "questions": [
    {
      "id": "q_lowconn_C202",
      "gap_id": "lowconn_C202",
      "question": "关于'C202'还有哪些重要信息没有覆盖？",
      "category": "general",
      "priority": "medium"
    }
  ]
}
```

---

## 8. `section_to_text`：section 怎么变成文本

前面 terms、facts、relations 都需要把 `text_sections.json` 里的 section 渲染成纯文本再送给模型。这个渲染逻辑统一放在 `ingest/section_text.py` 里，被三个阶段共享使用。

### 8.1 为什么需要渲染

因为 LLM 更擅长读自然语言，而不是 JSON 结构。

如果直接把 section 的 JSON 塞给模型，标题层级、表格行列结构会让模型难以理解。所以系统会把每个 section 渲染成一段"像人写的"文本。

### 8.2 核心函数

`ingest/section_text.py` 里定义了这几个函数：

- **`section_heading_line(sec)`**：生成标题行。根据 section 的 level 生成 markdown 标题，比如 level=2 就生成 `## 一、企业基础信息`。
- **`section_paragraphs(sec)`**：提取正文段落。从 `paragraphs` 字段里取出非空文本。
- **`table_to_text(table, table_index)`**：把整个表格转成自然语言文本。会先输出一行标题（如"表格1；企业基础信息："），再列出列名，最后逐行转成句子。
- **`table_row_to_sentence(headers, row)`**：把表格的一行转成一句话。比如表头是 `["项目", "内容"]`，行是 `["公司全称", "安徽见行科技有限公司"]`，就会生成：
  ```text
  项目为公司全称；内容为安徽见行科技有限公司。
  ```
- **`section_body_blocks(sec)`**：把正文段落和所有表格拼接成一个文本块列表。段落在前，表格在后，每个表格都会通过 `table_to_text()` 转成文本。
- **`section_to_text(sec, include_tables=True)`**：完整渲染一个 section。先输出标题行，再输出正文和表格内容，最终拼成一段完整文本。

### 8.3 渲染效果对比

原始 section JSON：

```json
{
  "heading": "一、企业基础信息",
  "level": 2,
  "paragraphs": [],
  "tables": [
    {
      "headers": ["项目", "内容"],
      "rows": [["公司全称", "安徽见行科技有限公司"]]
    }
  ]
}
```

经过 `section_to_text()` 渲染后：

```text
## 一、企业基础信息
表格1：
列包括：项目、内容。
项目为公司全称；内容为安徽见行科技有限公司。
```

如果表格自身带了 `nearest_heading` 字段（`parameters.json` 中的表格通常有），标题行会变成 `表格1；企业基础信息：`。

terms 用 `section_to_text()` 渲染，facts 和 relations 用 `section_body_blocks()` 渲染（只取正文和表格内容，不包含标题行），但底层逻辑是一样的。

---

## 9. 这一套前置流程最终在干什么

把一整套流程压缩成一句话，就是：

```text
先把客户材料变成结构化切片，再从切片里抽术语、事实和关系，最后把图谱里的缺口整理成可追问的问题。
```

更具体一点：

- `ingest` 负责“看懂文档结构”
- `validate` 负责“判断解析质量”
- `terms` 负责“找出实体词汇”
- `facts` 负责“抽出原文事实”
- `relations` 负责“连出实体关系”
- `gaps` 负责“找出图谱空洞”

到这里为止，系统已经有了后续补齐所需的全部底座。

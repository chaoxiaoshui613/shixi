# doc-ingest：GEO引擎阶段一 - 文档解析服务（最小骨架）

## 这个服务做什么 / 不做什么

**做的事**（全部是确定性代码解析，不调用任何LLM，不产生幻觉风险）：
- 解析 `.docx` / `.pdf`，按标题层级切分正文章节
- 独立抽取所有表格（参数表），保留原始行列结构，数值不经任何改写
- PDF优先使用文档自带书签(TOC)做大纲；没有书签时按页降级，并显式标记 `needs_llm_segmentation: true`，提示下游需要用LLM做语义分段

**不做的事**（这些属于阶段一之后的语义抽取层，交给Claude Code Skills完成）：
- 不生成术语表（glossary）
- 不生成事实卡片（facts）
- 不判断竞品差异点、使用场景
- 不做知识缺口探测

这样分层的原因：确定性解析用代码做，保证数字、单位、术语原文100%准确；
语义理解才交给LLM，且LLM看到的是这一步已经清洗、分类好的干净输入，减少幻觉概率。

## 目录结构

```
doc-ingest/
├── Dockerfile
├── requirements.txt
├── docker-compose.snippet.yml   # 合并进你现有compose文件
├── doc_ingest_service.py        # 主入口（CLI + Redis worker两种模式）
├── outline.py                   # 多文件大纲汇总
├── parsers/
│   ├── docx_parser.py
│   └── pdf_parser.py
└── README.md
```

## 客户目录约定

```
clients/{client_name}/
├── raw_docs/          # 客户原始说明书，放.docx/.pdf进去
└── knowledge/          # 本服务自动生成，无需手动创建
    ├── document_outline.json
    ├── ingest_summary.json
    └── chunks/
        ├── parameters.json      # 表格，代码解析结果
        └── text_sections.json   # 文本章节，待下一步LLM语义抽取
```

## 用法一：本地/容器内直接跑（CLI模式，先用这个测试）

```bash
pip install -r requirements.txt
python doc_ingest_service.py --mode cli --client-dir clients/acme
```

## 用法二：Docker

```bash
docker build -t doc-ingest ./doc-ingest
docker run --rm -v $(pwd)/clients:/data/clients doc-ingest \
  --mode cli --client-dir /data/clients/acme
```

## 用法三：接入现有Orchestrator（Redis worker模式）

1. 把 `docker-compose.snippet.yml` 内容合并进你现有的 `docker-compose.yml`
2. 启动：`docker compose up -d doc-ingest-worker`
3. 投递任务：
   ```bash
   redis-cli RPUSH doc_ingest:tasks '{"client_dir": "/data/clients/acme"}'
   ```
4. Orchestrator侧消费结果：
   ```bash
   redis-cli BLPOP doc_ingest:results 0
   ```
   返回JSON包含处理摘要（成功/失败文件数、章节数、表格数、
   是否有章节需要LLM二次分段等），可据此决定下一步是否触发
   Claude Code的语义抽取skill。

## 下一步（阶段一后半段，不在本骨架范围内）

`chunks/text_sections.json` 产出后，接下来应该用Claude Code Skill读取它，
分别跑术语表抽取、FAQ结构化、场景识别、竞品差异点识别（后者需要严格的
"无原文支撑就标记gap，不允许生成"规则），最终产出 `glossary.json` /
`facts.json` / `gaps.md`。

## 已支持格式

`.docx` `.pdf` `.xlsx` `.pptx`

- **xlsx**：每个sheet视为一张独立表格，自动填充合并单元格的值（避免下游读到大片None）；
  空sheet自动跳过
- **pptx**：每页视为一个section（标题+正文+演讲者备注），页内表格独立抽取；
  PPT没有天然的多级标题结构，所有section统一level=1，不强行伪造层级

## 已知限制（骨架阶段，后续可扩展）

- 暂不支持扫描版PDF（无文字层），需要接入OCR预处理成可提取文字的PDF/文本
  （参考：PaddleOCR PP-OCRv6适合印刷体扫描件且可纯CPU跑，PaddleOCR-VL或MinerU
  适合复杂版式/表格/公式场景，需要GPU）
- 表格抽取对特别复杂的合并单元格场景（如xlsx跨行跨列同时合并）可能不完美，
  建议对`likely_header_row`做人工抽检
- xlsx的合并单元格广播填充(`fill_merged=True`)是默认行为，如果客户的sheet
  不是"合并表头"这种典型财务/参数表风格，可以在调用`parse_xlsx`时传
  `fill_merged=False`关闭

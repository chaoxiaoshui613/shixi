# doc2geo MCP Server (Docker)

单容器同时提供 MCP 服务和知识图谱可视化：
- **MCP 服务** (端口 8500)：Neo4j Cypher、知识图谱查询、RAG 检索
- **图谱可视化** (端口 8501)：D3.js 交互式知识图谱浏览器

## 文件结构

```
/home/wuchao/docker-build/
├── server.py             # MCP 服务主程序 (11 个工具)
├── visualization.py      # 知识图谱可视化 FastAPI 后端
├── kg_viewer.html        # D3.js 图谱前端页面
├── start.sh              # 容器启动脚本 (同时启动两个服务)
├── Dockerfile            # Docker 镜像构建文件
├── docker-compose.yml    # Docker Compose 编排
├── requirements.txt      # Python 依赖清单
├── wheels/               # 预下载的 wheel 包
└── README.md             # 本文件
```

## 服务端口

| 服务 | 端口 | 访问方式 |
|------|------|----------|
| MCP (Streamable HTTP) | 8500 | MCP 客户端连接 `http://192.168.77.187:8500/mcp` |
| 图谱可视化 | 8501 | 浏览器打开 `http://192.168.77.187:8501` |

## MCP 工具列表

| 工具 | 说明 |
|------|------|
| `get_schema()` | 获取数据库 schema |
| `read_cypher(query, params)` | 执行只读 Cypher 查询 |
| `write_cypher(query, params)` | 执行写入 Cypher 查询 |
| `list_clients()` | 列出所有客户知识图谱 |
| `get_client_summary(client_id)` | 客户知识图谱统计概览 |
| `query_kg(client_id, keywords, ...)` | 按关键词查询知识图谱 |
| `search_rag(client_id, query, ...)` | RAG 向量检索 (BGE + Milvus，返回 chunk id) |
| `insert_rag(client_id, chunks)` | 批量插入 RAG chunk (自动建库 + upsert 去重) |
| `delete_rag(client_id, ...)` | 删除 RAG 数据 (按 id/来源/关键词/表达式) |
| `export_rag(client_id, ...)` | 导出 RAG 全部 chunk (含 id、text、entities) |
| `count_rag(client_id)` | RAG 条数统计 + source_file 分布 |

> `search_crawl` 和 `list_crawl` 已注释，需要时取消 `@mcp.tool()` 装饰器注释。

## 可视化功能 (端口 8501)

浏览器打开 `http://192.168.77.187:8501` 即可使用：
- 客户切换下拉框
- 实体搜索 (按名称、类型、observations)
- D3.js 力导向图渲染，支持缩放、拖拽
- 节点点击查看详情 (observations、出入边)
- 按类型筛选 + Depth 1/2 邻域展开

## 依赖服务

| 服务 | 地址 | 用途 |
|------|------|------|
| Neo4j | `bolt://192.168.77.187:7687` | 知识图谱存储 |
| Milvus | `192.168.77.187:19530` | 向量检索 (RAG) |
| BGE 模型 | 宿主机挂载 `/home/wuchao/models--BAAI--bge-base-zh` | 768 维中文 Embedding |

## 环境变量

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `DOC2GEO_NEO4J_URI` | `bolt://192.168.77.187:7687` | Neo4j 地址 |
| `DOC2GEO_NEO4J_USER` | `neo4j` | Neo4j 用户名 |
| `DOC2GEO_NEO4J_PASSWORD` | — | Neo4j 密码 |
| `NEO4J_READ_ONLY` | `false` | 设为 `true` 禁止 Neo4j 写操作 |
| `DOC2GEO_MILVUS_HOST` | `192.168.77.187` | Milvus 地址 |
| `DOC2GEO_MILVUS_PORT` | `19530` | Milvus 端口 |
| `HF_HUB_OFFLINE` | `1` | 禁止 HuggingFace 在线下载 |
| `TRANSFORMERS_OFFLINE` | `1` | 禁止 Transformers 在线下载 |

---

## 部署

### 1. 准备 wheel 包 (首次)

在有网环境下载所有 wheel 到 `wheels/` 目录：

```bash
mkdir -p wheels
pip download torch --index-url https://download.pytorch.org/whl/cpu -d wheels
pip download -r requirements.txt -d wheels --extra-index-url https://download.pytorch.org/whl/cpu
```

将 `wheels/` 目录上传到服务器 `/home/wuchao/docker-build/wheels/`。

> 如果 `requirements.txt` 有变更，重新执行上述 `pip download` 命令即可。

### 2. 构建镜像

```bash
cd /home/wuchao/docker-build
docker build -t neo4j-rag-mcp:latest .
```

### 3. 启动容器

**docker run:**

```bash
docker stop geo-neo4j-rag-mcp 2>/dev/null
docker rm geo-neo4j-rag-mcp 2>/dev/null

docker run -d -p 8500:8500 -p 8501:8501 --name geo-neo4j-rag-mcp \
  -v /home/wuchao/models--BAAI--bge-base-zh:/home/wuchao/models--BAAI--bge-base-zh:ro \
  neo4j-rag-mcp:latest
```

**docker compose:**

```bash
docker compose up -d --build
```

### 4. 代码更新后重新构建

```bash
cd /home/wuchao/docker-build

docker stop geo-neo4j-rag-mcp
docker rm geo-neo4j-rag-mcp

docker build --no-cache -t neo4j-rag-mcp:latest .

docker run -d -p 8500:8500 -p 8501:8501 --name geo-neo4j-rag-mcp \
  -v /home/wuchao/models--BAAI--bge-base-zh:/home/wuchao/models--BAAI--bge-base-zh:ro \
  neo4j-rag-mcp:latest
```

或用 compose:
```bash
docker compose down
docker compose build --no-cache
docker compose up -d
```

### 5. 查看日志

```bash
docker logs -f geo-neo4j-rag-mcp
```

正常启动应看到：
```
=== Starting Knowledge Graph Visualization Server (port 8501) ===
Knowledge Graph Viewer starting at http://localhost:8501
  Neo4j: bolt://192.168.77.187:7687
=== Starting MCP Server (port 8500) ===
Combined MCP Server 启动中...
预加载 BGE Embedding 模型...
模型加载完成，维度: 768
预加载 Milvus 连接...
预加载完成，开始接收 MCP 请求
```

---

## MCP 客户端配置

### Codex CLI / 支持 Streamable HTTP 的客户端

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

### 旧版 SSE 客户端（已弃用，不推荐）

```json
{
  "mcpServers": {
    "doc2geo": {
      "url": "http://192.168.77.187:8500/sse",
      "disabled": false
    }
  }
}
```

> 配置后重启客户端，确认能调用 `get_schema`、`search_rag` 等 11 个工具。

---

## 所有服务访问地址

| 服务 | URL |
|------|-----|
| MCP 客户端 | `http://192.168.77.187:8500/mcp` (Streamable HTTP) |
| 图谱可视化 | `http://192.168.77.187:8501` |
| Neo4j Browser | `http://192.168.77.187:7474` |
| Attu (Milvus) | `http://192.168.77.187:9092` |

---

## 架构说明

```
              ┌──────────────────────────────────────────┐
              │        geo-neo4j-rag-mcp 容器             │
              │        (python:3.14-slim)                 │
              │                                          │
  MCP Client ─┤──► HTTP :8500 ──► server.py (FastMCP)    │
              │                                          │
  浏览器 ──────┤──► HTTP :8501 ──► visualization.py      │
              │                    (FastAPI + D3.js)     │
              │                                          │
              └───────────┬──────────┬───────────────────┘
                          │          │
                    ┌─────┘          └──────┐
                    ▼                       ▼
              ┌──────────┐          ┌──────────────┐
              │  Neo4j   │          │   Milvus     │
              │  :7687   │          │   :19530     │
              └──────────┘          └──────────────┘
```

## 关键设计

- **启动预加载 BGE 模型**: 避免 `search_rag` 首次调用耗时 80 秒超时
- **离线 wheel 安装**: 服务器内网无法访问 PyPI，所有依赖预下载到 `wheels/`
- **HuggingFace 离线模式**: 防止模型路径缺失时尝试在线下载阻塞
- **双服务单容器**: `start.sh` 同时启动 MCP 和可视化，共享 Neo4j 配置
- **RAG 全生命周期管理**: search/insert/delete/export/count 五个工具闭环，insert 支持批量+upsert 去重+自动建库

## 故障排查

| 现象 | 原因 | 解决方案 |
|------|------|----------|
| `search_rag` 超时 | BGE 模型未挂载 | 确认 `-v` 挂载 + 启动日志有"预加载完成" |
| 可视化页面空白 | visualization.py 未启动 | `docker logs` 检查 8501 服务 |
| pip install 失败 | wheels 包不完整 | 重新执行 `pip download -r requirements.txt` |
| Milvus 连接失败 | Milvus 未启动 | `telnet 192.168.77.187 19530` |
| Neo4j 认证失败 | 密码错误 | 检查 `DOC2GEO_NEO4J_PASSWORD` |

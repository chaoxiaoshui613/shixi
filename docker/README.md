# doc2geo Docker 服务

将 5 个服务封装为 Docker 容器，在服务器上一键部署。

## 目录结构

```
docker/
├── neo4j-mcp/          # 官方 Neo4j MCP — Cypher 查询
│   ├── Dockerfile
│   └── requirements.txt
├── doc2geo-mcp/        # doc2geo MCP — RAG 向量检索 + 知识图谱关键词查询
│   ├── Dockerfile
│   └── requirements.txt
├── crawl-mcp/          # 爬取数据 MCP — 混合检索（向量 + BM25）
│   ├── Dockerfile
│   └── requirements.txt
├── visualization/      # 知识图谱可视化 — FastAPI Web 界面
│   ├── Dockerfile
│   └── requirements.txt
├── attu/               # Attu — Milvus 可视化管理（使用官方镜像）
│   └── README.md
├── docker-compose.yml  # 统一编排
├── .env.example        # 环境变量示例
└── README.md           # 本文件
```

## 服务端口

| 服务 | 端口 | 传输 | 端点 |
|------|------|------|------|
| Neo4j MCP | 8234 | HTTP | `http://192.168.77.187:8234/mcp` |
| doc2geo MCP | 8244 | SSE | `http://192.168.77.187:8244/sse` |
| Crawl MCP | 8266 | SSE | `http://192.168.77.187:8266/sse` |
| Visualization | 8222 | HTTP | `http://192.168.77.187:8222` |
| Attu | 8250 | HTTP | `http://192.168.77.187:8250` |

## 前置条件

服务器上需已运行：
- **Neo4j** — `192.168.77.187:7687` (Bolt)
- **Milvus** — `192.168.77.187:19530`
- **BGE 嵌入模型** — `/home/wuchao/models--BAAI--bge-base-zh` (doc2geo-mcp 和 crawl-mcp 使用)

## 快速开始

### 1. 配置环境变量

```bash
cp docker/.env.example docker/.env
# 编辑 docker/.env 设置密码和 client_id
vi docker/.env
```

### 2. 构建并启动

```bash
# 在项目根目录 e:\work\doc2geo (或服务器 /home/wuchao/doc2geo) 下执行
docker compose -f docker/docker-compose.yml build
docker compose -f docker/docker-compose.yml up -d
```

### 3. 查看日志

```bash
docker compose -f docker/docker-compose.yml logs -f
# 单个服务
docker compose -f docker/docker-compose.yml logs -f doc2geo-mcp
```

### 4. 停止

```bash
docker compose -f docker/docker-compose.yml down
```

## 镜像优化说明

| 优化点 | 说明 |
|--------|------|
| `python:3.12-slim` 基础镜像 | 比 full 镜像小 ~800MB |
| CPU-only torch | 避免 GPU wheel (~2GB→~200MB)，通过 `--index-url https://download.pytorch.org/whl/cpu` |
| 最小依赖 | 每个容器只安装该服务所需的包 |
| 模型挂载 | BGE 模型从宿主机只读挂载，不打包进镜像 |
| .dockerignore | 排除 clients/、knowledge/、__pycache__ 等 |

## 单独构建/运行某个服务

```bash
# 只构建 doc2geo-mcp
docker compose -f docker/docker-compose.yml build doc2geo-mcp
docker compose -f docker/docker-compose.yml up -d doc2geo-mcp

# 单独构建 crawl-mcp
docker compose -f docker/docker-compose.yml up -d crawl-mcp
```

## 修改配置

### 更换 Neo4j / Milvus 地址

编辑 `docker-compose.yml` 中对应服务的 `environment` 段，修改 IP/端口。

### 更换嵌入模型路径

修改 `docker-compose.yml` 中 `volumes` 挂载路径和 `DOC2GEO_EMBEDDING_MODEL` 环境变量。

### 更换可视化 client_id

编辑 `docker/.env` 中的 `CLIENT_ID`。

## 已知限制

- `network_mode: host` 要求 Docker 和 Neo4j/Milvus 在同一台机器上运行
- 如果 Neo4j/Milvus 在其他机器上，改为 bridge 网络并将 IP 替换为实际地址
- Attu 使用 `zilliztech/attu:latest` 官方镜像，需要联网拉取

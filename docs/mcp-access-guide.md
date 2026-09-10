# doc2geo MCP 配置与服务访问指南

## 快速访问地址一览

| 服务 | 地址 | 账号 | 密码 | 说明 |
|------|------|------|------|------|
| Neo4j Browser | http://192.168.77.187:7474 | neo4j | zhangxun123 | Neo4j Web 控制台 |
| Neo4j Bolt | bolt://192.168.77.187:7687 | neo4j | zhangxun123 | 程序连接协议 |
| Milvus (Attu) | http://192.168.77.187:8250 | — | — | Milvus 管理界面 |
| Milvus gRPC | 192.168.77.187:19530 | — | — | 程序连接端口 |
| MinerU API | http://192.168.77.187:8001 | — | — | MinerU 3.4.5 文档解析 |
| MinerU Swagger | http://192.168.77.187:8001/docs | — | — | API 文档 |
| 知识图谱可视化 (Docker) | http://192.168.77.187:8501 | — | — | D3.js 交互式浏览器 |
| MCP (Docker) | http://192.168.77.187:8500/mcp | — | — | Streamable HTTP |

---

## MCP 服务配置

### 三种部署模式

| 模式 | 启动方式 | 端口 | 传输协议 | 工具数 |
|------|---------|------|---------|-------|
| Docker 部署（推荐） | `docker compose up -d` | 8500 | Streamable HTTP | 11 |
| 合并 MCP | `python combined_mcp/server.py` | 8210 | SSE | 9 |
| 独立 MCP | `python mcp_server/server.py` | 8244 | SSE / stdio | 4 |

### Docker MCP 工具列表（11 个）

| 工具名 | 功能 | 数据源 |
|--------|------|--------|
| `get_schema` | 获取知识图谱 Schema | Neo4j |
| `read_cypher` | 执行 Cypher 查询（只读） | Neo4j |
| `write_cypher` | 执行 Cypher 写入 | Neo4j |
| `list_clients` | 列出所有客户 | Neo4j |
| `get_client_summary` | 客户知识图谱摘要 | Neo4j |
| `query_kg` | 知识图谱语义查询 | Neo4j + LLM |
| `search_rag` | RAG 向量检索 | Milvus |
| `insert_rag` | 插入 RAG 文档 | Milvus |
| `delete_rag` | 删除 RAG 集合 | Milvus |
| `export_rag` | 导出 RAG 数据 | Milvus |
| `count_rag` | 统计 RAG 文档数 | Milvus |

### 客户端配置 — Codex CLI (Streamable HTTP)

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

### 所有 MCP 服务端点

| 服务 | 端口 | 传输 | 端点 URL |
|------|------|------|---------|
| Docker 合并 MCP | 8500 | Streamable HTTP | http://192.168.77.187:8500/mcp |

---

## Neo4j 图数据库

### 连接信息

| 项目 | 值 |
|------|-----|
| Web 浏览器 | http://192.168.77.187:7474 |
| Bolt 协议 | bolt://192.168.77.187:7687 |
| 用户名 | neo4j |
| 密码 | zhangxun123 |
| 数据库 | neo4j（默认） |
| 只读模式 | 否（可读写） |

### 环境变量配置

```bash
# .env 文件
DOC2GEO_IMPORT_NEO4J=true
DOC2GEO_NEO4J_URI=bolt://192.168.77.187:7687
DOC2GEO_NEO4J_USER=neo4j
DOC2GEO_NEO4J_PASSWORD=zhangxun123
```

### Docker Compose 中的配置

```yaml
# docker-build/docker-compose.yml
environment:
  DOC2GEO_NEO4J_URI: bolt://192.168.77.187:7687
  DOC2GEO_NEO4J_USER: neo4j
  DOC2GEO_NEO4J_PASSWORD: zhangxun123
```

> **客户隔离**：Neo4j 通过 `client_id` 属性实现客户隔离，导入时只导入当前客户的数据，不会删除其他客户节点。

---

## Milvus 向量数据库 (RAG)

### 连接信息

| 项目 | 值 |
|------|-----|
| 管理界面 (Attu) | http://192.168.77.187:8250 |
| gRPC 端口 | 192.168.77.187:19530 |
| 用户名 | 无（默认无认证） |
| 密码 | 无 |
| 嵌入模型 | BAAI/bge-base-zh（768 维） |
| 集合命名 | {client_id}_rag |

### 环境变量配置

```bash
# .env 文件
DOC2GEO_MILVUS_HOST=192.168.77.187
DOC2GEO_MILVUS_PORT=19530
DOC2GEO_EMBEDDING_MODEL=C:\Users\galaxyleap\.cache\huggingface\hub\models--BAAI--bge-base-zh\snapshots\0e5f83d4895db7955e4cb9ed37ab73f7ded339b6
DOC2GEO_RAG_REBUILD=false
```

### Docker Compose 中的配置

```yaml
# docker-build/docker-compose.yml
environment:
  DOC2GEO_MILVUS_HOST: 192.168.77.187
  DOC2GEO_MILVUS_PORT: "19530"
```

### 嵌入模型路径（平台差异）

| 平台 | 模型路径 |
|------|---------|
| Windows | `C:\Users\galaxyleap\.cache\huggingface\hub\models--BAAI--bge-base-zh\snapshots\...` |
| Linux (Docker) | `/home/wuchao/models--BAAI--bge-base-zh/snapshots/...` |

> **Docker 挂载**：Docker 部署时需要将宿主机的 BGE 模型目录挂载到容器内：
> ```yaml
> volumes:
>   - /home/wuchao/models--BAAI--bge-base-zh:/home/wuchao/models--BAAI--bge-base-zh:ro
> ```

---

## 知识图谱可视化

### Docker 部署可视化（端口 8501）

| 项目 | 值 |
|------|-----|
| 访问地址 | http://192.168.77.187:8501 |
| 后端 | FastAPI (`visualization.py`) |
| 前端 | D3.js (`kg_viewer.html`) |
| 数据源 | Neo4j（直连） |

---

## MinerU 文档解析服务

### 连接信息

| 项目 | 值 |
|------|-----|
| API 入口 | http://192.168.77.187:8001/file_parse |
| 健康检查 | GET http://192.168.77.187:8001/health |
| Swagger 文档 | http://192.168.77.187:8001/docs |
| 直连副本 0 (GPU0) | http://192.168.77.187:8003 |
| 直连副本 1 (GPU1) | http://192.168.77.187:8004 |
| 版本 | MinerU 3.4.5 |
| 硬件 | 双 GTX 1070 Ti（8GB × 2） |
| 并发能力 | 4 路（2/副本 × 2 副本，nginx 自动均衡） |

> 10.0.0.15（VPN 内网）与 192.168.77.187（局域网）是同一台机器 svr187。

### 环境变量配置

```bash
# .env 文件
DOC2GEO_USE_MINERU=required
DOC2GEO_MINERU_BACKEND=pipeline
DOC2GEO_MINERU_API_URL=http://192.168.77.187:8001
DOC2GEO_MINERU_METHOD=auto
DOC2GEO_MINERU_TABLE=true
DOC2GEO_MINERU_FORMULA=false
DOC2GEO_MINERU_REBUILD=true
DOC2GEO_MINERU_TIMEOUT=1800
DOC2GEO_MINERU_RETRIES=3
DOC2GEO_MINERU_RETRY_DELAY=45
```

### 重试策略

| HTTP 状态码 | 含义 | 处理方式 |
|-------------|------|---------|
| 200 | 成功 | — |
| 400 | 参数/文件类型错误 | 不重试，检查请求 |
| 422 | 缺少必填字段 | 不重试 |
| 409 | 任务执行失败（OOM 等） | 退避重试：45s × 3 次 |
| 502/503/504 | 服务重启/过载 | 退避重试：45s × 3 次 |

### 大文档处理建议

| 文档规模 | 策略 |
|----------|------|
| ≤ 50 页 | 直接整本提交 |
| > 50 页 | 客户端切片，每 20-50 页一个请求 |
| 公式密集 | ≤ 20 页/请求 |



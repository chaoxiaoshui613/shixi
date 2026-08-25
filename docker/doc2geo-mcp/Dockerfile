FROM python:3.12-slim

LABEL description="doc2geo MCP — RAG vector search + knowledge graph keyword query"

WORKDIR /app

# Install CPU-only torch first to avoid pulling GPU wheels
RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu

COPY docker/doc2geo-mcp/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY mcp_server/ ./mcp_server/

ENV DOC2GEO_NEO4J_URI=bolt://192.168.77.187:7687 \
    DOC2GEO_NEO4J_USER=neo4j \
    DOC2GEO_NEO4J_PASSWORD=zhangxun123 \
    DOC2GEO_MILVUS_HOST=192.168.77.187 \
    DOC2GEO_MILVUS_PORT=19530 \
    DOC2GEO_EMBEDDING_MODEL=/models/bge-base-zh/snapshots/0e5f83d4895db7955e4cb9ed37ab73f7ded339b6

EXPOSE 8244

CMD ["python", "mcp_server/server.py", "--transport", "sse", "--port", "8244", "--host", "0.0.0.0"]

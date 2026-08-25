FROM python:3.12-slim

LABEL description="Neo4j MCP Server (official) — Cypher query endpoint"

WORKDIR /app

COPY docker/neo4j-mcp/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

ENV NEO4J_TRANSPORT_MODE=http \
    NEO4J_MCP_HTTP_HOST=0.0.0.0 \
    NEO4J_MCP_HTTP_PORT=8234 \
    NEO4J_URI=bolt://192.168.77.187:7687 \
    NEO4J_USER=neo4j \
    NEO4J_PASSWORD=zhangxun123

EXPOSE 8234

# shell form so $NEO4J_URI is expanded at runtime
CMD python -m neo4j_mcp_server --neo4j-uri "$NEO4J_URI"

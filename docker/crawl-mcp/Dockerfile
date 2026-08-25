FROM python:3.12-slim

LABEL description="Crawl data MCP — hybrid retrieval (vector + BM25) for AI model crawl data"

WORKDIR /app

RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu

COPY docker/crawl-mcp/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY crawl_mcp_server.py .

ENV DOC2GEO_MILVUS_HOST=192.168.77.187 \
    DOC2GEO_MILVUS_PORT=19530 \
    DOC2GEO_EMBEDDING_MODEL=/models/bge-base-zh/snapshots/0e5f83d4895db7955e4cb9ed37ab73f7ded339b6

EXPOSE 8266

CMD ["python", "crawl_mcp_server.py", "--transport", "sse", "--port", "8266", "--host", "0.0.0.0"]

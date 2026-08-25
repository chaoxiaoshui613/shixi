FROM python:3.12-slim

LABEL description="Knowledge Graph Visualization — FastAPI web viewer with Neo4j"

WORKDIR /app

COPY docker/visualization/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy only the files visualization.py needs:
#   ingest/__init__.py        (empty)
#   ingest/pipeline.py        (load_dotenv, stdlib-only)
#   ingest/kg_construction/   (visualization.py + kg_viewer.html)
COPY ingest/__init__.py ./ingest/__init__.py
COPY ingest/pipeline.py ./ingest/pipeline.py
COPY ingest/kg_construction/__init__.py ./ingest/kg_construction/__init__.py
COPY ingest/kg_construction/visualization.py ./ingest/kg_construction/visualization.py
COPY ingest/kg_construction/kg_viewer.html ./ingest/kg_construction/kg_viewer.html

ENV DOC2GEO_NEO4J_URI=bolt://192.168.77.187:7687 \
    DOC2GEO_NEO4J_USER=neo4j \
    DOC2GEO_NEO4J_PASSWORD=zhangxun123

EXPOSE 8222

CMD ["python", "-m", "ingest.kg_construction.visualization", "--host", "0.0.0.0", "--port", "8222"]

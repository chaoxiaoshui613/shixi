#!/bin/bash
set -e

echo "=== Starting Knowledge Graph Visualization Server (port 8501) ==="
python visualization.py --host 0.0.0.0 --port 8501 &

echo "=== Starting MCP Server (port 8500) ==="
exec python server.py --transport http --port 8500 --host 0.0.0.0

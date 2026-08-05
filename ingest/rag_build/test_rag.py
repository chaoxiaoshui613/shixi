"""Interactive Milvus RAG test tool for one client collection."""
from __future__ import annotations

import argparse
import os
from pathlib import Path

from ingest.pipeline import load_dotenv


def main() -> None:
    parser = argparse.ArgumentParser(description="Interactive test for one client's Milvus RAG collection")
    parser.add_argument("--env-file", default=".env", help="Pipeline .env path")
    parser.add_argument("--client-dir", default=None, help="Client directory, e.g. clients/songliang")
    parser.add_argument("--collection", default=None, help="Milvus collection (default: {client}_rag)")
    parser.add_argument("--milvus-host", default=None)
    parser.add_argument("--milvus-port", default=None)
    parser.add_argument("--embedding-model", default=None, help="Local model path or Hugging Face model name")
    args = parser.parse_args()

    load_dotenv(Path(args.env_file).resolve())
    client_dir = args.client_dir or os.environ.get("DOC2GEO_CLIENT_DIR")
    if not client_dir:
        raise ValueError("set DOC2GEO_CLIENT_DIR in .env or pass --client-dir")

    client_path = Path(client_dir)
    collection = args.collection or os.environ.get("DOC2GEO_MILVUS_COLLECTION") or f"{client_path.name}_rag"
    host = args.milvus_host or os.environ.get("DOC2GEO_MILVUS_HOST", "192.168.77.187")
    port = args.milvus_port or os.environ.get("DOC2GEO_MILVUS_PORT", "19530")
    embedding_model = args.embedding_model or os.environ.get("DOC2GEO_EMBEDDING_MODEL")

    print("=" * 60)
    print("RAG interactive test")
    print("=" * 60)
    print(f"Client: {client_path.name}")
    print(f"Milvus: {host}:{port}")
    print(f"Collection: {collection}")

    from pymilvus import connections
    from ingest.rag_build.build_rag import RAGBuilder

    builder = RAGBuilder(
        str(client_path),
        milvus_host=host,
        milvus_port=port,
        collection_name=collection,
        embedding_model=embedding_model,
    )
    builder.load_model()

    print(f"\nConnecting to Milvus: {host}:{port}")
    connections.connect(host=host, port=port)
    print("Connected. Type 'quit' to exit.\n")

    while True:
        try:
            query = input("Question: ").strip()
            if query.lower() in {"quit", "exit", "q"}:
                break
            if query:
                builder.test_search(query)
                print("-" * 60)
        except KeyboardInterrupt:
            break
        except Exception as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()

"""
构建 Chroma 向量数据库，索引公司材料中提取的事实。

数据来源: clients/baishan/knowledge/chunks/facts/*.fact.response.json
    每个 JSON 文件包含从一份公司材料中提取的事实边（subject-predicate-object triples），
    每条边都有 context 字段（中文原文证据）。

用法:
-----
# 使用默认路径和数据目录
python ingest/kg_construction/build_chroma.py --neo4j-password zhangxun123

# 自定义路径
python ingest/kg_construction/build_chroma.py --facts-dir clients/baishan/knowledge/chunks/facts --chroma-dir clients/baishan/knowledge/chroma_db

# 重建（清空已有数据）
python ingest/kg_construction/build_chroma.py --rebuild
"""
from __future__ import annotations

import json
import argparse
from pathlib import Path
from typing import Optional

# 项目根目录（ingest/kg_construction/ 的上一级的上一级的上一级）
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

try:
    import chromadb
    from chromadb.config import Settings
except ImportError:
    print("请先安装 chromadb: pip install chromadb")
    raise


DEFAULT_FACTS_DIR = str(PROJECT_ROOT / "clients" / "baishan" / "knowledge" / "chunks" / "facts")
DEFAULT_CHROMA_DIR = str(PROJECT_ROOT / "clients" / "baishan" / "knowledge" / "chroma_db")
DEFAULT_EMBEDDING_MODEL = "BAAI/bge-base-zh"


def get_embedding_function(model_name: str = DEFAULT_EMBEDDING_MODEL):
    """创建基于 sentence-transformers 的 Chroma embedding function."""
    from sentence_transformers import SentenceTransformer

    _model = SentenceTransformer(model_name)

    class BGEEmbeddingFunction:
        def __call__(self, input: list[str]) -> list[list[float]]:
            embeddings = _model.encode(input, normalize_embeddings=True)
            return embeddings.tolist()

        def embed_query(self, input) -> list[float]:
            embedding = _model.encode(input, normalize_embeddings=True)
            return embedding.tolist()

        def embed_documents(self, input) -> list[list[float]]:
            embeddings = _model.encode(input, normalize_embeddings=True)
            return embeddings.tolist()

        def name(self) -> str:
            return model_name

    return BGEEmbeddingFunction()


def load_fact_edges(facts_dir: str) -> list[dict]:
    """加载所有 .fact.response.json 文件中的事实边."""
    base = Path(facts_dir)
    if not base.exists():
        raise FileNotFoundError(f"数据目录不存在: {facts_dir}")

    all_edges = []
    json_files = sorted(base.glob("*.fact.response.json"))
    if not json_files:
        raise FileNotFoundError(f"未找到任何 .fact.response.json 文件: {facts_dir}")

    print(f"发现 {len(json_files)} 个 JSON 文件")

    for fpath in json_files:
        source_file = fpath.stem.replace(".fact.response", "").replace("_", " ")
        with open(fpath, "r", encoding="utf-8") as f:
            data = json.load(f)

        edges = data.get("edges", data.get("facts", []))
        for edge in edges:
            edge["_source_file"] = source_file
            all_edges.append(edge)

    print(f"共加载 {len(all_edges)} 条事实边")
    return all_edges


def build_documents(edges: list[dict]) -> tuple[list[str], list[dict], list[str]]:
    """将事实边转换为 Chroma 文档格式.

    每条边生成一个文档:
        - 文本 = 格式化的三元组 + 原文证据
        - 元数据 = source, relation, target, confidence, source_file, category
        - ID = edge['id']
    """
    documents = []
    metadatas = []
    ids = []
    seen_ids = set()

    for edge in edges:
        eid = edge.get("id", "")
        if not eid or eid in seen_ids:
            continue

        source = edge.get("source", "unknown")
        relation = edge.get("relation", "related")
        target = edge.get("target", "unknown")
        context = edge.get("context", "")

        # 构建文档文本：三元组 + 原文证据
        text = f"[{source}] --[{relation}]--> [{target}]"
        if context:
            text += f"\n原文证据: {context}"

        documents.append(text)
        metadatas.append({
            "source": source,
            "relation": relation,
            "target": target,
            "confidence": edge.get("confidence", "medium"),
            "source_file": edge.get("_source_file", ""),
            "category": edge.get("category", ""),
        })
        ids.append(eid)
        seen_ids.add(eid)

    if len(seen_ids) < len(edges):
        print(f"  去重: {len(edges)} 条边 -> {len(seen_ids)} 条唯一边（跳过 {len(edges) - len(seen_ids)} 条重复）")

    return documents, metadatas, ids


def build_chroma_db(
    facts_dir: str,
    chroma_dir: str,
    collection_name: str = "baishan_facts",
    embedding_model: str = DEFAULT_EMBEDDING_MODEL,
    rebuild: bool = False,
    batch_size: int = 500,
) -> None:
    """构建 Chroma 向量数据库."""
    # 加载数据
    edges = load_fact_edges(facts_dir)
    documents, metadatas, ids = build_documents(edges)

    # 创建 Chroma 客户端（持久化存储）
    chroma_path = Path(chroma_dir)
    chroma_path.mkdir(parents=True, exist_ok=True)

    client = chromadb.PersistentClient(path=str(chroma_path))

    # 如果重建，先删除已有 collection
    if rebuild:
        try:
            client.delete_collection(collection_name)
            print(f"已删除已有 collection: {collection_name}")
        except Exception:
            pass

    # 创建 embedding function
    print(f"加载 embedding 模型: {embedding_model}")
    embed_fn = get_embedding_function(embedding_model)

    # 获取或创建 collection
    collection = client.get_or_create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"},
        embedding_function=embed_fn,
    )

    existing_count = collection.count()
    if existing_count > 0 and not rebuild:
        print(f"Collection 已有 {existing_count} 条数据，跳过（使用 --rebuild 强制重建）")
        return

    # 分批插入
    total = len(documents)
    for i in range(0, total, batch_size):
        end = min(i + batch_size, total)
        collection.add(
            documents=documents[i:end],
            metadatas=metadatas[i:end],
            ids=ids[i:end],
        )
        print(f"  已插入 {end}/{total} 条")

    print(f"\n向量数据库构建完成!")
    print(f"   Collection: {collection_name}")
    print(f"   Embedding 模型: {embedding_model}")
    print(f"   文档数: {collection.count()}")
    print(f"   存储路径: {chroma_path}")


def main():
    parser = argparse.ArgumentParser(description="构建 Chroma 向量数据库")
    parser.add_argument("--facts-dir", default=DEFAULT_FACTS_DIR, help="事实 JSON 文件目录")
    parser.add_argument("--chroma-dir", default=DEFAULT_CHROMA_DIR, help="Chroma 数据库存储目录")
    parser.add_argument("--collection", default="baishan_facts", help="Collection 名称")
    parser.add_argument("--embedding-model", default=DEFAULT_EMBEDDING_MODEL, help=f"Embedding 模型 (默认: {DEFAULT_EMBEDDING_MODEL})")
    parser.add_argument("--rebuild", action="store_true", help="重建数据库（清空已有数据）")
    parser.add_argument("--batch-size", type=int, default=500, help="批量插入大小")
    args = parser.parse_args()

    build_chroma_db(
        facts_dir=args.facts_dir,
        chroma_dir=args.chroma_dir,
        collection_name=args.collection,
        embedding_model=args.embedding_model,
        rebuild=args.rebuild,
        batch_size=args.batch_size,
    )


if __name__ == "__main__":
    main()
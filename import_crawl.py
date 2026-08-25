#!/usr/bin/env python
"""爬取数据导入 Milvus 向量数据库。

目录结构:
  {base_dir}/{company}/{date}/{model}/{query_id}/{hash}__std_{n}.md

每个 .md 文件是 JSON，包含 slice_text、fact_owner、fact_type 等字段。
导入到 Milvus collection: {company}_crawl

用法:
  python import_crawl.py --base-dir "爬取数据根目录" --company songliang
  python import_crawl.py --base-dir ... --company songliang --rebuild
"""

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

from pymilvus import (
    connections,
    Collection,
    CollectionSchema,
    FieldSchema,
    DataType,
    utility,
)
from sentence_transformers import SentenceTransformer


BGE_QUERY_PREFIX = "为这个句子生成表示以用于检索相关文章："

_WIN_EMBEDDING_MODEL = r"C:\Users\galaxyleap\.cache\huggingface\hub\models--BAAI--bge-base-zh\snapshots\0e5f83d4895db7955e4cb9ed37ab73f7ded339b6"
_LINUX_EMBEDDING_MODEL = r"/home/wuchao/models--BAAI--bge-base-zh/snapshots/0e5f83d4895db7955e4cb9ed37ab73f7ded339b6"

DEFAULT_EMBEDDING_MODEL = os.environ.get(
    "DOC2GEO_EMBEDDING_MODEL",
    _WIN_EMBEDDING_MODEL if sys.platform == "win32" else _LINUX_EMBEDDING_MODEL,
)
DEFAULT_BASE_DIR = r"C:\Users\galaxyleap\Desktop\爬取数据入数据库"
DEFAULT_COMPANY = "songliang"


def load_embedding_model():
    model_name = os.environ.get("DOC2GEO_EMBEDDING_MODEL", DEFAULT_EMBEDDING_MODEL)
    print(f"加载 Embedding 模型: {model_name}")
    model = SentenceTransformer(model_name)
    print(f"模型加载完成，向量维度: {model.get_sentence_embedding_dimension()}")
    return model


def collect_crawl_files(base_dir: str, company: str):
    """遍历目录收集所有爬取切片文件。"""
    company_dir = Path(base_dir) / company
    if not company_dir.exists():
        raise FileNotFoundError(f"公司目录不存在: {company_dir}")

    records = []
    for date_dir in sorted(company_dir.iterdir()):
        if not date_dir.is_dir():
            continue
        date_str = date_dir.name

        for model_dir in sorted(date_dir.iterdir()):
            if not model_dir.is_dir():
                continue
            model_str = model_dir.name

            for query_dir in sorted(model_dir.iterdir()):
                if not query_dir.is_dir():
                    continue
                query_id = query_dir.name

                for md_file in sorted(query_dir.glob("*.md")):
                    try:
                        with open(md_file, "r", encoding="utf-8") as f:
                            data = json.load(f)
                    except (json.JSONDecodeError, UnicodeDecodeError) as e:
                        print(f"  跳过无法解析的文件: {md_file} ({e})")
                        continue

                    slice_text = data.get("slice_text", "").strip()
                    if not slice_text or len(slice_text) < 5:
                        continue

                    records.append({
                        "company": company,
                        "date": date_str,
                        "model": model_str,
                        "query_id": query_id,
                        "slice_text": slice_text,
                        "fact_owner": data.get("fact_owner", ""),
                        "fact_type": data.get("fact_type", ""),
                        "fact_sub_type": data.get("fact_sub_type", "") or "",
                        "sentiment": data.get("sentiment", ""),
                        "evidence_level": data.get("evidence_level", ""),
                        "business_topics": json.dumps(
                            data.get("business_topics", []),
                            ensure_ascii=False,
                        ),
                        "tags": json.dumps(
                            data.get("tags", []),
                            ensure_ascii=False,
                        ),
                        "source_file": md_file.name,
                    })

    return records


def make_id(record: dict) -> str:
    raw = f"{record['company']}\n{record['date']}\n{record['model']}\n{record['query_id']}\n{record['source_file']}\n{record['slice_text']}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:32]


def build_collection(collection_name: str, dim: int, rebuild: bool):
    fields = [
        FieldSchema(name="id", dtype=DataType.VARCHAR, max_length=64, is_primary=True),
        FieldSchema(name="company", dtype=DataType.VARCHAR, max_length=255),
        FieldSchema(name="date", dtype=DataType.VARCHAR, max_length=32),
        FieldSchema(name="model", dtype=DataType.VARCHAR, max_length=64),
        FieldSchema(name="query_id", dtype=DataType.VARCHAR, max_length=64),
        FieldSchema(name="slice_text", dtype=DataType.VARCHAR, max_length=65535),
        FieldSchema(name="fact_owner", dtype=DataType.VARCHAR, max_length=64),
        FieldSchema(name="fact_type", dtype=DataType.VARCHAR, max_length=64),
        FieldSchema(name="fact_sub_type", dtype=DataType.VARCHAR, max_length=64),
        FieldSchema(name="sentiment", dtype=DataType.VARCHAR, max_length=32),
        FieldSchema(name="evidence_level", dtype=DataType.VARCHAR, max_length=32),
        FieldSchema(name="business_topics", dtype=DataType.VARCHAR, max_length=2048),
        FieldSchema(name="tags", dtype=DataType.VARCHAR, max_length=2048),
        FieldSchema(name="source_file", dtype=DataType.VARCHAR, max_length=255),
        FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=dim),
    ]
    schema = CollectionSchema(fields, description=f"爬取数据: {collection_name}")
    collection = Collection(collection_name, schema)

    index_params = {
        "metric_type": "COSINE",
        "index_type": "IVF_FLAT",
        "params": {"nlist": 128},
    }
    collection.create_index("embedding", index_params)
    print(f"Collection 创建成功: {collection_name}")
    return collection


def get_existing_ids(collection) -> set[str]:
    collection.load()
    existing = set()
    offset = 0
    while True:
        rows = collection.query(
            expr='id != ""',
            output_fields=["id"],
            limit=16384,
            offset=offset,
        )
        if not rows:
            break
        for row in rows:
            existing.add(row["id"])
        offset += len(rows)
        if len(rows) < 16384:
            break
    return existing


def _tokenize(text: str) -> list[str]:
    """中文分词：jieba 切词 + 英文按空格切，过滤单字和空串。"""
    import jieba
    tokens = list(jieba.cut(text))
    return [t.strip().lower() for t in tokens if t.strip() and len(t.strip()) > 1]


def _load_all_docs(collection) -> list[dict]:
    """从 Milvus 加载全部文档，用于构建 BM25 索引。"""
    collection.load()
    all_docs = []
    offset = 0
    while True:
        rows = collection.query(
            expr='id != ""',
            output_fields=[
                "id", "company", "date", "model", "query_id", "slice_text",
                "fact_owner", "fact_type", "fact_sub_type", "sentiment",
                "evidence_level", "business_topics", "tags", "source_file",
            ],
            limit=16384,
            offset=offset,
        )
        if not rows:
            break
        all_docs.extend(rows)
        offset += len(rows)
        if len(rows) < 16384:
            break
    return all_docs


def _build_bm25_index(docs: list[dict]):
    """对 slice_text + tags + business_topics 构建 BM25 索引。"""
    from rank_bm25 import BM25Okapi

    tokenized = []
    for doc in docs:
        combined = " ".join([
            doc.get("slice_text", ""),
            doc.get("tags", ""),
            doc.get("business_topics", ""),
        ])
        tokenized.append(_tokenize(combined))
    return BM25Okapi(tokenized)


def _rrf_fuse(vec_hits, bm25_scores: list[float], docs: list[dict],
              top_k: int, k: int = 60):
    """RRF 分数融合：向量搜索结果 + BM25 结果。

    RRF(d) = 1/(k + rank_vec) + 1/(k + rank_bm25)

    Args:
        vec_hits: Milvus 向量搜索命中列表
        bm25_scores: 每篇文档的 BM25 分数（与 docs 一一对应）
        docs: 全部文档列表
        top_k: 返回数量
        k: RRF 平滑常数，默认 60
    """
    # 1. 向量搜索排名
    vec_rank = {}
    for rank, hit in enumerate(vec_hits):
        doc_id = hit.get("id", "")
        vec_rank[doc_id] = rank

    # 2. BM25 排名（只取有分的，按分排序）
    bm25_ranked = sorted(
        enumerate(bm25_scores), key=lambda x: x[1], reverse=True
    )
    bm25_rank = {}
    for rank, (idx, score) in enumerate(bm25_ranked):
        if score <= 0:
            continue
        doc_id = docs[idx].get("id", "")
        bm25_rank[doc_id] = rank

    # 3. 合并候选集
    all_ids = set(vec_rank.keys()) | set(bm25_rank.keys())

    # 4. RRF 融合
    rrf_scores = {}
    for doc_id in all_ids:
        score = 0.0
        if doc_id in vec_rank:
            score += 1.0 / (k + vec_rank[doc_id] + 1)
        if doc_id in bm25_rank:
            score += 1.0 / (k + bm25_rank[doc_id] + 1)
        rrf_scores[doc_id] = score

    # 5. 按 RRF 分数排序，取 top_k
    sorted_ids = sorted(rrf_scores.items(), key=lambda x: x[1], reverse=True)[:top_k]

    # 6. 组装结果
    doc_map = {d.get("id", ""): d for d in docs}
    results = []
    for doc_id, score in sorted_ids:
        doc = doc_map.get(doc_id, {})
        v_rank = vec_rank.get(doc_id, -1)
        b_rank = bm25_rank.get(doc_id, -1)
        v_score = next((h.score for h in vec_hits if h.get("id") == doc_id), 0.0)
        b_score = bm25_scores[next((i for i, d in enumerate(docs) if d.get("id") == doc_id), 0)] if b_rank >= 0 else 0.0
        results.append({
            "doc": doc,
            "rrf_score": score,
            "vec_rank": v_rank,
            "bm25_rank": b_rank,
            "vec_score": v_score,
            "bm25_score": b_score,
        })
    return results


def search_crawl(
    collection_name: str,
    query: str,
    model_filter: str | None = None,
    date_filter: str | None = None,
    top_k: int = 10,
    hybrid: bool = False,
):
    """搜索爬取数据。

    Args:
        hybrid: True=混合检索(向量+BM25), False=纯向量检索
    """
    model_name = os.environ.get("DOC2GEO_EMBEDDING_MODEL", DEFAULT_EMBEDDING_MODEL)
    st_model = SentenceTransformer(model_name)
    q_vec = st_model.encode(
        BGE_QUERY_PREFIX + query,
        normalize_embeddings=True,
    )

    collection = Collection(collection_name)
    collection.load()

    # 构建过滤表达式
    conditions = []
    if model_filter:
        conditions.append(f'model == "{model_filter}"')
    if date_filter:
        conditions.append(f'date == "{date_filter}"')
    expr = " and ".join(conditions) if conditions else None

    output_fields = [
        "id", "company", "date", "model", "query_id", "slice_text",
        "fact_owner", "fact_type", "fact_sub_type", "sentiment",
        "evidence_level", "business_topics", "tags", "source_file",
    ]

    # ── 纯向量检索 ──
    if not hybrid:
        results = collection.search(
            data=[q_vec.tolist()],
            anns_field="embedding",
            param={"metric_type": "COSINE", "params": {"nprobe": 64}},
            limit=top_k,
            expr=expr,
            output_fields=output_fields,
        )
        hits = results[0]
        print(f"\n[纯向量检索] {query}")
        if model_filter:
            print(f"  模型过滤: {model_filter}")
        if date_filter:
            print(f"  日期过滤: {date_filter}")
        print(f"  返回 {len(hits)} 条结果\n")

        for i, hit in enumerate(hits):
            entity = hit.entity
            print(f"[{i+1}] score={hit.score:.4f}")
            print(f"    模型: {entity.get('model', '')}  日期: {entity.get('date', '')}")
            print(f"    类型: {entity.get('fact_type', '')} / {entity.get('fact_sub_type', '')}")
            print(f"    标签: {entity.get('tags', '')}")
            print(f"    内容: {entity.get('slice_text', '')[:200]}")
            print("-" * 60)
        return hits

    # ── 混合检索：向量 + BM25 ──
    print(f"\n[混合检索] {query}")
    if model_filter:
        print(f"  模型过滤: {model_filter}")
    if date_filter:
        print(f"  日期过滤: {date_filter}")

    # 1. 向量搜索（多取候选，给 BM25 融合留余量）
    candidate_k = max(top_k * 5, 50)
    vec_results = collection.search(
        data=[q_vec.tolist()],
        anns_field="embedding",
        param={"metric_type": "COSINE", "params": {"nprobe": 64}},
        limit=candidate_k,
        expr=expr,
        output_fields=output_fields,
    )
    vec_hits = vec_results[0]
    # 把 hit 转成 dict 方便后续处理
    vec_hit_dicts = []
    for hit in vec_hits:
        entity = hit.entity
        vec_hit_dicts.append({
            "id": entity.get("id", ""),
            "score": hit.score,
            **{k: entity.get(k, "") for k in output_fields if k != "id"},
        })
    print(f"  向量检索候选: {len(vec_hit_dicts)} 条")

    # 2. 加载全部文档 + 构建 BM25 索引
    print("  构建 BM25 索引...")
    docs = _load_all_docs(collection)

    # 应用过滤
    if model_filter or date_filter:
        docs = [
            d for d in docs
            if (not model_filter or d.get("model") == model_filter)
            and (not date_filter or d.get("date") == date_filter)
        ]

    bm25 = _build_bm25_index(docs)
    query_tokens = _tokenize(query)
    bm25_scores = bm25.get_scores(query_tokens)
    print(f"  BM25 索引文档数: {len(docs)}")

    # 3. RRF 融合
    fused = _rrf_fuse(vec_hit_dicts, bm25_scores, docs, top_k)
    print(f"  融合后返回: {len(fused)} 条结果\n")

    for i, item in enumerate(fused):
        doc = item["doc"]
        print(f"[{i+1}] RRF={item['rrf_score']:.5f}  "
              f"向量rank={item['vec_rank']}  BM25rank={item['bm25_rank']}")
        if item["vec_rank"] >= 0:
            print(f"     向量分: {item['vec_score']:.4f}")
        if item["bm25_rank"] >= 0:
            print(f"     BM25分: {item['bm25_score']:.4f}")
        print(f"    模型: {doc.get('model', '')}  日期: {doc.get('date', '')}")
        print(f"    类型: {doc.get('fact_type', '')} / {doc.get('fact_sub_type', '')}")
        print(f"    标签: {doc.get('tags', '')}")
        print(f"    内容: {doc.get('slice_text', '')[:200]}")
        print("-" * 60)

    return fused


def main():
    parser = argparse.ArgumentParser(description="爬取数据导入/搜索 Milvus")
    sub = parser.add_subparsers(dest="action", help="操作")

    # 导入
    p_import = sub.add_parser("import", help="导入爬取数据")
    p_import.add_argument("--base-dir", default=DEFAULT_BASE_DIR, help="爬取数据根目录")
    p_import.add_argument("--company", default=DEFAULT_COMPANY, help="公司名称 (如 songliang)")
    p_import.add_argument("--milvus-host", default="192.168.77.187")
    p_import.add_argument("--milvus-port", default="19530")
    p_import.add_argument("--collection", help="Collection 名 (默认: {company}_crawl)")
    p_import.add_argument("--rebuild", action="store_true", help="删除重建 Collection")
    p_import.add_argument("--batch-size", type=int, default=64)

    # 搜索
    p_search = sub.add_parser("search", help="搜索爬取数据")
    p_search.add_argument("--company", default=DEFAULT_COMPANY, help="公司名称")
    p_search.add_argument("--query", required=True, help="搜索关键词")
    p_search.add_argument("--model", help="按模型过滤 (baidu/doubao/ds)")
    p_search.add_argument("--date", help="按日期过滤 (如 2026-08-07)")
    p_search.add_argument("--top-k", type=int, default=10)
    p_search.add_argument("--hybrid", action="store_true", help="启用混合检索 (向量+BM25)")
    p_search.add_argument("--milvus-host", default="192.168.77.187")
    p_search.add_argument("--milvus-port", default="19530")
    p_search.add_argument("--collection", help="Collection 名 (默认: {company}_crawl)")

    args = parser.parse_args()

    if args.action == "search":
        collection_name = args.collection or f"{args.company}_crawl"
        connections.connect(host=args.milvus_host, port=args.milvus_port)
        search_crawl(
            collection_name,
            args.query,
            model_filter=args.model,
            date_filter=args.date,
            top_k=args.top_k,
            hybrid=args.hybrid,
        )
        return

    if args.action is None or args.action == "import":
        # 兼容直接传参（不带子命令）
        if args.action is None:
            parser.parse_args(["import"] + sys.argv[1:])
            return

    collection_name = args.collection or f"{args.company}_crawl"

    print("=" * 60)
    print("爬取数据导入 Milvus")
    print("=" * 60)
    print(f"  根目录:   {args.base_dir}")
    print(f"  公司:     {args.company}")
    print(f"  Milvus:   {args.milvus_host}:{args.milvus_port}")
    print(f"  Collection: {collection_name}")
    print(f"  重建:     {args.rebuild}")
    print("=" * 60)

    # 1. 收集文件
    print("\n[1/4] 扫描爬取数据文件...")
    records = collect_crawl_files(args.base_dir, args.company)
    print(f"  共 {len(records)} 条有效切片")

    if not records:
        print("没有数据，退出")
        return

    # 统计
    models = {}
    for r in records:
        models[r["model"]] = models.get(r["model"], 0) + 1
    print(f"  模型分布: {models}")

    # 2. 加载模型 + 生成向量
    print("\n[2/4] 加载 Embedding 模型并生成向量...")
    model = load_embedding_model()
    dim = model.get_sentence_embedding_dimension()

    texts = [BGE_QUERY_PREFIX + r["slice_text"] for r in records]
    embeddings = model.encode(texts, show_progress_bar=True, normalize_embeddings=True)
    print(f"  向量生成完成: {len(embeddings)} 条, 维度: {dim}")

    # 3. 连接 Milvus
    print("\n[3/4] 连接 Milvus...")
    connections.connect(host=args.milvus_host, port=args.milvus_port)

    if utility.has_collection(collection_name):
        if args.rebuild:
            print(f"  删除已有 Collection: {collection_name}")
            utility.drop_collection(collection_name)
            collection = build_collection(collection_name, dim, args.rebuild)
            existing_ids = set()
        else:
            collection = Collection(collection_name)
            existing_ids = get_existing_ids(collection)
            print(f"  已有 Collection, 现有 {len(existing_ids)} 条, 增量插入")
    else:
        collection = build_collection(collection_name, dim, args.rebuild)
        existing_ids = set()

    # 4. 插入数据
    print("\n[4/4] 插入数据...")
    pending = [
        (record, embedding)
        for record, embedding in zip(records, embeddings)
        if make_id(record) not in existing_ids
    ]

    total = len(pending)
    if total == 0:
        print("  没有需要新增的数据")
        return

    print(f"  待插入: {total} 条")

    for start in range(0, total, args.batch_size):
        batch = pending[start : start + args.batch_size]
        insert_data = []
        for record, embedding in batch:
            insert_data.append({
                "id": make_id(record),
                "company": record["company"],
                "date": record["date"],
                "model": record["model"],
                "query_id": record["query_id"],
                "slice_text": record["slice_text"],
                "fact_owner": record["fact_owner"],
                "fact_type": record["fact_type"],
                "fact_sub_type": record["fact_sub_type"],
                "sentiment": record["sentiment"],
                "evidence_level": record["evidence_level"],
                "business_topics": record["business_topics"],
                "tags": record["tags"],
                "source_file": record["source_file"],
                "embedding": embedding.tolist(),
            })
        collection.insert(insert_data)
        collection.flush()
        done = min(start + len(batch), total)
        print(f"  已插入 {done}/{total}")

    collection.load()
    print(f"\n导入完成! Collection: {collection_name}, 总计: {collection.num_entities} 条")


if __name__ == "__main__":
    main()

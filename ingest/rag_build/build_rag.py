# ingest/rag_build/build_rag.py
import json
import hashlib
import os
import re
from pathlib import Path

from pymilvus import connections, Collection, CollectionSchema, FieldSchema, DataType, utility
from sentence_transformers import SentenceTransformer


class RAGBuilder:
    BGE_QUERY_PREFIX = "为这个句子生成表示以用于检索相关文章："

    def __init__(self, client_dir: str, milvus_host: str = "192.168.77.187",
                 milvus_port: str = "19530", collection_name: str = None,
                 embedding_model: str | None = None):
        
        self.client_dir = Path(client_dir).resolve()
        self.milvus_host = milvus_host
        self.milvus_port = milvus_port
        
        self.chunks_dir = self.client_dir / "knowledge" / "chunks"
        self.slice_file = self.chunks_dir / "text_sections.json"
        
        if collection_name is None:
            self.collection_name = self.client_dir.name + "_rag"
        else:
            self.collection_name = collection_name
        
        self.model = None
        self.embedding_model = embedding_model or os.environ.get(
            "DOC2GEO_EMBEDDING_MODEL", "BAAI/bge-base-zh"
        )
        self.documents = []
        self.embeddings = []
    
    def load_model(self):
        print("🔄 加载 Embedding 模型...")
        local_path = Path(self.embedding_model).expanduser()
        if (self.embedding_model.startswith(("/", "~")) or local_path.is_absolute()) and not local_path.exists():
            raise FileNotFoundError(
                f"Embedding model path not found: {local_path}. "
                "Set DOC2GEO_EMBEDDING_MODEL to an existing local model directory."
            )
        self.model = SentenceTransformer(str(local_path) if local_path.exists() else self.embedding_model)
        print(f"✅ 模型加载完成，向量维度: {self.model.get_sentence_embedding_dimension()}")
        return self
    
    def split_text(self, text, max_chars=350, overlap=50):
        if not text or not text.strip():
            return []
        if len(text) <= max_chars:
            return [text.strip()]
        
        chunks = []
        sentences = re.split(r'(?<=[。！？；.!?;•])\s*', text)
        current = ""
        
        for sent in sentences:
            if not sent.strip():
                continue
            if len(current) + len(sent) > max_chars:
                if current:
                    chunks.append(current.strip())
                    current = current[-overlap:] + sent if len(current) > overlap else sent
                else:
                    if len(sent) > max_chars:
                        for i in range(0, len(sent), max_chars - overlap):
                            chunks.append(sent[i:i + max_chars])
                        current = ""
                    else:
                        current = sent
            else:
                current += sent
        
        if current:
            chunks.append(current.strip())
        return chunks

    @staticmethod
    def embedding_text(doc: dict) -> str:
        """Add retrieval metadata to every embedded chunk."""
        parts = [
            f"文档：{doc.get('source_file', '')}",
            f"章节：{doc.get('heading', '')}",
            f"页码：{doc.get('page_number', 0)}",
            f"内容：{doc.get('text', '')}",
        ]
        return "\n".join(part for part in parts if part.split("：", 1)[-1])

    def encode_query(self, query: str):
        return self.model.encode(
            self.BGE_QUERY_PREFIX + query,
            normalize_embeddings=True,
        )

    @staticmethod
    def _page_number(sec: dict) -> int:
        page_num = sec.get("page_number")
        return 0 if page_num is None else page_num

    def _add_document(self, sec: dict, text: str):
        text = text.strip()
        if not text or len(text) < 10:
            return

        page_num = self._page_number(sec)
        source_file = sec.get("source_file", "unknown")
        heading = sec.get("heading", "")
        self.documents.append({
            "id": self._chunk_id(source_file, heading, page_num, text),
            "source_file": source_file,
            "heading": heading,
            "page_number": page_num,
            "text": text,
        })

    @staticmethod
    def _format_table_row(headers: list[str], row: list) -> str:
        cells = [str(cell).strip() for cell in (row or [])]
        if headers:
            parts = []
            for idx, cell in enumerate(cells):
                if not cell:
                    continue
                header = headers[idx] if idx < len(headers) and headers[idx] else f"列{idx + 1}"
                parts.append(f"{header}：{cell}")
            return "；".join(parts)
        return "；".join(cell for cell in cells if cell)

    def _table_chunks(self, sec: dict, table: dict, table_index: int, max_chars: int = 1200) -> list[str]:
        headers = [str(h).strip() for h in table.get("headers", []) if str(h).strip()]
        rows = table.get("rows", []) or []
        heading = sec.get("heading", "")
        source_file = sec.get("source_file", "unknown")

        prefix = [
            f"文档：{source_file}",
            f"章节：{heading}",
            f"表格：{heading} #{table_index}",
        ]
        if headers:
            prefix.append("列：" + "、".join(headers))

        chunks = []
        current = "\n".join(prefix)
        for row in rows:
            line = self._format_table_row(headers, row)
            if not line:
                continue

            next_text = current + "\n" + line
            if len(next_text) > max_chars and current != "\n".join(prefix):
                chunks.append(current.strip())
                current = "\n".join(prefix) + "\n" + line
            elif len(next_text) > max_chars:
                chunks.extend(self.split_text(line, max_chars=max_chars, overlap=0))
                current = "\n".join(prefix)
            else:
                current = next_text

        if current.strip() and current.strip() != "\n".join(prefix).strip():
            chunks.append(current.strip())
        return chunks
    
    def load_slices(self):
        print(f"\n🔄 加载切片: {self.slice_file}")
        if not self.slice_file.exists():
            raise FileNotFoundError(f"切片文件不存在: {self.slice_file}")
        
        with open(self.slice_file, "r", encoding="utf-8") as f:
            sections = json.load(f)
        print(f"✅ 共 {len(sections)} 个切片")
        
        print("\n🔄 提取有效文本...")
        paragraph_docs = 0
        table_docs = 0
        for sec in sections:
            full_text = "\n".join(sec.get("paragraphs") or []).strip()
            if full_text and len(full_text) >= 10:
                for chunk in self.split_text(full_text):
                    before = len(self.documents)
                    self._add_document(sec, chunk)
                    paragraph_docs += len(self.documents) - before

            for idx, table in enumerate(sec.get("tables") or [], start=1):
                for chunk in self._table_chunks(sec, table, idx):
                    before = len(self.documents)
                    self._add_document(sec, chunk)
                    table_docs += len(self.documents) - before
        
        print(f"✅ 提取 {len(self.documents)} 个文本块（正文 {paragraph_docs}，表格 {table_docs}）")
        return self

    @staticmethod
    def _chunk_id(source_file: str, heading: str, page_number: int, text: str) -> str:
        """Create a stable primary key so a failed build can resume safely."""
        raw = f"{source_file}\n{heading}\n{page_number}\n{text}"
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:32]
    
    def generate_embeddings(self):
        if not self.documents:
            raise ValueError("没有文档需要生成向量")
        
        print("\n🔄 生成向量...")
        texts = [self.embedding_text(d) for d in self.documents]
        self.embeddings = self.model.encode(texts, show_progress_bar=True, normalize_embeddings=True)
        print(f"✅ 完成，生成 {len(self.embeddings)} 条向量")
        return self
    
    def build_collection(self, rebuild: bool = False, batch_size: int = 64):
        print(f"\n🔄 连接 Milvus: {self.milvus_host}:{self.milvus_port}")
        connections.connect(host=self.milvus_host, port=self.milvus_port)
        
        if utility.has_collection(self.collection_name):
            if rebuild:
                print(f"⚠️ 删除已存在的 Collection: {self.collection_name}")
                utility.drop_collection(self.collection_name)
            else:
                collection = Collection(self.collection_name)
                collection.load()
                print("⚠️ 已存在的文本块会保持原向量；如需应用新的标题增强/切分策略，请使用 --rebuild")
                existing_ids = {
                    row["id"]
                    for row in collection.query(
                        expr='id != ""',
                        output_fields=["id"],
                        limit=16384,
                    )
                }
                print(f"✅ 复用已有 Collection: {self.collection_name}（已有 {len(existing_ids)} 条）")
                return self._insert_missing(collection, existing_ids, batch_size)

        fields = [
            FieldSchema(name="id", dtype=DataType.VARCHAR, max_length=64, is_primary=True),
            FieldSchema(name="source_file", dtype=DataType.VARCHAR, max_length=255),
            FieldSchema(name="heading", dtype=DataType.VARCHAR, max_length=500),
            FieldSchema(name="page_number", dtype=DataType.INT64),
            FieldSchema(name="text", dtype=DataType.VARCHAR, max_length=65535),
            FieldSchema(
                name="embedding",
                dtype=DataType.FLOAT_VECTOR,
                dim=self.model.get_sentence_embedding_dimension(),
            ),
        ]

        schema = CollectionSchema(fields, description=f"RAG 知识库: {self.client_dir.name}")
        collection = Collection(self.collection_name, schema)

        index_params = {
            "metric_type": "COSINE",
            "index_type": "IVF_FLAT",
            "params": {"nlist": 128},
        }
        collection.create_index("embedding", index_params)
        print("✅ Collection 创建成功")
        return self._insert_missing(collection, set(), batch_size)

    def _insert_missing(self, collection, existing_ids: set[str], batch_size: int):
        pending = [
            (doc, embedding)
            for doc, embedding in zip(self.documents, self.embeddings)
            if doc["id"] not in existing_ids
        ]
        
        print("\n🔄 插入数据...")
        total = len(pending)
        if not total:
            print("✅ 没有需要新增的文本块")
            return collection

        for start in range(0, total, batch_size):
            batch = pending[start:start + batch_size]
            insert_data = [{
                "id": doc["id"],
                "source_file": doc["source_file"],
                "heading": doc["heading"],
                "page_number": doc["page_number"],
                "text": doc["text"],
                "embedding": embedding.tolist(),
            } for doc, embedding in batch]
            collection.insert(insert_data)
            collection.flush()
            print(f"  ✅ 已插入 {min(start + len(batch), total)}/{total}")

        collection.load()

        print(f"✅ 插入完成: {total} 条，Collection 当前共 {collection.num_entities} 条")
        print(f"\n🎉 构建完成! Collection: {self.collection_name}")
        return collection
    
    def run(self, rebuild: bool = False):
        self.load_model()
        self.load_slices()
        if not self.documents:
            print("❌ 没有有效内容")
            return None
        
        self.generate_embeddings()
        collection = self.build_collection(rebuild=rebuild)
        return collection

    @staticmethod
    def _query_terms(query: str) -> list[str]:
        raw_terms = re.findall(r"[\u4e00-\u9fffA-Za-z0-9]+", query.lower())
        terms = set()
        for term in raw_terms:
            if len(term) >= 2:
                terms.add(term)
            if re.search(r"[\u4e00-\u9fff]", term) and len(term) >= 4:
                for size in (2, 3, 4):
                    for i in range(0, len(term) - size + 1):
                        terms.add(term[i:i + size])
        return sorted(terms, key=len, reverse=True)

    def rerank_hits(self, query: str, hits, top_k: int):
        terms = self._query_terms(query)
        reranked = []
        for hit in hits:
            heading = (hit.entity.get("heading", "") or "").lower()
            text = (hit.entity.get("text", "") or "").lower()
            source_file = (hit.entity.get("source_file", "") or "").lower()
            base_score = float(hit.score)
            boost = 0.0

            if query.lower() in heading:
                boost += 0.12
            if query.lower() in text:
                boost += 0.08

            for term in terms:
                if term in heading:
                    boost += 0.03
                elif term in text:
                    boost += 0.015
                elif term in source_file:
                    boost += 0.01

            reranked.append((base_score + min(boost, 0.25), base_score, boost, hit))

        reranked.sort(key=lambda item: item[0], reverse=True)
        return reranked[:top_k]
    
    def test_search(self, query: str, top_k: int = 20, candidate_k: int = 50):
        if not self.model:
            self.load_model()
        
        collection = Collection(self.collection_name)
        collection.load()
        
        print(f"\n🔍 测试: {query}")
        q_vec = self.encode_query(query)
        results = collection.search(
            data=[q_vec.tolist()],
            anns_field="embedding",
            param={"metric_type": "COSINE", "params": {"nprobe": 64}},
            limit=max(top_k, candidate_k),
            output_fields=["source_file", "heading", "page_number", "text"]
        )
        reranked = self.rerank_hits(query, results[0], top_k)
        for i, (score, vector_score, boost, hit) in enumerate(reranked):
            heading = hit.entity.get('heading', '')
            page_number = hit.entity.get('page_number', 0)
            text = hit.entity.get('text', '')
            print(f"\n  [{i+1}] score={score:.3f} vector={vector_score:.3f} boost={boost:.3f}")
            print(f"      标题: {heading}")
            print(f"      页码: {page_number}")
            print(f"      预览: {text[:150]}...")
            print("-" * 40)
        
        return reranked


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="RAG 知识库构建")
    parser.add_argument("--client-dir", "-c", required=True, help="客户端目录路径")
    parser.add_argument("--milvus-host", default="192.168.77.187", help="Milvus 主机地址")
    parser.add_argument("--milvus-port", default="19530", help="Milvus 端口")
    parser.add_argument("--collection", help="Collection 名称 (默认: {client_dir}_rag)")
    parser.add_argument("--embedding-model", default=None, help="本地模型路径或 Hugging Face 模型名")
    parser.add_argument("--rebuild", action="store_true", help="删除已有 Collection 后从零重建")
    parser.add_argument("--skip-test", action="store_true", help="构建后不执行示例检索")
    args = parser.parse_args()
    
    print("=" * 60)
    print("🚀 RAG 知识库构建工具")
    print("=" * 60)
    print(f"📁 客户端目录: {args.client_dir}")
    print(f"🔗 Milvus: {args.milvus_host}:{args.milvus_port}")
    collection_name = args.collection or f"{Path(args.client_dir).name}_rag"
    print(f"📦 Collection: {collection_name}")
    print("=" * 60)
    
    # 检查切片文件是否存在
    slice_file = Path(args.client_dir) / "knowledge" / "chunks" / "text_sections.json"
    if not slice_file.exists():
        print(f"\n❌ 切片文件不存在: {slice_file}")
        print("   请先运行: python -m ingest.cli --client-dir {args.client_dir}")
        return
    
    builder = RAGBuilder(
        client_dir=args.client_dir,
        milvus_host=args.milvus_host,
        milvus_port=args.milvus_port,
        collection_name=collection_name,
        embedding_model=args.embedding_model,
    )
    
    collection = builder.run(rebuild=args.rebuild)
    if collection and not args.skip_test:
        builder.test_search("Web安全加速接入方式")
        builder.test_search("零信任是什么")
    
    print("\n✅ 完成!")


if __name__ == "__main__":
    main()

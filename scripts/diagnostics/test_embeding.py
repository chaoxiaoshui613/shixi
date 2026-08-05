import os
import sys

# 方法1：查看 Hugging Face 缓存
cache_dir = os.path.expanduser("~/.cache/huggingface/hub")
if os.path.exists(cache_dir):
    print("=== Hugging Face 缓存中的模型 ===")
    for item in os.listdir(cache_dir):
        if "models" in item:
            print(f"  - {item}")
    print()

# 方法2：尝试导入并列出常用模型
print("=== 尝试加载常见模型 ===")
try:
    from sentence_transformers import SentenceTransformer
    # 如果之前下载过，这段不会报错
    for model_name in [
        "BAAI/bge-m3",
        "BAAI/bge-large-zh-v1.5",
        "sentence-transformers/all-MiniLM-L6-v2",
        "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
        "text2vec-large-chinese"
    ]:
        try:
            model = SentenceTransformer(model_name)
            print(f"✅ {model_name} 可用，向量维度: {model.get_sentence_embedding_dimension()}")
        except:
            print(f"❌ {model_name} 未找到")
except:
    print("未安装 sentence-transformers，请运行: pip install sentence-transformers")
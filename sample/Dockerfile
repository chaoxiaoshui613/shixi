FROM python:3.11-slim

# PDF解析 + 中文字体支持（说明书大概率含中文，PDF字体渲染检测需要）
RUN apt-get update && apt-get install -y --no-install-recommends \
    libmupdf-dev \
    poppler-utils \
    fonts-noto-cjk \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# 客户文档 + 产出物挂载点（与宿主机 clients/ 目录共享）
VOLUME ["/data/clients"]

# 默认跑CLI模式；要跑Redis worker模式，覆盖CMD为:
# python doc_ingest_service.py --mode worker
ENTRYPOINT ["python", "doc_ingest_service.py"]
CMD ["--help"]

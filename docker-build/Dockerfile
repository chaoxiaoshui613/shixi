FROM python:3.14-slim

ENV HF_HUB_OFFLINE=1 \
    TRANSFORMERS_OFFLINE=1

# 创建工作目录
WORKDIR /app

# 1. 将本地下载好的所有 wheel 包复制到镜像内的 /tmp/wheels 目录
COPY wheels /tmp/wheels

# 2. 使用 --find-links 从本地目录安装 torch
RUN pip install --no-cache-dir torch --find-links /tmp/wheels --no-index

# 3. 复制 requirements.txt 并从本地目录安装所有依赖
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt --find-links /tmp/wheels --no-index

# 4. 复制项目代码
COPY server.py visualization.py kg_viewer.html start.sh ./
RUN chmod +x start.sh

EXPOSE 8500 8501

CMD ["./start.sh"]

"""
从原文中自动提取"实体密集型"摘要，用于知识图谱文章生成。

原理：用 LLM 从原文中提取结构化摘要，保留所有技术实体名、产品名、
协议名、标准名等具体术语，去掉修饰性文字和重复叙述。

用法:
-----
python extract_topic.py --input original_article.txt --output topic.txt --api-key sk-xxx
python extract_topic.py --input original_article.txt --output topic.txt
"""
import json
import urllib.request
import urllib.error
import argparse
from pathlib import Path


DEFAULT_API_URL = "http://192.168.77.99:3000"
DEFAULT_API_KEY = "sk-llE8aJO9HFVogbBgab8cyWVFDuDIrw8PUxxXyI5w9n7IHbIP"
DEFAULT_MODEL = "deepseek-v4-flash"


def call_llm(api_url: str, api_key: str, model: str, system_prompt: str, user_prompt: str, max_tokens: int = 2048, temperature: float = 0.2) -> str:
    """调用 OpenAI-compatible API."""
    url = f"{api_url.rstrip('/')}/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }
    body = json.dumps({
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "max_tokens": max_tokens,
        "temperature": temperature,
    }).encode()

    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            result = json.loads(resp.read())
            return result["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}: {e.read().decode()}")
    except Exception as e:
        raise RuntimeError(f"请求失败: {e}")


def extract_topic_summary(article: str) -> str:
    """调用 LLM 从原文提取实体密集型摘要."""

    system_prompt = (
        "你是一个技术文档分析专家。你的任务是从一篇技术文章中提取一个结构化的摘要。\n\n"
        "提取原则：\n"
        "1. 保留所有具体的技术实体名称：产品名、协议名（如OIDC/SAML）、标准名、"
        "技术术语（如边缘安全网关、UEBA、SIEM、DDoS、WAF等）、工具名（如Snort、SOC）\n"
        "2. 保留关键数据和指标（如具体数字、百分比）\n"
        "3. 保留文章的章节结构（背景、挑战、方案、场景、优势）\n"
        "4. 去掉修饰性文字、修辞、重复性解释、过渡句\n"
        "5. 去掉大段的论述和举例，只保留结论性陈述\n"
        "6. 用简洁的要点式表达，每个要点一行\n"
        "7. 摘要长度控制在原文的 20%-30%\n\n"
        "输出格式：直接输出摘要内容，不要输出任何标题、前言、解释说明。"
    )

    user_prompt = (
        f"请从以下原文中提取实体密集型摘要：\n\n{article}"
    )

    return call_llm(
        api_url=DEFAULT_API_URL,
        api_key=DEFAULT_API_KEY,
        model=DEFAULT_MODEL,
        system_prompt=system_prompt,
        user_prompt=user_prompt,
        max_tokens=2048,
        temperature=0.2,
    )


def main():
    parser = argparse.ArgumentParser(description="从原文提取实体密集型摘要")
    parser.add_argument("--input", required=True, help="原文文件路径")
    parser.add_argument("--output", default="topic.txt", help="输出摘要文件路径")
    parser.add_argument("--api-url", default=DEFAULT_API_URL, help="LLM API 地址")
    parser.add_argument("--api-key", default=DEFAULT_API_KEY, help="API Key")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="模型名称")
    args = parser.parse_args()

    if not Path(args.input).exists():
        print(f"文件不存在: {args.input}")
        return

    with open(args.input, "r", encoding="utf-8") as f:
        article = f.read().strip()

    print(f"原文: {len(article)} 字符")

    print(f"正在调用模型 {args.model} 提取摘要...")
    summary = extract_topic_summary(article)
    print(f"摘要: {len(summary)} 字符")

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(summary)
    print(f"摘要已保存到: {args.output}")


if __name__ == "__main__":
    main()

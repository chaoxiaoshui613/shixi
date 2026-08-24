#!/usr/bin/env python
"""文章生成脚本 — 提示词 + MCP 知识图谱工具，DeepSeek 自主调用。

流程:
  1. 读取 .md 提示词文件
  2. 把提示词 + MCP 工具（read-cypher）一起传给 DeepSeek
  3. DeepSeek 自主决定是否查知识图谱、查什么
  4. 生成文章，输出到文件

用法:
  python generate.py -p prompt.md --client-id tailntail_8_14_2

环境变量 (DeepSeek API):
  LLM_API_KEY   或 DEEPSEEK_API_KEY  — API 密钥
  LLM_BASE_URL                       — API 地址
  LLM_MODEL                           — 模型名
"""

import argparse
import json
import os
import sys
import uuid
import base64
from pathlib import Path
from urllib import request, error as urllib_error

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from dotenv import load_dotenv
load_dotenv(PROJECT_ROOT / ".env")


# --------------------------------------------------------------------------- #
#  MCP 调用（原生 HTTP JSON-RPC）
# --------------------------------------------------------------------------- #

MCP_URL = os.environ.get("MCP_URL", "http://192.168.77.187:8233/mcp")
MCP_AUTH = "Basic " + base64.b64encode(b"neo4j:zhangxun123").decode()


def _mcp_call(method, params=None):
    """发送 JSON-RPC 请求到 Neo4j MCP server，返回 result 字段。"""
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "Authorization": MCP_AUTH,
    }
    body = {
        "jsonrpc": "2.0",
        "id": str(uuid.uuid4()),
        "method": method,
    }
    if params:
        body["params"] = params

    data = json.dumps(body).encode("utf-8")
    req = request.Request(MCP_URL, data=data, headers=headers, method="POST")

    try:
        with request.urlopen(req, timeout=120) as resp:
            raw = resp.read().decode("utf-8")
    except urllib_error.HTTPError as e:
        raw = e.read().decode("utf-8")
        raise RuntimeError(f"MCP HTTP {e.code}: {raw[:500]}")

    # 解析 SSE 流
    if "data:" in raw:
        for line in raw.split("\n"):
            line = line.strip()
            if line.startswith("data:"):
                try:
                    obj = json.loads(line[5:].strip())
                    if "result" in obj:
                        return obj["result"]
                    if "error" in obj:
                        raise RuntimeError(f"MCP error: {obj['error']}")
                except json.JSONDecodeError:
                    continue
        raise RuntimeError(f"MCP: 无法解析 SSE 响应: {raw[:500]}")

    obj = json.loads(raw)
    if "error" in obj:
        raise RuntimeError(f"MCP error: {obj['error']}")
    return obj.get("result")


def mcp_read_cypher(query, params=None):
    """调用 read-cypher 工具执行 Cypher 查询，返回文本结果。"""
    arguments = {"query": query}
    if params:
        arguments["params"] = params
    result = _mcp_call("tools/call", {
        "name": "read-cypher",
        "arguments": arguments,
    })
    if isinstance(result, dict) and "content" in result:
        texts = []
        for item in result["content"]:
            if isinstance(item, dict) and "text" in item:
                texts.append(item["text"])
            else:
                texts.append(str(item))
        return "\n".join(texts)
    return json.dumps(result, ensure_ascii=False, indent=2)


def mcp_init():
    """初始化 MCP 会话。"""
    _mcp_call("initialize", {
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {"name": "article-generator", "version": "1.0.0"},
    })


# --------------------------------------------------------------------------- #
#  DeepSeek API + Function Calling
# --------------------------------------------------------------------------- #

def call_llm(messages, tools=None, model=None, max_tokens=8192, temperature=0.7,
             thinking_disabled=False):
    """调用 DeepSeek API，支持 function calling。返回完整响应 dict。带重试。"""
    import time

    api_key = os.environ.get("LLM_API_KEY") or os.environ.get("DEEPSEEK_API_KEY")
    base_url = (os.environ.get("LLM_BASE_URL", "https://api.deepseek.com/v1")).rstrip("/")
    model = model or os.environ.get("LLM_MODEL", "deepseek-chat")

    # URL 构造和 LLMClient 一致
    endpoint = "/chat/completions" if base_url.endswith("/v1") else "/v1/chat/completions"
    url = f"{base_url}{endpoint}"
    body = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    if thinking_disabled:
        body["thinking"] = {"type": "disabled"}
    if tools:
        body["tools"] = tools
        body["tool_choice"] = "auto"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }

    data = json.dumps(body).encode("utf-8")

    max_retries = 3
    for attempt in range(1, max_retries + 1):
        req = request.Request(url, data=data, headers=headers, method="POST")
        try:
            with request.urlopen(req, timeout=300) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib_error.HTTPError as e:
            raw = e.read().decode("utf-8")
            if e.code in (429, 500, 502, 503) and attempt < max_retries:
                wait = 5 * attempt
                print(f"  HTTP {e.code}，{wait}秒后重试 ({attempt}/{max_retries})...")
                time.sleep(wait)
                continue
            raise RuntimeError(f"LLM API error (HTTP {e.code}): {raw[:500]}")
        except (ConnectionResetError, ConnectionError, TimeoutError) as e:
            if attempt < max_retries:
                wait = 5 * attempt
                print(f"  连接异常 ({type(e).__name__})，{wait}秒后重试 ({attempt}/{max_retries})...")
                time.sleep(wait)
                continue
            raise


# MCP 工具定义（OpenAI function calling 格式）
MCP_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "query_knowledge_graph",
            "description": (
                "查询 Neo4j 知识图谱，获取实体和关系信息。"
                "你可以用这个工具查找与文章主题相关的产品、技术、公司等信息。"
                "传入 Cypher 查询语句，返回匹配的实体和关系数据。"
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": (
                            "Cypher 查询语句。\n"
                            "【Schema】\n"
                            "- 节点标签: Entity\n"
                            "  属性: id, name, type, client_id, observations\n"
                            "  其中 observations 是文本数组，存储该实体的核心事实描述，是文章素材的主要来源\n"
                            "  type 是实体类别(如 product/concept/contact)，不含具体产品名，不要用 type 做关键词搜索\n"
                            "- 关系: (a:Entity)-[r:RELATION]->(b:Entity)\n"
                            "  属性: relation_type, client_id, confidence, source_file, context\n"
                            "  relation_type 是关系语义(如 '提供', '属于', '支持')\n\n"
                            "【查询技巧】\n"
                            "- 关键词搜索用 name: WHERE n.name CONTAINS '短信'\n"
                            "- 获取实体详情必须 RETURN observations: RETURN n.name, n.type, n.observations\n"
                            "- 查关系: MATCH (a:Entity)-[r:RELATION]->(b:Entity) WHERE a.client_id='CID' "
                            "RETURN a.name, r.relation_type, b.name\n"
                            "- 先查全量概览再针对性深入: MATCH (n:Entity {client_id:'CID'}) "
                            "RETURN n.name, n.type LIMIT 50\n"
                            f"示例: \"MATCH (n:Entity {{client_id: 'CLIENT_ID'}}) WHERE n.name CONTAINS '短信' "
                            "RETURN n.name, n.type, n.observations LIMIT 20\""
                        ),
                    }
                },
                "required": ["query"],
            },
        },
    }
]


def generate_article(prompt_path, client_id, output_path,
                     model, max_tokens, temperature):
    """读取提示词，DeepSeek 自主调用知识图谱，生成文章。"""
    prompt_text = Path(prompt_path).read_text(encoding="utf-8")

    # 系统提示：告诉模型可以查知识图谱
    system = (
        "你是一个专业的内容创作者。根据用户提供的写作指令生成高质量的文章。\n\n"
        "你可以调用 query_knowledge_graph 工具查询知识图谱获取参考材料。"
        f"知识图谱中的数据属于客户 '{client_id}'，查询时在 Cypher 语句中指定 client_id: '{client_id}'。\n\n"
        "规则:\n"
        "1. 严格基于知识图谱中的事实，不要编造不存在的信息\n"
        "2. 可以多次调用查询工具，从不同角度获取材料\n"
        "3. 如果知识图谱数据不足以支撑某些内容，请标注'（待补充）'\n"
        "4. 生成文章中不要暴露知识图谱结构（如 Cypher 语句、关系类型名等）"
    )

    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": prompt_text},
    ]

    # 初始化 MCP
    print("初始化 MCP 会话...")
    mcp_init()
    print("  初始化成功")

    print(f"调用 DeepSeek API: model={model or os.environ.get('LLM_MODEL', 'deepseek-chat')}")
    print(f"提示词长度: {len(prompt_text)} 字符")

    # 多轮对话（最多 30 轮工具调用，安全上限）
    total_input_tokens = 0
    total_output_tokens = 0

    for round_num in range(1, 31):
        response = call_llm(messages, tools=MCP_TOOLS, model=model,
                           max_tokens=max_tokens, temperature=temperature)

        choice = response["choices"][0]
        msg = choice["message"]
        usage = response.get("usage", {})
        total_input_tokens += usage.get("prompt_tokens", 0)
        total_output_tokens += usage.get("completion_tokens", 0)

        # 检查是否有工具调用
        tool_calls = msg.get("tool_calls")
        if not tool_calls:
            # 没有工具调用，直接输出文章
            article = msg.get("content", "")
            finish_reason = choice.get("finish_reason", "")
            print(f"  生成完成 (finish_reason={finish_reason})")
            break

        # 把 assistant 消息加入历史
        messages.append({
            "role": "assistant",
            "content": msg.get("content", ""),
            "tool_calls": tool_calls,
        })

        # 执行每个工具调用
        for tc in tool_calls:
            func = tc["function"]
            args = json.loads(func["arguments"])

            print(f"  [第{round_num}轮] DeepSeek 调用 {func['name']}")
            print(f"    Cypher: {args.get('query', '')[:100]}...")

            try:
                result = mcp_read_cypher(args["query"])
                print(f"    返回 {len(result)} 字符")
            except Exception as e:
                result = f"查询失败: {e}"
                print(f"    失败: {e}")

            messages.append({
                "role": "tool",
                "tool_call_id": tc["id"],
                "content": result,
            })
    else:
        # 超过 30 轮，强制生成
        print("超过 30 轮工具调用，强制生成文章")
        messages.append({
            "role": "user",
            "content": "请基于已获取的材料，现在直接生成文章。"
        })
        response = call_llm(messages, tools=None, model=model,
                           max_tokens=max_tokens, temperature=temperature,
                           thinking_disabled=True)
        article = response["choices"][0]["message"]["content"]
        finish_reason = response["choices"][0].get("finish_reason", "")
        usage = response.get("usage", {})
        total_input_tokens += usage.get("prompt_tokens", 0)
        total_output_tokens += usage.get("completion_tokens", 0)
        print(f"  生成完成 (finish_reason={finish_reason})")

    # 续写：如果输出被截断（finish_reason=length），自动接着写
    max_continues = 5
    for cont_num in range(1, max_continues + 1):
        if finish_reason != "length":
            break
        print(f"  输出被截断，续写第 {cont_num} 轮...")
        messages.append({"role": "assistant", "content": article})
        messages.append({"role": "user", "content": "请继续接着上面的内容写，不要重复已写过的部分。"})
        response = call_llm(messages, tools=None, model=model,
                           max_tokens=max_tokens, temperature=temperature,
                           thinking_disabled=True)
        choice = response["choices"][0]
        article += choice["message"]["content"]
        finish_reason = choice.get("finish_reason", "")
        usage = response.get("usage", {})
        total_input_tokens += usage.get("prompt_tokens", 0)
        total_output_tokens += usage.get("completion_tokens", 0)
        print(f"  续写完成 (finish_reason={finish_reason})")

    # 输出
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(article, encoding="utf-8")

    print(f"\n文章已生成: {output_path}")
    print(f"Token: 输入 {total_input_tokens}, "
          f"输出 {total_output_tokens}, "
          f"总计 {total_input_tokens + total_output_tokens}")


# --------------------------------------------------------------------------- #
#  主入口
# --------------------------------------------------------------------------- #

def main():
    parser = argparse.ArgumentParser(
        description="文章生成（提示词 + MCP 知识图谱 + DeepSeek API）",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("--prompt", "-p", required=True,
                        help="提示词 md 文件路径")
    parser.add_argument("--client-id", required=True,
                        help="客户 ID (如 songliangtest_8_13_6)")
    parser.add_argument("--mcp-url",
                        default="http://192.168.77.187:8233/mcp",
                        help="Neo4j MCP server HTTP 地址")
    parser.add_argument("--output", "-o", default="output.md",
                        help="输出文件路径 (默认 output.md)")
    parser.add_argument("--model",
                        help="DeepSeek 模型名 (默认从环境变量读取)")
    parser.add_argument("--max-tokens", type=int, default=16384,
                        help="最大生成 token 数 (默认 16384)")
    parser.add_argument("--temperature", type=float, default=0.7,
                        help="生成温度 (默认 0.7)")
    args = parser.parse_args()

    global MCP_URL
    MCP_URL = args.mcp_url

    generate_article(
        args.prompt, args.client_id, args.output,
        args.model, args.max_tokens, args.temperature
    )


if __name__ == "__main__":
    main()

#!/usr/bin/env python
"""测试爬取数据 MCP Server 的检索功能。

SSE 传输协议流程:
  1. GET /sse → 建立长连接，收到 endpoint 事件（含 session_id）
  2. POST /messages/?session_id=xxx → 发送 JSON-RPC 请求
  3. 响应通过 SSE 流返回

用法:
  python test_crawl_mcp.py
  python test_crawl_mcp.py --url http://192.168.77.187:8266/sse
  python test_crawl_mcp.py --query "国际短信资费" --model baidu
"""

import argparse
import base64
import http.client
import json
import queue
import sys
import threading
import time
import uuid
from urllib.parse import urlparse


# --------------------------------------------------------------------------- #
#  SSE MCP Client                                                              #
# --------------------------------------------------------------------------- #

class SSEMCPClient:
    """SSE 传输的 MCP 客户端。

    内部用线程维持 SSE 长连接，POST 请求和响应通过队列同步。
    """

    def __init__(self, sse_url: str, auth: str | None = None):
        parsed = urlparse(sse_url)
        self.host = parsed.hostname
        self.port = parsed.port or 80
        self.sse_path = parsed.path or "/sse"
        self.auth = auth
        self.messages_path: str | None = None
        self._sse_conn: http.client.HTTPConnection | None = None
        self._responses: dict[str, queue.Queue] = {}
        self._stop = False
        self._thread: threading.Thread | None = None

    def connect(self, timeout_s: float = 10.0):
        """建立 SSE 连接，等待 endpoint 事件。"""
        print(f"连接 SSE: {self.host}:{self.port}{self.sse_path}")

        self._sse_conn = http.client.HTTPConnection(self.host, self.port, timeout=300)
        headers = {"Accept": "text/event-stream", "Cache-Control": "no-cache"}
        if self.auth:
            headers["Authorization"] = self.auth
        self._sse_conn.request("GET", self.sse_path, headers=headers)
        resp = self._sse_conn.getresponse()

        if resp.status != 200:
            body = resp.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"SSE 连接失败: HTTP {resp.status} {body[:200]}")

        # 后台线程读 SSE 流
        self._thread = threading.Thread(target=self._read_loop, args=(resp,), daemon=True)
        self._thread.start()

        # 等 endpoint 事件
        waited = 0.0
        while not self.messages_path and waited < timeout_s:
            time.sleep(0.1)
            waited += 0.1

        if not self.messages_path:
            raise RuntimeError(f"等待 endpoint 超时 ({timeout_s}s)")
        print(f"  会话端点: {self.messages_path}")

    def _read_loop(self, resp: http.client.HTTPResponse):
        """后台线程：逐行读 SSE 流，分发响应到队列。"""
        event_type = None
        data_lines = []

        while not self._stop:
            try:
                raw_line = resp.readline()
            except Exception:
                break
            if not raw_line:
                break

            line = raw_line.decode("utf-8", errors="replace").rstrip("\r\n")

            if line == "":
                # 空行 = 事件边界
                if event_type or data_lines:
                    data = "\n".join(data_lines)
                    self._handle_event(event_type, data)
                event_type = None
                data_lines = []
            elif line.startswith("event:"):
                event_type = line[6:].strip()
            elif line.startswith("data:"):
                data_lines.append(line[5:].strip())
            elif line.startswith(":"):
                # SSE comment/ping, 忽略
                pass

    def _handle_event(self, event_type: str | None, data: str):
        """处理一个完整的 SSE 事件。"""
        if event_type == "endpoint":
            self.messages_path = data
            return

        if data:
            try:
                obj = json.loads(data)
                req_id = obj.get("id")
                if req_id and req_id in self._responses:
                    self._responses[req_id].put(obj)
            except json.JSONDecodeError:
                pass

    def call(self, method: str, params: dict | None = None, timeout_s: float = 120) -> dict:
        """发送 JSON-RPC 请求，等待并返回 result。"""
        req_id = str(uuid.uuid4())
        body = {"jsonrpc": "2.0", "id": req_id, "method": method}
        if params:
            body["params"] = params

        q: queue.Queue = queue.Queue()
        self._responses[req_id] = q

        # POST 到 messages 端点
        post_conn = http.client.HTTPConnection(self.host, self.port, timeout=timeout_s)
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        }
        if self.auth:
            headers["Authorization"] = self.auth

        post_data = json.dumps(body)
        post_conn.request("POST", self.messages_path, body=post_data, headers=headers)
        post_resp = post_conn.getresponse()
        post_resp.read()  # 消费 202 Accepted
        post_conn.close()

        # 等 SSE 流返回响应
        try:
            result = q.get(timeout=timeout_s)
        except queue.Empty:
            result = {"error": f"等待响应超时 ({timeout_s}s)"}
        finally:
            self._responses.pop(req_id, None)

        if "error" in result and "result" not in result:
            print(f"  MCP error: {result['error']}")
            return {}
        return result.get("result", {})

    def close(self):
        self._stop = True
        if self._sse_conn:
            try:
                self._sse_conn.close()
            except Exception:
                pass


# --------------------------------------------------------------------------- #
#  测试函数                                                                     #
# --------------------------------------------------------------------------- #

def init_session(client: SSEMCPClient):
    print("\n=== 初始化 MCP 会话 ===")
    result = client.call("initialize", {
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {"name": "crawl-mcp-tester", "version": "1.0.0"},
    })
    if result:
        info = result.get("serverInfo", {})
        print(f"  服务器: {info.get('name', '?')} v{info.get('version', '?')}")
        print(f"  协议版本: {result.get('protocolVersion', '?')}")


def list_tools(client: SSEMCPClient):
    print("\n=== 可用工具 ===")
    result = client.call("tools/list")
    tools = result.get("tools", []) if result else []
    for tool in tools:
        desc = tool.get("description", "")
        # 只取第一行
        if desc:
            desc = desc.split("\n")[0][:80]
        print(f"  {tool['name']}: {desc}")
    return tools


def call_tool(client: SSEMCPClient, name: str, arguments: dict) -> str:
    result = client.call("tools/call", {"name": name, "arguments": arguments})
    if isinstance(result, dict) and "content" in result:
        texts = []
        for item in result["content"]:
            if isinstance(item, dict) and "text" in item:
                texts.append(item["text"])
            else:
                texts.append(str(item))
        return "\n".join(texts)
    return json.dumps(result, ensure_ascii=False, indent=2)


def test_list_crawl(client: SSEMCPClient, company: str):
    print(f"\n{'='*60}")
    print(f"测试 list_crawl  (company={company})")
    print(f"{'='*60}")

    raw = call_tool(client, "list_crawl", {"company": company})
    try:
        data = json.loads(raw)
        if "error" in data:
            print(f"  错误: {data['error']}")
            return

        print(f"  Collection: {data.get('collection', '?')}")
        print(f"  总数据量: {data.get('total_count', 0)}")

        dates = data.get("dates", {})
        if dates:
            print(f"  日期分布:")
            for d, count in sorted(dates.items()):
                print(f"    {d}: {count} 条")

        models = data.get("models", {})
        if models:
            print(f"  模型分布:")
            for m, count in sorted(models.items()):
                print(f"    {m}: {count} 条")

        fact_types = data.get("fact_types", {})
        if fact_types:
            print(f"  事实类型分布:")
            for ft, count in sorted(fact_types.items(), key=lambda x: x[1], reverse=True):
                print(f"    {ft}: {count} 条")
    except json.JSONDecodeError:
        print(f"  原始返回: {raw[:500]}")


def test_search(client: SSEMCPClient, company: str, query: str,
                model: str | None = None, date: str | None = None,
                hybrid: bool = True, top_k: int = 5):
    mode = "混合检索" if hybrid else "纯向量"
    print(f"\n{'='*60}")
    print(f"测试 search_crawl  (mode={mode})")
    print(f"  company={company}")
    print(f"  query={query}")
    if model:
        print(f"  model={model}")
    if date:
        print(f"  date={date}")
    print(f"  top_k={top_k}")
    print(f"{'='*60}")

    arguments = {
        "company": company,
        "query": query,
        "hybrid": hybrid,
        "top_k": top_k,
    }
    if model:
        arguments["model"] = model
    if date:
        arguments["date"] = date

    raw = call_tool(client, "search_crawl", arguments)
    try:
        data = json.loads(raw)
        if "error" in data:
            print(f"  错误: {data['error']}")
            return

        count = data.get("result_count", 0)
        ret_mode = data.get("mode", "?")
        print(f"  检索模式: {ret_mode}")
        print(f"  返回结果: {count} 条\n")

        for i, item in enumerate(data.get("results", [])):
            print(f"[{i+1}] ", end="")
            if ret_mode == "hybrid":
                print(f"RRF={item.get('rrf_score', 0)}  "
                      f"向量rank={item.get('vec_rank', -1)}  "
                      f"BM25rank={item.get('bm25_rank', -1)}")
                print(f"     向量分={item.get('vec_score', 0)}  "
                      f"BM25分={item.get('bm25_score', 0)}")
            else:
                print(f"向量分={item.get('vec_score', 0)}")

            print(f"     模型: {item.get('model', '')}  日期: {item.get('date', '')}")
            print(f"     类型: {item.get('fact_type', '')} / {item.get('fact_sub_type', '')}")
            print(f"     情感: {item.get('sentiment', '')}  证据: {item.get('evidence_level', '')}")
            print(f"     标签: {item.get('tags', '')}")
            text = item.get("slice_text", "")
            print(f"     内容: {text[:150]}{'...' if len(text) > 150 else ''}")
            print("-" * 50)
    except json.JSONDecodeError:
        print(f"  原始返回: {raw[:500]}")


# --------------------------------------------------------------------------- #
#  入口                                                                         #
# --------------------------------------------------------------------------- #

def main():
    parser = argparse.ArgumentParser(description="测试爬取数据 MCP Server (SSE)")
    parser.add_argument("--url", default="http://192.168.77.187:8266/sse",
                        help="MCP SSE 端点")
    parser.add_argument("--company", default="songliang", help="公司名称")
    parser.add_argument("--query", default="短信验证码", help="搜索关键词")
    parser.add_argument("--model", help="按模型过滤 (baidu/doubao/ds)")
    parser.add_argument("--date", help="按日期过滤 (如 2026-08-07)")
    parser.add_argument("--top-k", type=int, default=5, help="返回数量")
    parser.add_argument("--no-hybrid", action="store_true", help="禁用混合检索，只用纯向量")
    parser.add_argument("--auth", help="Basic Auth (如 neo4j:zhangxun123)")
    args = parser.parse_args()

    auth = None
    if args.auth:
        auth = "Basic " + base64.b64encode(args.auth.encode()).decode()

    client = SSEMCPClient(args.url, auth)
    try:
        # 1. 建立 SSE 连接
        client.connect()

        # 2. 初始化会话
        init_session(client)

        # 3. 列出工具
        list_tools(client)

        # 4. 测试 list_crawl
        test_list_crawl(client, args.company)

        # 5. 测试纯向量搜索
        test_search(client, args.company, args.query,
                    model=args.model, date=args.date,
                    hybrid=False, top_k=args.top_k)

        # 6. 测试混合检索
        test_search(client, args.company, args.query,
                    model=args.model, date=args.date,
                    hybrid=True, top_k=args.top_k)

        print("\n测试完成。")
    finally:
        client.close()


if __name__ == "__main__":
    main()

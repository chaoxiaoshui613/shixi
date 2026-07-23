"""测试 LLM API 是否可用."""
import json
import urllib.request
import urllib.error
import sys


def test_llm_api(base_url, api_key, model, messages=None):
    if messages is None:
        messages = [{"role": "user", "content": "Say hello in one word."}]

    url = f"{base_url.rstrip('/')}/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }
    body = json.dumps({
        "model": model,
        "messages": messages,
        "max_tokens": 50,
        "temperature": 0,
    }).encode()

    req = urllib.request.Request(url, data=body, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read())
            content = result["choices"][0]["message"]["content"]
            usage = result.get("usage", {})
            print("完整返回结构:")
            print(json.dumps(result, indent=2, ensure_ascii=False))
            print(f"[OK] 模型: {model}")
            print(f"回复: {content}")
            print(f"Tokens: {json.dumps(usage)}")
            return True
    except urllib.error.HTTPError as e:
        print(f"[FAIL] HTTP {e.code}: {e.read().decode()}")
    except urllib.error.URLError as e:
        print(f"[FAIL] 连接失败: {e.reason}")
    except Exception as e:
        print(f"[FAIL] 未知错误: {e}")
    return False


if __name__ == "__main__":
    cfg = {
        "url": "http://192.168.77.99:3000",
        "key": "sk-llE8aJO9HFVogbBgab8cyWVFDuDIrw8PUxxXyI5w9n7IHbIP",
        "model": "deepseek-v4-flash",
    }
    ok = test_llm_api(cfg["url"], cfg["key"], cfg["model"])
    sys.exit(0 if ok else 1)
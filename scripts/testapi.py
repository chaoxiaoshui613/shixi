"""测试 LLM API 是否可用."""
import json
import urllib.request
import urllib.error
import sys


def test_llm_api(base_url, api_key, model, messages=None, max_tokens=1000):
    url = f"{base_url.rstrip('/')}/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }
    body = json.dumps({
        "model": model,
        "messages": messages or [{"role": "user", "content": "Say hello in one word."}],
        "max_tokens": max_tokens,
        "temperature": 0,
    }).encode()

    req = urllib.request.Request(url, data=body, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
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
        "key": "sk-ITCeufOZgTvzifZXb2AnFGk8PZfG66RREPkammk1UGckj0c0",
        "model": "deepseek-v4-flash",
    }

    print(f"模型: {cfg['model']}")
    print("-" * 60)

    ok = test_llm_api(cfg["url"], cfg["key"], cfg["model"])
    sys.exit(0 if ok else 1)

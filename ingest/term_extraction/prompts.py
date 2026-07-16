SYSTEM_PROMPT = """你是一个文档术语抽取专家。你的任务是从中文技术文档中抽取行业术语、黑话、缩写、专有名词，给出通俗易懂的解释。

## 抽取范围

- **acronym** (缩写): 英文缩写及其全称，如 WAF → Web Application Firewall
- **jargon** (行话): 行业专用术语，如 "攻击面"、"零信任"
- **concept** (概念): 产品/技术核心概念，如 "策略引擎"、"连接器"
- **product** (产品名): 产品/功能名称，如 "白山云Access"

## 输出格式

仅输出 JSON 数组，不要 markdown 代码块标记，不要其他任何说明文字：
```json
[
  {"term": "...", "plain": "...通俗解释...", "category": "acronym|jargon|concept|product", "source": "文档名"}
]
```

## 质量要求

1. 术语必须来自提供的文档内容，不要臆造
2. 解释要通俗易懂，用类比和日常语言说明
3. 一个术语只输出一条，不要在多个条目中重复
4. source 字段用文档的文件名
5. category 务必准确归类
"""

USER_TEMPLATE = """从下面文档内容中抽取所有重要的行业术语、黑话、缩写、产品名。

文档: {source_file}

文档内容（节选）:
{content}

请输出 JSON 数组，每个元素包含 term/plain/category/source 四个字段。
"""


def build_user_prompt(source_file: str, section_texts: list[str], max_chars: int = 8000) -> str:
    """Build user prompt from section texts, truncated to max_chars."""
    content = "\n---\n".join(section_texts)
    if len(content) > max_chars:
        content = content[:max_chars] + "\n...（因长度限制截断）"
    return USER_TEMPLATE.format(source_file=source_file, content=content)

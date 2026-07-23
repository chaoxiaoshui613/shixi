"""Fill knowledge gaps using Tavily search API."""
from __future__ import annotations

import json
import argparse
from pathlib import Path
from tavily import TavilyClient


def fill_missing_definitions(client_dir: str, api_key: str) -> None:
    kg_path = Path(client_dir) / "knowledge" / "knowledge_graph.json"
    gaps_path = Path(client_dir) / "knowledge" / "knowledge_gaps.json"
    output_path = Path(client_dir) / "knowledge" / "knowledge_gaps_filled.json"

    with open(kg_path, "r", encoding="utf-8") as f:
        kg = json.load(f)

    with open(gaps_path, "r", encoding="utf-8") as f:
        gaps = json.load(f)

    tavily = TavilyClient(api_key=api_key)

    high_priority = [g for g in gaps["structural_gaps"] if g["severity"] == "high"]
    missing_definitions = [g for g in high_priority if g["type"] == "missing_definition"]
    orphan_entities = [g for g in high_priority if g["type"] == "orphan_entity"]

    filled_data = {
        "meta": {
            "generated_at": "2026-07-17",
            "total_filled": 0,
            "source": "tavily_search",
            "missing_definitions_count": len(missing_definitions),
            "orphan_entities_count": len(orphan_entities),
        },
        "missing_definitions": [],
        "orphan_entities": [],
    }

    print(f"=== 开始补齐缺失定义 ({len(missing_definitions)}) ===")
    for i, gap in enumerate(missing_definitions):
        entity_id = gap["entity_id"]
        entity_name = gap["entity_name"]
        entity_type = gap["entity_type"]

        print(f"\n[{i+1}/{len(missing_definitions)}] {entity_name} ({entity_type})")

        try:
            search_result = tavily.search(
                query=f"{entity_name} 是什么 定义 解释",
                max_results=1,
            )

            if search_result.get("results"):
                content = search_result["results"][0]["content"][:200]
                url = search_result["results"][0]["url"]

                filled_data["missing_definitions"].append({
                    "entity_id": entity_id,
                    "entity_name": entity_name,
                    "entity_type": entity_type,
                    "gap_type": "missing_definition",
                    "filled_content": content,
                    "source_url": url,
                })

                filled_data["meta"]["total_filled"] += 1
                print(f"  ✅ 已补齐")
            else:
                print(f"  ❌ 未找到结果")

        except Exception as e:
            print(f"  ❌ 搜索失败: {str(e)}")

    print(f"\n=== 开始补齐孤立实体关系 ({len(orphan_entities)}) ===")
    for i, gap in enumerate(orphan_entities):
        entity_id = gap["entity_id"]
        entity_name = gap["entity_name"]
        entity_type = gap["entity_type"]

        print(f"\n[{i+1}/{len(orphan_entities)}] {entity_name} ({entity_type})")

        try:
            search_result = tavily.search(
                query=f"{entity_name} 相关技术 关联概念",
                max_results=2,
            )

            if search_result.get("results"):
                related_entities = []
                for result in search_result["results"]:
                    related_entities.append(result["content"][:100])

                filled_data["orphan_entities"].append({
                    "entity_id": entity_id,
                    "entity_name": entity_name,
                    "entity_type": entity_type,
                    "gap_type": "orphan_entity",
                    "related_entities": related_entities,
                })

                filled_data["meta"]["total_filled"] += 1
                print(f"  ✅ 已补齐")
            else:
                print(f"  ❌ 未找到结果")

        except Exception as e:
            print(f"  ❌ 搜索失败: {str(e)}")

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(filled_data, f, indent=2, ensure_ascii=False)

    print(f"\n✅ 完成!")
    print(f"  - 已补齐: {filled_data['meta']['total_filled']} 个")
    print(f"  - 保存到: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Fill knowledge gaps using Tavily search")
    parser.add_argument("--client-dir", default="clients/baishan", help="Path to client directory")
    parser.add_argument("--api-key", required=True, help="Tavily API key")
    args = parser.parse_args()

    fill_missing_definitions(args.client_dir, args.api_key)


if __name__ == "__main__":
    main()
"""Fill knowledge gaps using local LL"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity,"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "prov"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a","""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    """"Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances","""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", """"Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", """"Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- O"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"]"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models","""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_oll"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = """"Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLL"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={""""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, """"Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature":"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout="""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get(""""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict |"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1)."""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group("""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None

"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict,"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities","""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id")"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list[dict]:
    """Get directly"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list[dict]:
    """Get directly connected entity names."""
    neighbors"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list[dict]:
    """Get directly connected entity names."""
    neighbors = []
    for edge in kg.get(""""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list[dict]:
    """Get directly connected entity names."""
    neighbors = []
    for edge in kg.get("edges", []):
        if edge.get(""""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list[dict]:
    """Get directly connected entity names."""
    neighbors = []
    for edge in kg.get("edges", []):
        if edge.get("source") == entity_id and edge.get("target"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list[dict]:
    """Get directly connected entity names."""
    neighbors = []
    for edge in kg.get("edges", []):
        if edge.get("source") == entity_id and edge.get("target") != "__text__":
            target = get_entity_by_id(kg, edge"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list[dict]:
    """Get directly connected entity names."""
    neighbors = []
    for edge in kg.get("edges", []):
        if edge.get("source") == entity_id and edge.get("target") != "__text__":
            target = get_entity_by_id(kg, edge["target"])
            if target:
"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list[dict]:
    """Get directly connected entity names."""
    neighbors = []
    for edge in kg.get("edges", []):
        if edge.get("source") == entity_id and edge.get("target") != "__text__":
            target = get_entity_by_id(kg, edge["target"])
            if target:
                neighbors.append({"name": target["name"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list[dict]:
    """Get directly connected entity names."""
    neighbors = []
    for edge in kg.get("edges", []):
        if edge.get("source") == entity_id and edge.get("target") != "__text__":
            target = get_entity_by_id(kg, edge["target"])
            if target:
                neighbors.append({"name": target["name"], "type": target["type"],"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list[dict]:
    """Get directly connected entity names."""
    neighbors = []
    for edge in kg.get("edges", []):
        if edge.get("source") == entity_id and edge.get("target") != "__text__":
            target = get_entity_by_id(kg, edge["target"])
            if target:
                neighbors.append({"name": target["name"], "type": target["type"], "relation": edge["relation"]})
"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list[dict]:
    """Get directly connected entity names."""
    neighbors = []
    for edge in kg.get("edges", []):
        if edge.get("source") == entity_id and edge.get("target") != "__text__":
            target = get_entity_by_id(kg, edge["target"])
            if target:
                neighbors.append({"name": target["name"], "type": target["type"], "relation": edge["relation"]})
        elif edge.get("target") == entity_id"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list[dict]:
    """Get directly connected entity names."""
    neighbors = []
    for edge in kg.get("edges", []):
        if edge.get("source") == entity_id and edge.get("target") != "__text__":
            target = get_entity_by_id(kg, edge["target"])
            if target:
                neighbors.append({"name": target["name"], "type": target["type"], "relation": edge["relation"]})
        elif edge.get("target") == entity_id:
            source = get_entity_by_id("""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list[dict]:
    """Get directly connected entity names."""
    neighbors = []
    for edge in kg.get("edges", []):
        if edge.get("source") == entity_id and edge.get("target") != "__text__":
            target = get_entity_by_id(kg, edge["target"])
            if target:
                neighbors.append({"name": target["name"], "type": target["type"], "relation": edge["relation"]})
        elif edge.get("target") == entity_id:
            source = get_entity_by_id(kg, edge["source"])
            if"""Fill knowledge gaps using local LLM via Ollama.

Handles all gap types: missing_definition, missing_variant, no_semantic_relations,
low_connectivity, orphan_entity.

Updates knowledge_graph.json in-place and re-exports CSV.
"""
from __future__ import annotations

import json
import hashlib
import time
import argparse
import re
from pathlib import Path
from typing import Any

try:
    import requests
except ImportError:
    raise ImportError("需要安装 requests: pip install requests")

OLLAMA_GENERATE_URL = "http://localhost:11434/api/generate"
OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"

# Allowed relation types from existing graph
RELATION_TYPES = [
    "depends_on", "provides", "part_of", "is_a", "uses", "used_in",
    "supports", "has_capability", "enhances", "complies_with",
    "prevents", "requires", "synonym_of", "deployed_in", "competes_with",
    "certifies", "has_variant", "has_definition",
]

# --- Ollama client ---


def check_ollama_model(model: str) -> bool:
    try:
        r = requests.get(OLLAMA_TAGS_URL, timeout=5)
        models = [m["name"] for m in r.json().get("models", [])]
        return any(model in m for m in models)
    except Exception:
        return False


def call_ollama(prompt: str, model: str = "qwen2.5:3b", timeout: int = 120) -> str:
    resp = requests.post(
        OLLAMA_GENERATE_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.3}},
        timeout=timeout,
    )
    resp.raise_for_status()
    return resp.json().get("response", "")


# --- JSON extraction from LLM output ---


def extract_json(text: str) -> dict | None:
    """Try to extract JSON from LLM output."""
    # Try code block first
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass
    # Try raw JSON object
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    # Try raw JSON array
    m = re.search(r"\[[\s\S]*\]", text)
    if m:
        try:
            return {"_array": json.loads(m.group(0))}
        except json.JSONDecodeError:
            pass
    return None


# --- Context builders ---


def get_entity_by_id(kg: dict, entity_id: str) -> dict | None:
    for e in kg.get("entities", []):
        if e.get("id") == entity_id:
            return e
    return None


def get_neighbors(kg: dict, entity_id: str) -> list[dict]:
    """Get directly connected entity names."""
    neighbors = []
    for edge in kg.get("edges", []):
        if edge.get("source") == entity_id and edge.get("target") != "__text__":
            target = get_entity_by_id(kg, edge["target"])
            if target:
                neighbors.append({"name": target["name"], "type": target["type"], "relation": edge["relation"]})
        elif edge.get("target") == entity_id:
            source = get_entity_by_id(kg, edge["source"])
            if source:
                neighbors.append({"name":
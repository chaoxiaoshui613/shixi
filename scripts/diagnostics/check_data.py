import json
import csv
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]

# 检查 knowledge_graph.json 结构
with open(ROOT_DIR / 'clients/baishan/knowledge/knowledge_graph.json', 'r', encoding='utf-8') as f:
    kg = json.load(f)
print('=== knowledge_graph.json ===')
print('实体数:', len(kg.get('entities', [])))
print('关系数:', len(kg.get('edges', [])))
if kg.get('entities'):
    print('实体字段:', list(kg['entities'][0].keys()))
if kg.get('edges'):
    print('关系字段:', list(kg['edges'][0].keys()))

# 检查 CSV 文件
print('\n=== entities.csv ===')
with open(ROOT_DIR / 'clients/baishan/knowledge/import/entities.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    header = next(reader)
    print('表头:', header)
    row1 = next(reader)
    print('示例行:', dict(zip(header, row1)))

print('\n=== edges.csv ===')
with open(ROOT_DIR / 'clients/baishan/knowledge/import/edges.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    header = next(reader)
    print('表头:', header)
    row1 = next(reader)
    print('示例行:', dict(zip(header, row1)))

# 检查 knowledge_gaps.json 结构
print('\n=== knowledge_gaps.json ===')
with open(ROOT_DIR / 'clients/baishan/knowledge/knowledge_gaps.json', 'r', encoding='utf-8') as f:
    gaps = json.load(f)
print('元数据:', gaps.get('meta', {}))
if gaps.get('structural_gaps'):
    print('缺口字段:', list(gaps['structural_gaps'][0].keys()))

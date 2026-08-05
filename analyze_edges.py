import csv
from pathlib import Path

# 自动定位项目根目录（脚本在 scripts/ 下）
ROOT_DIR = Path(__file__).resolve().parent.parent

entities = set()
with open(ROOT_DIR / 'clients/baishan/knowledge/import/entities.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        entities.add(row['id'])

missing_target = []
missing_source = []
all_edges = []

with open(ROOT_DIR / 'clients/baishan/knowledge/import/edges.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        all_edges.append(row)
        if row['target'] not in entities:
            missing_target.append(row)
        if row['source'] not in entities:
            missing_source.append(row)

print(f'实体总数: {len(entities)}')
print(f'关系总数: {len(all_edges)}')
print(f'目标节点不存在的关系: {len(missing_target)}')
print(f'源节点不存在的关系: {len(missing_source)}')

print('\n目标节点不存在的示例:')
for r in missing_target[:10]:
    print(f'  {r["source"]} --{r["relation"]}--> {r["target"]}')

print('\n不存在的目标节点列表:')
missing_target_ids = set(r['target'] for r in missing_target)
for tid in sorted(missing_target_ids):
    count = sum(1 for r in missing_target if r['target'] == tid)
    print(f'  {tid}: {count} 个关系指向它')

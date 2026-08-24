"""交互式 Neo4j client_id 管理工具。

功能:
  1. 列出所有 client_id 及其实体/关系数
  2. 交互式选择要删除的 client_id（支持多选、批量筛选）
  3. 删除前二次确认，防止误删

用法:
  python delete_clients.py            # 交互式菜单
  python delete_clients.py list       # 仅列出
  python delete_clients.py delete CID1 CID2  # 命令行直接删
"""
from __future__ import annotations

import sys
from neo4j import GraphDatabase

URI = "bolt://192.168.77.187:7687"
USER = "neo4j"
PASSWORD = "zhangxun123"


# --------------------------------------------------------------------------- #
#  Neo4j 操作
# --------------------------------------------------------------------------- #

def get_driver():
    return GraphDatabase.driver(URI, auth=(USER, PASSWORD))


def list_clients() -> list[dict]:
    """返回 [{client_id, entities, relations}, ...] 按实体数降序。"""
    driver = get_driver()
    with driver.session() as s:
        records = list(s.run("""
            MATCH (n:Entity)
            WITH n.client_id AS cid, count(n) AS ent
            OPTIONAL MATCH ()-[r]->() WHERE r.client_id = cid
            WITH cid, ent, count(r) AS rel
            RETURN cid, ent, rel
            ORDER BY ent DESC
        """))
    driver.close()
    return [
        {"client_id": r["cid"], "entities": r["ent"], "relations": r["rel"]}
        for r in records
    ]


def delete_client(client_id: str) -> tuple[int, int]:
    """删除指定 client_id 的所有实体和关系，返回 (删掉的实体数, 删掉的关系数)。"""
    driver = get_driver()
    with driver.session() as s:
        ent_count = s.run(
            "MATCH (n:Entity {client_id: $cid}) RETURN count(n) AS c",
            cid=client_id,
        ).single()["c"]
        rel_count = s.run(
            "MATCH ()-[r]->() WHERE r.client_id = $cid RETURN count(r) AS c",
            cid=client_id,
        ).single()["c"]

        # 先删关系再删实体
        s.run("MATCH ()-[r]->() WHERE r.client_id = $cid DELETE r", cid=client_id)
        s.run("MATCH (n:Entity {client_id: $cid}) DELETE n", cid=client_id)
    driver.close()
    return ent_count, rel_count


# --------------------------------------------------------------------------- #
#  交互式菜单
# --------------------------------------------------------------------------- #

def print_table(clients: list[dict], numbered: bool = True):
    """打印 client_id 列表表格。"""
    print(f"\n{'#':>3s}  {'client_id':45s} {'实体':>6s} {'关系':>6s}")
    print("-" * 66)
    for i, c in enumerate(clients, 1):
        cid = c["client_id"] if c["client_id"] else "(None/空)"
        print(f"{i:3d}  {cid:45s} {c['entities']:6d} {c['relations']:6d}")
    total_ent = sum(c["entities"] for c in clients)
    total_rel = sum(c["relations"] for c in clients)
    print("-" * 66)
    print(f"     {'合计':45s} {total_ent:6d} {total_rel:6d}\n")


def interactive_delete():
    """交互式选择并删除 client_id。"""
    clients = list_clients()
    print(f"\n当前共 {len(clients)} 个 client_id：")
    print_table(clients)

    while True:
        print("=" * 66)
        print("操作选项:")
        print("  输入序号删除（逗号分隔，如 1,3,5）")
        print("  all       — 删除全部（危险！）")
        print("  filter X  — 筛选包含 X 的 client_id")
        print("  test      — 筛选疑似测试数据（test/songliangtest/merged/None）")
        print("  refresh   — 刷新列表")
        print("  q         — 退出")
        print("-" * 66)

        choice = input("请输入操作: ").strip()

        if not choice or choice.lower() == "q":
            print("退出。")
            break

        if choice.lower() == "refresh":
            clients = list_clients()
            print(f"\n刷新完成，共 {len(clients)} 个 client_id：")
            print_table(clients)
            continue

        if choice.lower() == "all":
            print("\n⚠️  警告：将删除所有 client_id 的全部数据！")
            confirm = input("输入 YES 确认删除全部: ").strip()
            if confirm != "YES":
                print("已取消。")
                continue
            to_delete = clients
        elif choice.lower().startswith("filter "):
            keyword = choice[7:].strip()
            filtered = [c for c in clients if keyword.lower() in (c["client_id"] or "").lower()]
            if not filtered:
                print(f"没有包含 '{keyword}' 的 client_id。")
                continue
            print(f"\n包含 '{keyword}' 的 client_id：")
            print_table(filtered)
            print("输入序号删除（逗号分隔），或输入 a 删除全部筛选结果，q 返回: ")
            sub = input().strip()
            if sub.lower() == "q" or not sub:
                continue
            if sub.lower() == "a":
                to_delete = filtered
            else:
                indices = _parse_indices(sub, len(clients), clients, filtered)
                if not indices:
                    continue
                to_delete = [clients[i] for i in indices]
        elif choice.lower() == "test":
            # 筛选疑似测试数据
            test_keywords = ["test", "songliangtest", "merged", None]
            filtered = []
            for c in clients:
                cid = c["client_id"]
                if cid is None:
                    filtered.append(c)
                elif any(kw in cid.lower() for kw in test_keywords if kw):
                    filtered.append(c)
            if not filtered:
                print("没有疑似测试数据。")
                continue
            print(f"\n疑似测试数据（{len(filtered)} 个）：")
            print_table(filtered)
            print("输入序号删除（逗号分隔），或输入 a 删除全部筛选结果，q 返回: ")
            sub = input().strip()
            if sub.lower() == "q" or not sub:
                continue
            if sub.lower() == "a":
                to_delete = filtered
            else:
                indices = _parse_indices(sub, len(clients), clients, filtered)
                if not indices:
                    continue
                to_delete = [clients[i] for i in indices]
        else:
            # 解析序号
            indices = _parse_indices(choice, len(clients), clients, None)
            if not indices:
                continue
            to_delete = [clients[i] for i in indices]

        # 二次确认
        print(f"\n将删除以下 {len(to_delete)} 个 client_id：")
        print_table(to_delete, numbered=False)
        total_ent = sum(c["entities"] for c in to_delete)
        total_rel = sum(c["relations"] for c in to_delete)
        print(f"共 {total_ent} 个实体、{total_rel} 条关系将被删除。")
        confirm = input("\n输入 YES 确认删除: ").strip()
        if confirm != "YES":
            print("已取消。")
            continue

        # 执行删除
        deleted_ent = 0
        deleted_rel = 0
        for c in to_delete:
            cid = c["client_id"]
            cid_display = cid if cid else "(None/空)"
            try:
                e, r = delete_client(cid) if cid else delete_none_client()
                print(f"  ✅ 已删除 {cid_display}  实体:{e}  关系:{r}")
                deleted_ent += e
                deleted_rel += r
            except Exception as e:
                print(f"  ❌ 删除 {cid_display} 失败: {e}")

        print(f"\n删除完成：共删除 {deleted_ent} 个实体、{deleted_rel} 条关系。")

        # 刷新列表
        clients = list_clients()
        print(f"\n剩余 {len(clients)} 个 client_id：")
        print_table(clients)


def delete_none_client() -> tuple[int, int]:
    """删除 client_id 为 null 的实体和关系。"""
    driver = get_driver()
    with driver.session() as s:
        ent_count = s.run(
            "MATCH (n:Entity) WHERE n.client_id IS NULL RETURN count(n) AS c"
        ).single()["c"]
        rel_count = s.run(
            "MATCH ()-[r]->() WHERE r.client_id IS NULL RETURN count(r) AS c"
        ).single()["c"]
        s.run("MATCH ()-[r]->() WHERE r.client_id IS NULL DELETE r")
        s.run("MATCH (n:Entity) WHERE n.client_id IS NULL DELETE n")
    driver.close()
    return ent_count, rel_count


def _parse_indices(text: str, total: int, clients: list[dict],
                   filtered: list[dict] | None) -> list[int]:
    """解析用户输入的序号，返回 clients 列表的索引列表。"""
    parts = text.replace("，", ",").split(",")
    indices = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        try:
            num = int(p)
            if 1 <= num <= total:
                indices.append(num - 1)
            else:
                print(f"  序号 {num} 超出范围（1-{total}），已跳过。")
        except ValueError:
            print(f"  无法解析 '{p}'，已跳过。")
    if not indices:
        print("  没有有效的序号。")
    return indices


# --------------------------------------------------------------------------- #
#  命令行模式
# --------------------------------------------------------------------------- #

def main():
    if len(sys.argv) < 2:
        interactive_delete()
    elif sys.argv[1] == "list":
        clients = list_clients()
        print_table(clients)
    elif sys.argv[1] == "delete":
        cids = sys.argv[2:]
        if not cids:
            print("请指定要删除的 client_id。")
            return
        print(f"将删除 {len(cids)} 个 client_id: {', '.join(cids)}")
        confirm = input("输入 YES 确认: ").strip()
        if confirm != "YES":
            print("已取消。")
            return
        for cid in cids:
            try:
                e, r = delete_client(cid)
                print(f"  ✅ 已删除 {cid}  实体:{e}  关系:{r}")
            except Exception as e:
                print(f"  ❌ 删除 {cid} 失败: {e}")
        print("\n删除完成，剩余 client_id:")
        print_table(list_clients())
    elif sys.argv[1] == "delete-none":
        """删除 client_id 为 null 的数据。"""
        confirm = input("将删除所有 client_id 为 null 的实体，输入 YES 确认: ").strip()
        if confirm != "YES":
            print("已取消。")
            return
        e, r = delete_none_client()
        print(f"✅ 已删除 null client_id  实体:{e}  关系:{r}")
    else:
        print(f"未知命令: {sys.argv[1]}")
        print("用法:")
        print("  python delete_clients.py             # 交互式菜单")
        print("  python delete_clients.py list        # 列出所有")
        print("  python delete_clients.py delete CID1 CID2  # 直接删除")
        print("  python delete_clients.py delete-none  # 删除 null client_id")


if __name__ == "__main__":
    main()

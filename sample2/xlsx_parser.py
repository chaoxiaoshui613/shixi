"""
xlsx解析器
职责：把.xlsx文件解析成结构化的 tables（每个sheet视为一张表）
客户经常把参数表、竞品对比表单独用Excel给，不会有章节标题结构，
所以这里不产出sections，只产出tables，每个sheet对应一个table。

设计取舍：
- 只读值(data_only=True)，不解析公式本身，只要计算结果，避免下游拿到 "=A1*B1" 这种无意义字符串
- 合并单元格：openpyxl读取时，非左上角单元格值是None，这里做了向前填充(前向合并值)，
  避免下游看到大片None误以为数据缺失。是否需要这个行为要看你的表格风格，
  如果客户的sheet不是"合并单元格表头"这种典型财务/参数表风格，可以关掉 fill_merged=False
- 空sheet/空行会被跳过，不写入tables，减少下游噪音
"""
import openpyxl


def _fill_merged_cells(ws):
    """把合并单元格区域的值，广播填充到区域内所有单元格，方便按行读取时不出现None空洞"""
    merged_value_map = {}
    for merged_range in ws.merged_cells.ranges:
        top_left = ws.cell(merged_range.min_row, merged_range.min_col).value
        for row in range(merged_range.min_row, merged_range.max_row + 1):
            for col in range(merged_range.min_col, merged_range.max_col + 1):
                merged_value_map[(row, col)] = top_left
    return merged_value_map


def _sheet_to_rows(ws, fill_merged: bool = True):
    merged_map = _fill_merged_cells(ws) if fill_merged else {}
    rows = []
    for row_idx, row in enumerate(ws.iter_rows(), start=1):
        row_values = []
        has_content = False
        for col_idx, cell in enumerate(row, start=1):
            value = cell.value
            if value is None and fill_merged:
                value = merged_map.get((row_idx, col_idx))
            if value is not None:
                has_content = True
            row_values.append("" if value is None else str(value).strip())
        if has_content:
            rows.append(row_values)
    return rows


def parse_xlsx(filepath: str, fill_merged: bool = True) -> dict:
    """
    返回:
    {
        "source_file": str,
        "sections": [],   # xlsx本身没有章节文本，保持接口一致返回空列表
        "tables": [{"table_id":..., "sheet_name":..., "rows":[...], "likely_header_row":[...]}]
    }
    """
    wb = openpyxl.load_workbook(filepath, data_only=True)
    tables = []
    table_index = 0

    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        rows = _sheet_to_rows(ws, fill_merged=fill_merged)
        if not rows:
            continue  # 空sheet跳过，不产生噪音数据
        table_index += 1
        tables.append({
            "table_id": f"table_{table_index}",
            "source_file": filepath,
            "sheet_name": sheet_name,
            "rows": rows,
            "likely_header_row": rows[0],
        })

    wb.close()

    return {
        "source_file": filepath,
        "sections": [],
        "tables": tables,
    }

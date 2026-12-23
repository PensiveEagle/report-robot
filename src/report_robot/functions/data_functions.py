import polars


def read_excel_data(excel_path: str) -> polars.DataFrame:
    data = polars.read_excel(excel_path)
    return data


def column_total(data: polars.DataFrame, column_name: str) -> int:
    column_data = data[column_name]
    column_total = int(column_data.sum())

    return column_total

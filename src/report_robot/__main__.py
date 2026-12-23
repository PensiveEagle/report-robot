from .functions.data_functions import read_excel_data, column_total

data = read_excel_data("public/sales_data/north.xlsx")

print(data)
print(column_total(data=data, column_name="Units"))

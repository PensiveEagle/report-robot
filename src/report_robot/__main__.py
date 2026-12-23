import polars

sales = polars.read_excel("public/sales_data/north.xlsx")
print(sales)
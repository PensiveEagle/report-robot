from .functions.data_functions import *

# Constants
DATA_DIRECTORY = "public/sales_data"
CHART_DIRECTORY = "public/charts"

    
data = collate_excel_data(DATA_DIRECTORY)
print(data)

data_with_revenue = add_revenue(data)
print(data_with_revenue)

rev_by_reg = revenue_by_region(data_with_revenue)
print(rev_by_reg)

rev_by_prod = revenue_by_product(data_with_revenue)
print(rev_by_prod)

genrate_bar_chart(x_values=rev_by_reg["Region"], y_values=rev_by_reg["Revenue"], chart_dir=CHART_DIRECTORY, chart_title="Revenue by Region", y_title = "Revenue")
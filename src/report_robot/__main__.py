from .functions.data_functions import *
from .functions.pdf_functions import *
from datetime import date

# Constants
DATA_DIRECTORY = "public/sales_data"
CHART_DIRECTORY = "public/charts"
REPORT_DIRECTORY = "public/reports"

# --------------------
# Collect data
# --------------------
data = collate_excel_data(DATA_DIRECTORY)
data_with_revenue = add_revenue(data)
rev_by_reg = revenue_by_region(data_with_revenue)
rev_by_prod = revenue_by_product(data_with_revenue)
start_date = data_with_revenue["Date"].min()
end_date = data_with_revenue["Date"].max()

# --------------------
# Generate Chart
# --------------------
genrate_bar_chart(x_values=rev_by_reg["Region"], y_values=rev_by_reg["Revenue"], chart_dir=CHART_DIRECTORY, chart_title=f"Revenue by Region - {start_date} to {end_date}", y_title = "Revenue")

chart_filename = f"Revenue by Region - {start_date} to {end_date}"
chart_filepath = f"{CHART_DIRECTORY}/{chart_filename.lower().replace(" ", "_")}.png"

# --------------------
# Generate content
# --------------------
report_title = f"Sales Report: {start_date:%d %b} to {end_date:%d %b %Y}"
report_subtitle = f"Created on {date.today():%d %b %Y} by the Report Robot"

# --------------------
# Create PDF Report
# --------------------
pdf_report = setup_pdf_doc()

# Add title
pdf_report.set_font(style="B")
pdf_report.cell(text=report_title, new_x="LMARGIN", new_y="NEXT")

# Add subtitle
pdf_report.set_font(size=11)
pdf_report.cell(text=report_subtitle, new_x="LMARGIN", new_y="NEXT")
pdf_report.ln(12)

# Add Revenue by Region
pdf_report.set_font(style="B", size=14)
pdf_report.cell(text="Revenue by Region", new_x="LMARGIN", new_y="NEXT")
pdf_report.ln(2)

pdf_report.set_font(size=11)
with pdf_report.table(text_align=("LEFT", "RIGHT", "RIGHT")) as rev_by_reg_table:
    header_row = rev_by_reg_table.row()
    for name in rev_by_reg.columns:
        header_row.cell(name)
    for region, unit, revenue in rev_by_reg.iter_rows():
        data_row = rev_by_reg_table.row()
        data_row.cell(str(region))
        data_row.cell(str(unit))
        data_row.cell(str(f"${revenue:,.2f}"))
        
pdf_report.ln(8)
        
# Add Revenue by Region Chart
pdf_report.image(name=chart_filepath, h=100, w=pdf_report.epw, keep_aspect_ratio=True)
pdf_report.ln(12)

# Add Revenue by Product
pdf_report.set_font(style="B", size=14)
pdf_report.cell(text="Revenue by Product", new_x="LMARGIN", new_y="NEXT")
pdf_report.ln(2)

pdf_report.set_font(size=11)
with pdf_report.table(text_align=("LEFT", "RIGHT", "RIGHT")) as rev_by_prod_table:
    header_row = rev_by_prod_table.row()
    for name in rev_by_prod.columns:
        header_row.cell(name)
    for product, unit, revenue in rev_by_prod.iter_rows():
        data_row = rev_by_prod_table.row()
        data_row.cell(str(product))
        data_row.cell(str(unit))
        data_row.cell(str(f"${revenue:,.2f}"))
        
pdf_report.ln(12)


# --------------------
# Write PDF Report
# --------------------
write_pdf(pdf=pdf_report, pdf_dir=REPORT_DIRECTORY, filename=f"report_{start_date}_{end_date}")
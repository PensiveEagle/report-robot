import polars
import os
import matplotlib.pyplot

def collate_excel_data(data_filepath: str) -> polars.DataFrame:
    dataframes: list[polars.DataFrame] = []
    files = os.listdir(data_filepath)
    
    for file in files:
        if file.endswith(".xlsx"):
            excel_filepath = data_filepath + "/" + file
            dataframes.append(polars.read_excel(source=excel_filepath))
    
    unioned_dataframe = polars.union(dataframes)
    
    return unioned_dataframe

def add_revenue(dataframe: polars.DataFrame) -> polars.DataFrame:
    dataframe_with_revenue = dataframe.with_columns((polars.col("Units")*polars.col("Unit Price")).alias("Revenue").cast(polars.Float16))
    
    return dataframe_with_revenue

def revenue_by_region(dataframe: polars.DataFrame) -> polars.DataFrame:
    revenue_by_region_dataframe = dataframe.group_by("Region").agg(polars.col("Units", "Revenue").sum()).sort("Revenue", descending=True)
    
    return revenue_by_region_dataframe

def revenue_by_product(dataframe: polars.DataFrame) -> polars.DataFrame:
    revenue_by_product_dataframe = dataframe.group_by("Product").agg(polars.col("Units", "Revenue").sum()).sort("Revenue", descending=True)
    
    return revenue_by_product_dataframe

def genrate_bar_chart(x_values: list | polars.Series, y_values: list | polars.Series,  chart_dir: str, chart_title: str = "Title", x_title: str = "X-Axis", y_title: str = "Y-Axis") -> None:
    os.makedirs(name=chart_dir, exist_ok=True)
    chart_filepath = f"{chart_dir}/{chart_title.lower().replace(" ", "_")}.png"
    
    plot = matplotlib.pyplot.bar(x_values, y_values)
    matplotlib.pyplot.bar_label(plot, fmt="{:,.2f}")
    matplotlib.pyplot.title(chart_title)
    matplotlib.pyplot.ylabel(y_title)
    matplotlib.pyplot.gca().yaxis.set_major_formatter("{x:,.0f}")
    matplotlib.pyplot.gca().spines[["top", "right"]].set_visible(False)
    matplotlib.pyplot.tight_layout()
    
    matplotlib.pyplot.savefig(chart_filepath)

import pandas as pd

file_path = (
    r"C:\Users\Param\Retail-Sales-Analytic"
    r"\data\processed\online_retail_cleaned.csv"
)

df = pd.read_csv(
    file_path,
    dtype={"InvoiceNo": str, "StockCode": str}
)

# Separate identifiable non-merchandise entries
non_merchandise_codes = ["POST", "DOT", "M", "D"]

services = df[
    df["StockCode"].isin(non_merchandise_codes)
]

products = df[
    ~df["StockCode"].isin(non_merchandise_codes)
].copy()

# Product revenue analysis
top_revenue = (
    products.groupby(["StockCode", "Description"])["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# Product quantity analysis
top_quantity = (
    products.groupby(["StockCode", "Description"])["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("========== PRODUCT ANALYSIS ==========")

print("\nNon-merchandise records:", len(services))
print("Merchandise records:", len(products))

print("\nTOP 10 PRODUCTS BY REVENUE")
print(top_revenue)

print("\nTOP 10 PRODUCTS BY QUANTITY")
print(top_quantity)

print("\nProduct analysis completed!")

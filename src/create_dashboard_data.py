
import pandas as pd
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = PROCESSED_DIR

# Input files
sales_file = PROCESSED_DIR / "online_retail_cleaned.csv"
rfm_file = PROCESSED_DIR / "customer_rfm.csv"

# Load cleaned sales data
df = pd.read_csv(
    sales_file,
    dtype={"InvoiceNo": str, "StockCode": str}
)

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("Loaded cleaned sales data:", df.shape)

# 1. Monthly sales summary
df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

monthly_sales = (
    df.groupby("Month")
    .agg(
        Revenue=("Revenue", "sum"),
        Orders=("InvoiceNo", "nunique"),
        Units_Sold=("Quantity", "sum")
    )
    .reset_index()
)

monthly_sales.to_csv(OUTPUT_DIR / "monthly_sales.csv", index=False)


# 2. Country-wise sales summary
country_sales = (
    df.groupby("Country")
    .agg(
        Revenue=("Revenue", "sum"),
        Orders=("InvoiceNo", "nunique"),
        Units_Sold=("Quantity", "sum"),
        Customers=("CustomerID", "nunique")
    )
    .reset_index()
    .sort_values("Revenue", ascending=False)
)

country_sales.to_csv(OUTPUT_DIR / "country_sales.csv", index=False)


# 3. Product-wise sales summary
# Exclude known non-merchandise/service stock codes.
non_merchandise_codes = {"POST", "DOT", "M", "D"}

products = df[~df["StockCode"].isin(non_merchandise_codes)].copy()

product_sales = (
    products.groupby(["StockCode", "Description"])
    .agg(
        Revenue=("Revenue", "sum"),
        Units_Sold=("Quantity", "sum"),
        Orders=("InvoiceNo", "nunique")
    )
    .reset_index()
    .sort_values("Revenue", ascending=False)
)

product_sales.to_csv(OUTPUT_DIR / "product_sales.csv", index=False)


# 4. Customer segment summary
rfm = pd.read_csv(rfm_file)

# Find the segment column
possible_segment_columns = [
    "Segment", "Customer_Segment", "CustomerSegment"
]

segment_column = next(
    (col for col in possible_segment_columns if col in rfm.columns),
    None
)

if segment_column is None:
    raise ValueError(
        "Could not find the customer segment column in customer_rfm.csv. "
        f"Available columns: {list(rfm.columns)}"
    )

customer_segments = (
    rfm.groupby(segment_column)
    .agg(
        Customers=("CustomerID", "nunique"),
        Average_Monetary=("Monetary", "mean")
    )
    .reset_index()
    .rename(columns={segment_column: "Customer_Segment"})
)

customer_segments.to_csv(
    OUTPUT_DIR / "customer_segments.csv", index=False
)


# 5. Overall business KPIs
total_revenue = df["Revenue"].sum()
total_orders = df["InvoiceNo"].nunique()
total_customers = df["CustomerID"].nunique()
total_units = df["Quantity"].sum()

kpis = pd.DataFrame({
    "Metric": [
        "Gross Positive Sales Revenue",
        "Total Orders",
        "Identified Customers",
        "Total Units Sold",
        "Average Order Value"
    ],
    "Value": [
        total_revenue,
        total_orders,
        total_customers,
        total_units,
        total_revenue / total_orders if total_orders else 0
    ]
})

kpis.to_csv(OUTPUT_DIR / "business_kpis.csv", index=False)


# Completion message
print("\nDashboard datasets created successfully!")

for filename in [
    "monthly_sales.csv",
    "country_sales.csv",
    "product_sales.csv",
    "customer_segments.csv",
    "business_kpis.csv"
]:
    print("Created:", OUTPUT_DIR / filename)

print("\nTotal positive-sales revenue: £{:,.2f}".format(total_revenue))
print("Total orders:", total_orders)
print("Identified customers:", total_customers)

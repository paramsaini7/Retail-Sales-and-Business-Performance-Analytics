
import pandas as pd

# Load cleaned data
file_path = (
    r"C:\Users\Param\Retail-Sales-Analytic"
    r"\data\processed\online_retail_cleaned.csv"
)

df = pd.read_csv(
    file_path,
    dtype={"InvoiceNo": str, "StockCode": str}
)

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Customer analysis requires CustomerID
customer_df = df.dropna(subset=["CustomerID"]).copy()

# Reference date: one day after the last transaction
reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

# Calculate RFM metrics
rfm = customer_df.groupby("CustomerID").agg(
    Recency=("InvoiceDate", lambda x:
             (reference_date - x.max()).days),

    Frequency=("InvoiceNo", "nunique"),

    Monetary=("Revenue", "sum")
)

print("========== RFM ANALYSIS ==========")

print("\nTotal identified customers:", len(rfm))

print("\nRFM SUMMARY:")
print(rfm.describe().round(2))

# Rank customers into five groups
rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str) +
    rfm["F_Score"].astype(str) +
    rfm["M_Score"].astype(str)
)

# Simple customer segmentation
def segment_customer(row):

    if row["R_Score"] >= 4 and row["F_Score"] >= 4:
        return "Loyal Customers"

    elif row["R_Score"] >= 4 and row["M_Score"] >= 4:
        return "Big Spenders"

    elif row["R_Score"] <= 2 and row["F_Score"] >= 3:
        return "At Risk"

    elif row["R_Score"] == 5:
        return "Recent Customers"

    else:
        return "Others"


rfm["Segment"] = rfm.apply(segment_customer, axis=1)

print("\n========== CUSTOMER SEGMENTS ==========")

print(rfm["Segment"].value_counts())

print("\nTOP 10 CUSTOMERS BY MONETARY VALUE")

print(
    rfm.sort_values("Monetary", ascending=False)
    .head(10)
)

# Save RFM results
output_path = (
    r"C:\Users\Param\Retail-Sales-Analytic"
    r"\data\processed\customer_rfm.csv"
)

rfm.to_csv(output_path)

print("\nRFM analysis saved successfully!")
print("File:", output_path)

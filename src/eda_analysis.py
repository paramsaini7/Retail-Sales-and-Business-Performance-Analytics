
import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------------------
# 1. LOAD CLEANED DATASET
# -----------------------------------------

base_path = r"C:\Users\Param\Retail-Sales-Analytic"

file_path = os.path.join(
    base_path,
    "data",
    "processed",
    "online_retail_cleaned.csv"
)

df = pd.read_csv(
    file_path,
    dtype={"InvoiceNo": str, "StockCode": str}
)

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("Cleaned dataset loaded successfully!")
print("Dataset shape:", df.shape)


# -----------------------------------------
# 2. MONTHLY REVENUE ANALYSIS
# -----------------------------------------

df["YearMonth"] = df["InvoiceDate"].dt.to_period("M")

monthly_sales = (
    df.groupby("YearMonth")["Revenue"]
    .sum()
    .sort_index()
)

print("\n========== MONTHLY REVENUE ==========")
print(monthly_sales)

monthly_sales.plot(
    kind="bar",
    figsize=(12, 5),
    title="Monthly Revenue Trend"
)

plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(
    os.path.join(base_path, "reports", "monthly_revenue.png")
)
plt.show()


# -----------------------------------------
# 3. TOP 10 PRODUCTS BY REVENUE
# -----------------------------------------

top_products = (
    df.groupby(["StockCode", "Description"])["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n========== TOP 10 PRODUCTS BY REVENUE ==========")
print(top_products)

top_products.sort_values().plot(
    kind="barh",
    figsize=(10, 6),
    title="Top 10 Products by Revenue"
)

plt.xlabel("Revenue (£)")
plt.tight_layout()
plt.savefig(
    os.path.join(base_path, "reports", "top_products_revenue.png")
)
plt.show()


# -----------------------------------------
# 4. TOP 10 PRODUCTS BY QUANTITY
# -----------------------------------------

top_quantity = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n========== TOP 10 PRODUCTS BY QUANTITY ==========")
print(top_quantity)

top_quantity.sort_values().plot(
    kind="barh",
    figsize=(10, 6),
    title="Top 10 Products by Quantity Sold"
)

plt.xlabel("Total Quantity Sold")
plt.tight_layout()
plt.savefig(
    os.path.join(base_path, "reports", "top_products_quantity.png")
)
plt.show()


# -----------------------------------------
# 5. COUNTRY-WISE REVENUE
# -----------------------------------------

country_sales = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== TOP 10 COUNTRIES BY REVENUE ==========")
print(country_sales.head(10))

country_sales.head(10).sort_values().plot(
    kind="barh",
    figsize=(10, 6),
    title="Top 10 Countries by Revenue"
)

plt.xlabel("Revenue (£)")
plt.tight_layout()
plt.savefig(
    os.path.join(base_path, "reports", "country_revenue.png")
)
plt.show()


# -----------------------------------------
# 6. TOP 10 CUSTOMERS BY REVENUE
# -----------------------------------------

customer_sales = (
    df.dropna(subset=["CustomerID"])
    .groupby("CustomerID")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n========== TOP 10 CUSTOMERS BY REVENUE ==========")
print(customer_sales)

customer_sales.sort_values().plot(
    kind="barh",
    figsize=(10, 6),
    title="Top 10 Customers by Revenue"
)

plt.xlabel("Revenue (£)")
plt.tight_layout()
plt.savefig(
    os.path.join(base_path, "reports", "top_customers.png")
)
plt.show()


# -----------------------------------------
# 7. FINAL BUSINESS SUMMARY
# -----------------------------------------

print("\n========== BUSINESS SUMMARY ==========")

print("Total Revenue:",
      round(df["Revenue"].sum(), 2))

print("Total Quantity Sold:",
      df["Quantity"].sum())

print("Unique Products:",
      df["StockCode"].nunique())

print("Unique Customers:",
      df["CustomerID"].nunique())

print("Unique Countries:",
      df["Country"].nunique())

print("\nEDA completed successfully!")

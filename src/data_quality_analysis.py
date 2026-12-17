
import pandas as pd

# Load original dataset
file_path = r"C:\Users\Param\Retail-Sales-Analytic\data\raw\Online Retail.xlsx"

df = pd.read_excel(file_path)

print("========== DATA QUALITY ANALYSIS ==========")

# 1. Check cancelled invoices
cancelled = df['InvoiceNo'].astype(str).str.startswith('C')
print("\nCancelled invoice records:", cancelled.sum())

# 2. Check negative quantities
negative_quantity = df[df['Quantity'] < 0]
print("Records with negative quantity:", len(negative_quantity))

# 3. Check zero quantity
zero_quantity = df[df['Quantity'] == 0]
print("Records with zero quantity:", len(zero_quantity))

# 4. Check zero or negative prices
invalid_price = df[df['UnitPrice'] <= 0]
print("Records with zero or negative price:", len(invalid_price))

# 5. Check missing descriptions
print("Missing descriptions:", df['Description'].isnull().sum())

# 6. Check missing Customer IDs
print("Missing Customer IDs:", df['CustomerID'].isnull().sum())

# 7. Calculate potential revenue
df['Revenue'] = df['Quantity'] * df['UnitPrice']

print("\n========== REVENUE OVERVIEW ==========")
print("Total recorded revenue:", round(df['Revenue'].sum(), 2))
print("Average unit price:", round(df['UnitPrice'].mean(), 2))

# 8. Check invoice date range
print("\n========== DATE RANGE ==========")
print("First transaction:", df['InvoiceDate'].min())
print("Last transaction:", df['InvoiceDate'].max())

print("\nData quality investigation completed!")


import pandas as pd

file_path = r"C:\Users\Param\Retail-Sales-Analytic\data\raw\Online Retail.xlsx"

df = pd.read_excel(file_path)

# Identify cancelled invoices
df['IsCancelled'] = df['InvoiceNo'].astype(str).str.startswith('C')

# Identify negative quantities
df['IsNegativeQuantity'] = df['Quantity'] < 0

print("========== TRANSACTION INVESTIGATION ==========")

# 1. Relationship between cancellation and negative quantity
print("\n1. Cancellation vs Negative Quantity")

print(pd.crosstab(
    df['IsCancelled'],
    df['IsNegativeQuantity'],
    margins=True
))

# 2. Inspect cancelled transactions
print("\n2. Sample Cancelled Transactions")

print(
    df[df['IsCancelled']][
        ['InvoiceNo', 'StockCode', 'Description',
         'Quantity', 'UnitPrice', 'CustomerID']
    ].head(10).to_string(index=False)
)

# 3. Inspect negative quantities without cancelled invoice prefix
print("\n3. Negative Quantity Without Cancellation Prefix")

print(
    df[(~df['IsCancelled']) & (df['Quantity'] < 0)][
        ['InvoiceNo', 'StockCode', 'Description',
         'Quantity', 'UnitPrice', 'CustomerID']
    ].head(10).to_string(index=False)
)

# 4. Inspect zero and negative prices
print("\n4. Zero or Negative Price Examples")

print(
    df[df['UnitPrice'] <= 0][
        ['InvoiceNo', 'StockCode', 'Description',
         'Quantity', 'UnitPrice', 'CustomerID']
    ].head(15).to_string(index=False)
)

# 5. Count unique customers and products
print("\n5. Business Overview")

print("Unique invoices:", df['InvoiceNo'].nunique())
print("Unique products:", df['StockCode'].nunique())
print("Unique customers:", df['CustomerID'].nunique())
print("Countries:", df['Country'].nunique())

print("\nInvestigation completed!")


import pandas as pd
import os

# ------------------------------------------------
# 1. FILE PATHS
# ------------------------------------------------

base_path = r"C:\Users\Param\Retail-Sales-Analytic"

input_path = os.path.join(
    base_path, "data", "raw", "Online Retail.xlsx"
)

output_path = os.path.join(
    base_path, "data", "processed", "online_retail_cleaned.csv"
)

excluded_path = os.path.join(
    base_path, "data", "processed", "excluded_transactions.csv"
)

# ------------------------------------------------
# 2. LOAD ORIGINAL DATA
# ------------------------------------------------

df = pd.read_excel(input_path)

print("Original dataset shape:", df.shape)

original_rows = len(df)

# ------------------------------------------------
# 3. REMOVE EXACT DUPLICATES
# ------------------------------------------------

duplicate_count = df.duplicated().sum()

df = df.drop_duplicates().copy()

print("Duplicate records removed:", duplicate_count)

# ------------------------------------------------
# 4. IDENTIFY RECORDS EXCLUDED FROM SALES ANALYSIS
# ------------------------------------------------

# Positive quantity and positive unit price are
# required for our primary sales analysis.

valid_sales = (
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
)

excluded_df = df[~valid_sales].copy()

# Save excluded records separately for audit
excluded_df.to_csv(excluded_path, index=False)

# ------------------------------------------------
# 5. KEEP VALID SALES TRANSACTIONS
# ------------------------------------------------

cleaned_df = df[valid_sales].copy()

# ------------------------------------------------
# 6. HANDLE CUSTOMER ID
# ------------------------------------------------

# CustomerID is an identifier, not a measurement.
# Use nullable integer type to preserve missing IDs.

cleaned_df["CustomerID"] = cleaned_df[
    "CustomerID"
].astype("Int64")

# ------------------------------------------------
# 7. CREATE REVENUE COLUMN
# ------------------------------------------------

cleaned_df["Revenue"] = (
    cleaned_df["Quantity"] *
    cleaned_df["UnitPrice"]
)

# ------------------------------------------------
# 8. CHECK DATA QUALITY AFTER CLEANING
# ------------------------------------------------

print("\n========== CLEANED DATA SUMMARY ==========")

print("Original records:", original_rows)
print("After removing duplicates:", len(df))
print("Excluded records:", len(excluded_df))
print("Final sales records:", len(cleaned_df))

print("\nMissing values:")
print(cleaned_df.isnull().sum())

print("\nRemaining duplicates:", cleaned_df.duplicated().sum())

print("\nInvalid quantities:",
      (cleaned_df["Quantity"] <= 0).sum())

print("\nInvalid prices:",
      (cleaned_df["UnitPrice"] <= 0).sum())

print("\nTotal sales revenue:",
      round(cleaned_df["Revenue"].sum(), 2))

# ------------------------------------------------
# 9. SAVE CLEANED DATASET
# ------------------------------------------------

cleaned_df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Location:", output_path)

print("\nExcluded transactions saved successfully!")
print("Location:", excluded_path)

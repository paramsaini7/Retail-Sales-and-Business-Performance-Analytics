
import pandas as pd
import os

file_path = r"C:\Users\Param\Retail-Sales-Analytic\data\raw\Online Retail.xlsx"

if os.path.exists(file_path):

    print("Dataset found successfully!")

    df = pd.read_excel(file_path)

    print("\n--- FIRST FIVE RECORDS ---")
    print(df.head())

    print("\n--- DATASET SHAPE ---")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    print("\n--- COLUMN NAMES ---")
    print(df.columns.tolist())

    print("\n--- DATASET INFORMATION ---")
    df.info()

    print("\n--- MISSING VALUES ---")
    print(df.isnull().sum())

    print("\n--- DUPLICATE RECORDS ---")
    print(df.duplicated().sum())

else:
    print("Dataset not found!")

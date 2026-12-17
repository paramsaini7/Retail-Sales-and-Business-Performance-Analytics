
import duckdb

# Connect to an in-memory database
con = duckdb.connect(database=":memory:")

file_path = (
    r"C:\Users\Param\Retail-Sales-Analytic"
    r"\data\processed\online_retail_cleaned.csv"
)

# Load CSV as a SQL table
con.execute("""
    CREATE TABLE retail_sales AS
    SELECT *
    FROM read_csv(
        ?,
        header = true,
        types = {
            'InvoiceNo': 'VARCHAR',
            'StockCode': 'VARCHAR'
        }
    )
""", [file_path])

# ---------------------------------
# 1. Total revenue
# ---------------------------------

print("\n1. TOTAL REVENUE")

print(con.execute("""
    SELECT ROUND(SUM(Revenue), 2) AS total_revenue
    FROM retail_sales
""").df())


# ---------------------------------
# 2. Top 10 products by revenue
# ---------------------------------

print("\n2. TOP 10 PRODUCTS")

print(con.execute("""
    SELECT
        StockCode,
        Description,
        ROUND(SUM(Revenue), 2) AS total_revenue
    FROM retail_sales
    GROUP BY StockCode, Description
    ORDER BY total_revenue DESC
    LIMIT 10
""").df())


# ---------------------------------
# 3. Country-wise revenue
# ---------------------------------

print("\n3. COUNTRY-WISE REVENUE")

print(con.execute("""
    SELECT
        Country,
        ROUND(SUM(Revenue), 2) AS total_revenue
    FROM retail_sales
    GROUP BY Country
    ORDER BY total_revenue DESC
    LIMIT 10
""").df())


# ---------------------------------
# 4. Monthly revenue
# ---------------------------------

print("\n4. MONTHLY REVENUE")

print(con.execute("""
    SELECT
        STRFTIME(
            CAST(InvoiceDate AS TIMESTAMP),
            '%Y-%m'
        ) AS month,
        ROUND(SUM(Revenue), 2) AS monthly_revenue
    FROM retail_sales
    GROUP BY month
    ORDER BY month
""").df())


# ---------------------------------
# 5. Top 10 customers
# ---------------------------------

print("\n5. TOP CUSTOMERS")

print(con.execute("""
    SELECT
        CustomerID,
        ROUND(SUM(Revenue), 2) AS total_spending,
        COUNT(DISTINCT InvoiceNo) AS total_orders
    FROM retail_sales
    WHERE CustomerID IS NOT NULL
    GROUP BY CustomerID
    ORDER BY total_spending DESC
    LIMIT 10
""").df())


# ---------------------------------
# 6. Average order value
# ---------------------------------

print("\n6. AVERAGE ORDER VALUE")

print(con.execute("""
    SELECT
        ROUND(
            SUM(Revenue) /
            COUNT(DISTINCT InvoiceNo),
            2
        ) AS average_order_value
    FROM retail_sales
""").df())


print("\nSQL analysis completed successfully!")

con.close()

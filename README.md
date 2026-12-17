# Retail Sales and Business Performance Analytics

## Project Overview

This project focuses on analyzing retail transaction data to understand sales performance, customer purchasing behavior, product performance, and business trends.

The analysis uses the **Online Retail dataset** from the UCI Machine Learning Repository. Python, Pandas, data visualization, and SQL-based analysis are used to clean, process, and analyze the data.

## Objectives

- Analyze overall retail sales and revenue trends.
- Identify top-performing products.
- Compare sales performance across countries.
- Understand customer purchasing patterns.
- Perform customer segmentation using RFM analysis.
- Generate business insights to support data-driven decisions.

## Technologies Used

- **Programming:** Python
- **Libraries:** Pandas, NumPy, Matplotlib, Seaborn
- **Database / Querying:** SQL, DuckDB
- **Development Environment:** Jupyter Notebook, VS Code
- **Data Format:** CSV, Excel

## Project Structure

```text
Retail-Sales-and-Business-Performance-Analytics/
│
├── data/
│   └── processed/
│       ├── business_kpis.csv
│       ├── country_sales.csv
│       ├── customer_segments.csv
│       ├── monthly_sales.csv
│       └── product_sales.csv
│
├── src/
│   ├── clean_data.py
│   ├── create_dashboard_data.py
│   ├── customer_rfm.py
│   ├── data_quality_analysis.py
│   ├── eda_analysis.py
│   ├── inspect_data.py
│   ├── investigate_transactions.py
│   ├── product_analysis.py
│   └── sql_analysis.py
│
├── .gitignore
└── README.md
```

## Dataset

The project uses the UCI Online Retail dataset, which contains transactional records from a UK-based online retailer.

The dataset includes information such as:
- Invoice number
- Product code and description
- Quantity purchased
- Invoice date
- Unit price
- Customer ID
- Country

The original dataset is not included in this repository.

## Methodology

1. **Data Inspection:** Examined the dataset structure, missing values, duplicates, and data quality.
2. **Data Cleaning:** Removed duplicate records and invalid sales transactions.
3. **Exploratory Data Analysis:** Studied monthly sales, product performance, and country-wise revenue.
4. **Customer Segmentation:** Applied Recency, Frequency, and Monetary (RFM) analysis.
5. **SQL Analysis:** Used SQL queries to analyze sales and business performance.
6. **Dashboard Preparation:** Generated processed CSV files for business KPI visualization.

## Key Findings

- Total gross positive-sales revenue: **£10,642,110.80**
- Total invoices: **19,960**
- Identified customers: **4,338**
- Total units sold: **5,572,420**
- The United Kingdom contributed the largest share of revenue.
- Customer segmentation identified loyal customers, big spenders, at-risk customers, and recent customers.

*Note: Revenue represents gross positive-sales revenue and is not net of returns or refunds.*

## How to Run

1. Clone this repository:

   `git clone https://github.com/paramsaini7/Retail-Sales-and-Business-Performance-Analytics.git`

2. Navigate to the project directory.

3. Install the required Python libraries:

   `pip install pandas numpy matplotlib seaborn openpyxl duckdb`

4. Download the Online Retail dataset from the UCI Machine Learning Repository.

5. Place the dataset in the appropriate raw data directory and run the relevant Python scripts from the `src/` directory.

## Author

**Paramjeet Saini**

M.Tech – Computer Science and Engineering  
Indian Institute of Technology Roorkee

## Note

This repository presents a practical retail analytics case study using a publicly available dataset. It is supplementary analytical work and should not be interpreted as a company-owned production deployment.
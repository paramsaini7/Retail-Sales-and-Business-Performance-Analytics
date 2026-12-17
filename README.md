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
## Results and Analysis

### 1. Overall Business Performance

| Metric | Result |
|---|---:|
| Gross Positive-Sales Revenue | £10,642,110.80 |
| Total Invoices | 19,960 |
| Identified Customers | 4,338 |
| Total Units Sold | 5,572,420 |
| Average Order Value | £533.17 |

### 2. Country-wise Sales Analysis

| Country | Revenue |
|---|---:|
| United Kingdom | £9,001,744.09 |
| Netherlands | £285,446.34 |
| EIRE | £283,140.52 |
| Germany | £228,678.40 |
| France | £209,625.37 |

The United Kingdom contributed approximately 84.6% of gross positive-sales revenue.

### 3. Top Performing Products

| Product | Revenue |
|---|---:|
| REGENCY CAKESTAND 3 TIER | £174,156.54 |
| PAPER CRAFT LITTLE BIRDIE | £168,469.60 |
| WHITE HANGING HEART T-LIGHT HOLDER | £104,284.24 |
| PARTY BUNTING | £99,445.23 |
| JUMBO BAG RED RETROSPOT | £94,159.81 |

### 4. Customer Segmentation

| Customer Segment | Customers |
|---|---:|
| Loyal Customers | 1,121 |
| Big Spenders | 114 |
| At Risk | 661 |
| Recent Customers | 184 |
| Others | 2,258 |

### 5. Key Business Insights

- The United Kingdom generated the largest share of revenue.
- November 2011 recorded the highest monthly revenue.
- RFM analysis helped identify loyal, high-value, and at-risk customers.
- Product analysis identified the highest-revenue merchandise.

**Note:** Revenue represents gross positive-sales revenue and is not net of returns or refunds. Customer segments use rule-based classification.



## How to Run

1. Clone this repository:

   `git clone https://github.com/paramsaini7/Retail-Sales-and-Business-Performance-Analytics.git`

2. Navigate to the project directory.

3. Install the required Python libraries:

   `pip install pandas numpy matplotlib seaborn openpyxl duckdb`

4. Download the Online Retail dataset from the UCI Machine Learning Repository.

5. Place the dataset in the appropriate raw data directory and run the relevant Python scripts from the `src/` directory.

## Project Visualizations

### Monthly Sales Trend

![Monthly Revenue](results/figures/monthly_revenue.png)

### Country-wise Revenue

![Country Revenue](results/figures/country_revenue.png)

### Top Products by Quantity Sold

![Top Products by Quantity](results/figures/top_products_quantity.png)

### Top Products by Revenue

![Top Products by Revenue](results/figures/top_products_revenue.png)

### Top Customers

![Top Customers](results/figures/top_customers.png)

## Author

**Paramjeet Saini**

M.Tech – Computer Science and Engineering  
Indian Institute of Technology Roorkee

## Note

This repository presents a practical retail analytics case study using a publicly available dataset. It is supplementary analytical work and should not be interpreted as a company-owned production deployment.
# E-Commerce Business Performance Analysis (End-to-End Data Analytics)

[![Python](https://img.shields.io/badge/Python-3.14-blue.svg)](https://www.python.org/)
[![MySQL](https://img.shields.io/badge/MySQL-8.x-orange.svg)](https://www.mysql.com/)
[![Power BI](https://img.shields.io/badge/Power%20BI-Desktop-yellow.svg)](https://powerbi.microsoft.com/)
[![Tests](https://img.shields.io/badge/Pytest-3%20passed-brightgreen.svg)](tests/)
[![Data Quality](https://img.shields.io/badge/DQ%20Checks-11%2F11%20PASS-brightgreen.svg)](reports/data_quality_report.csv)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 1. Project Overview
An end-to-end Business Intelligence and Data Analytics portfolio project analyzing **99,441 Brazilian e-commerce orders** (2016–2018) across 9 relational tables from the public **Olist** dataset. Built following enterprise analytics workflows: **Business Requirements $\rightarrow$ Python ETL & Data Quality $\rightarrow$ MySQL 3NF & Analytical Views $\rightarrow$ SQL & EDA $\rightarrow$ RFM/Cohort $\rightarrow$ Power BI Star Schema & DAX**.

> **Note:** This project uses a public historical dataset in a simulated corporate BI context and is not an official Olist or Shopee engagement.

---

## 2. Verified Key Metrics & Business Insights

| Metric | Verified Value | Scope / Rule |
|---|---:|---|
| **Total Orders** | **99,441** | All statuses (`canceled`: 625 / **0.63%**) |
| **Delivered Orders** | **96,478** | `order_status = 'delivered'` |
| **Delivered GMV** | **13,221,498.11 BRL** | `SUM(price)` on delivered orders (excludes freight) |
| **Total Freight Value** | **2,198,275.64 BRL** | **16.63%** of Delivered GMV |
| **Average Order Value (AOV)** | **137.04 BRL** | Delivered GMV / Delivered Orders |
| **Unique Customers (Delivered)** | **93,358** | Distinct `customer_unique_id` |
| **Repeat Purchase Rate** | **3.00%** | **2,801** customers with $\ge 2$ delivered orders |
| **Avg / Median Delivery Days** | **12.56 / 10.22 days** | Valid delivered orders |
| **On-time vs. Late Delivery** | **93.23% vs. 6.77%** | Calendar-day comparison (`DATE(delivered) > DATE(estimated)`) |
| **Review Score (On-time vs. Late)** | **4.29 vs. 2.27** | Negative (1–2★): **9.28%** on-time vs. **62.41%** late ($p < 0.0001$) |

### Key Takeaways
1. **Late Delivery Drives Negative CSAT:** While only **6.77%** of delivered orders arrive late, their average review score drops by **2.02 points** (from **4.29** to **2.27**), with negative reviews (1–2 stars) surging from **9.28%** to **62.41%**. Remote states such as **AL** experience **21.41%** late deliveries.
2. **Low Customer Retention (3.00%):** **97%** of unique buyers made only one purchase during the observation window, indicating a heavy reliance on new customer acquisition.
3. **Pareto Concentration:** **18 of 74 categories** (~24.3%) generate **80%** of Delivered GMV (led by `health_beauty`, `watches_gifts`, and `bed_bath_table`). **SP** accounts for **38.32%** of total GMV, and **credit_card** accounts for **78.34%** of payment value.

---

## 3. Exploratory Data Analysis (Generated Charts)

![Monthly GMV and Orders Trend](images/charts/01_monthly_gmv_orders.png)
![Top 10 Categories by GMV](images/charts/02_top10_categories_gmv.png)
![Late Delivery Rate by State](images/charts/04_late_delivery_by_state.png)
![Review Score On-time vs Late](images/charts/05_review_ontime_vs_late.png)

---

## 4. Data Architecture
```text
Raw CSVs (data/raw/)
  --> Python Extract, Clean & Validate (src/)
  --> Cleaned & Processed CSVs + Audit Logs (data/cleaned/, data/processed/, reports/)
  --> MySQL Staging -> Core 3NF Tables (sql/01..05)
  --> MySQL Analytical Views (sql/16_create_analytical_views.sql)
  --> Power BI Star Schema & DAX (powerbi/)
```

---

## 5. How to Reproduce
1. Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) and extract all 9 CSVs into `data/raw/`.
2. Install dependencies & run tests + pipeline:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   pytest tests/
   python -m src.run_pipeline --skip-db
   python -m src.analyze_and_plot
   ```
3. *(Optional MySQL & Power BI)* Run `sql/01_create_database.sql` and `sql/03_create_core_tables.sql` in MySQL Workbench, configure `.env` from `.env.example`, run `python -m src.run_pipeline`, then execute `sql/05_create_indexes.sql` and `sql/16_create_analytical_views.sql` and connect Power BI Desktop using `powerbi/data_model.md` & `powerbi/dax_measures.md`.

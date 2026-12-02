# E-Commerce Business Performance Analysis (End-to-End Data Analytics)

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![MySQL](https://img.shields.io/badge/MySQL-8.x-orange.svg)](https://www.mysql.com/)
[![Power BI](https://img.shields.io/badge/Power%20BI-Desktop-yellow.svg)](https://powerbi.microsoft.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 1. Project Overview
An end-to-end Business Intelligence and Data Analytics portfolio project analyzing ~100,000 Brazilian e-commerce orders (2016–2018) from the public **Olist** dataset. Built following enterprise analytics workflows: **Business Requirements $\rightarrow$ Python ETL & Data Quality $\rightarrow$ MySQL 3NF & Analytical Views $\rightarrow$ SQL & EDA $\rightarrow$ RFM/Cohort $\rightarrow$ Power BI Star Schema & DAX**.

> **Note:** This project uses a public historical dataset in a simulated corporate BI context and is not an official Olist or Shopee engagement.

---

## 2. Business Problem & Objectives
- **Centralize & Standardize KPIs:** Separate **GMV** (`price`), **Freight Value**, and **Payment Value**; avoid profit/margin claims where COGS data is unavailable.
- **Prevent Fan-out Double Counting:** Control data grain across 1-to-many tables (`orders`, `order_items`, `order_payments`, `order_reviews`).
- **Customer Retention & Value:** Distinguish `customer_id` (per-order) vs. `customer_unique_id` (unique buyer) for accurate Repeat Purchase Rate, RFM Segmentation, and Cohort Retention.
- **Logistics & CSAT:** Quantify delivery stages and evaluate how late deliveries correlate with 1–2 star review scores.

---

## 3. Data Architecture
```text
Raw CSVs (data/raw/)
  --> Python Extract, Clean & Validate (src/)
  --> Cleaned & Processed CSVs + Rejected Logs (data/cleaned/, data/processed/, data/rejected/)
  --> MySQL Staging -> Core 3NF Tables (sql/01..05)
  --> MySQL Analytical Views (sql/16_create_analytical_views.sql)
  --> Power BI Star Schema & DAX (powerbi/)
  <--> Cross-Tool KPI Reconciliation (Python / MySQL / Excel / Power BI)
```

---

## 4. Repository Structure
```text
├── data/                   # Raw (gitignored), cleaned, processed, and rejected data layers
├── docs/                   # Project Charter, BRD, Stakeholder Matrix, KPI Dictionary, Decision Log
├── powerbi/                # Star Schema model spec, DAX measures, dashboard design, theme.json
├── reports/                # Executive summary, insights, recommendations, CV & interview prep
├── sql/                    # MySQL DDL, indexes, quality checks, analytical queries & views
├── src/                    # Modular Python ETL pipeline (extract, clean, transform, validate, load)
├── tests/                  # Pytest unit tests for data quality, transformations, and KPI rules
├── .env.example            # Environment variable template (credentials never committed)
├── requirements.txt        # Python dependencies
└── README.md
```

---

## 5. How to Run

### Prerequisites
- Python 3.10+
- MySQL 8.x & MySQL Workbench
- Power BI Desktop

### Step 1: Download Dataset
Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) from Kaggle and extract all 9 CSV files into `data/raw/`.

### Step 2: Setup Python Environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Step 3: Setup MySQL & Credentials
1. Run `sql/01_create_database.sql` and `sql/03_create_core_tables.sql` in MySQL Workbench.
2. Copy `.env.example` to `.env` and fill in your `DB_PASSWORD`.

### Step 4: Run ETL Pipeline & Tests
```powershell
pytest tests/
python -m src.run_pipeline
```
*(Use `python -m src.run_pipeline --skip-db` to run Extract $\rightarrow$ Clean $\rightarrow$ Transform $\rightarrow$ Validate locally without MySQL).*

### Step 5: Run Analytical SQL & Power BI
1. Execute `sql/05_create_indexes.sql`, `sql/06_data_quality_checks.sql`, and `sql/16_create_analytical_views.sql` in MySQL.
2. Connect Power BI Desktop to MySQL `ecommerce_analytics` views using `powerbi/data_model.md` and `powerbi/dax_measures.md`.

---

## 6. Key Findings & Screenshots
> **Execution Status:** Codebase, SQL scripts, Data Model, and KPI framework are complete. Populate verified numbers and dashboard screenshots here after running `src/run_pipeline.py` on your local Kaggle CSVs.

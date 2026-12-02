# Financial Performance & Profitability Analysis

### Apex Retail Australia | 2023–2025

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-336791?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Tableau](https://img.shields.io/badge/Tableau-E97627?style=for-the-badge&logo=tableau&logoColor=white)

---

## Project Overview

An end-to-end financial analytics project evaluating the financial performance, profitability and budget efficiency of a simulated Australian retail organisation.

The project investigates whether revenue growth translates into sustainable profitability through transactional sales analysis, financial modelling, cost analysis, budget variance reporting and interactive business intelligence.

## Executive Dashboard

![Executive Financial Dashboard](Tableau/financial_dashboard.png)

**[View Interactive Tableau Dashboard](https://public.tableau.com/app/profile/naveen.ks/viz/FinancialPerformanceProfitabilityAnalysis_17962308011650/ExecutiveFinancialDashboard)**

| Key Performance Indicator | 2023–2025 |
|---|---:|
| Total Revenue | $41.30M |
| Gross Profit | $11.18M |
| Operating Expenses | $6.48M |
| Operating Profit | $4.70M |
| Gross Margin | 27.08% |
| Operating Margin | 11.39% |

The interactive dashboard provides:

- Executive financial KPIs
- Annual revenue and operating profit trends
- Operating margin analysis
- Departmental profitability
- Budget versus actual revenue
- Interactive year and department filters

---

## Business Objectives

- Evaluate financial performance and revenue growth.
- Identify drivers of declining profitability.
- Assess departmental and product-level profitability.
- Investigate budget-to-actual variances.
- Analyse operating expenditure and cost pressures.
- Develop evidence-based commercial recommendations.

## Dataset Overview

| Attribute | Description |
|---|---|
| Organisation | Apex Retail Australia (fictional) |
| Reporting Period | January 2023 – December 2025 |
| Sales Transactions | 50,000 |
| Products | 20 |
| Departments | 5 |
| Australian States | 5 |
| Budget Records | 180 |
| Operating Expense Records | 900 |
| Currency | AUD |
| Data Source | Synthetic data generated using Python |

The dataset was generated programmatically using a fixed random seed to support reproducibility.

---

## Technical Architecture

```mermaid
flowchart TD
    A[Synthetic Data Generation] --> B[Data Validation]
    B --> C[Data Transformation]
    C --> D[SQLite Database]
    D --> E[SQL Financial Analysis]
    E --> F[Financial Reports]
    E --> G[Tableau Dashboard]
    F --> H[Business Recommendations]
    G --> H
```

## Tools and Technologies

| Technology | Application |
|---|---|
| Python | Data generation and processing |
| Pandas | Data transformation and validation |
| NumPy | Synthetic data simulation |
| SQLite | Relational database management |
| SQL | Financial modelling and analytical queries |
| Tableau | Interactive executive reporting |
| Git & GitHub | Version control and documentation |

---

## Financial Performance Analysis

| Financial Metric | 2023 | 2024 | 2025 |
|---|---:|---:|---:|
| Revenue | $11.95M | $13.85M | $15.50M |
| Gross Profit | $3.59M | $3.78M | $3.82M |
| Operating Expenses | $1.82M | $2.15M | $2.51M |
| Operating Profit | $1.77M | $1.63M | $1.31M |
| Gross Margin | 30.05% | 27.28% | 24.62% |
| Operating Margin | 14.79% | 11.77% | 8.43% |

### Key Financial Findings

#### 1. Revenue Growth Without Profitability Growth

Between 2023 and 2025:

- Revenue increased by approximately **29.8%**.
- Operating profit declined by approximately **26.0%**.
- Operating expenses increased by approximately **37.7%**.
- Operating margin declined by **6.36 percentage points**.

The results demonstrate that revenue growth alone does not necessarily translate into improved profitability.

#### 2. Electronics Profitability Pressure

Electronics was the largest department by revenue in 2025.

However, its financial performance revealed significant profitability pressure:

- Revenue: **$6.52 million**
- Operating Profit: **$60,783**
- Operating Margin: **0.93%**
- Revenue Budget Shortfall: **$657,995**

This highlights the importance of monitoring profitability alongside revenue contribution.

#### 3. Departmental Profitability

| Department | 2025 Revenue | Operating Profit | Operating Margin |
|---|---:|---:|---:|
| Furniture | $4.60M | $549,504 | 11.95% |
| Home Appliances | $3.20M | $500,690 | 15.62% |
| Accessories | $738,730 | $103,514 | 14.01% |
| Office Supplies | $442,037 | $92,285 | 20.88% |
| Electronics | $6.52M | $60,783 | 0.93% |

Office Supplies achieved the highest operating margin, while Furniture generated the highest absolute operating profit.

#### 4. Operating Expense Drivers

Operating expenses increased by approximately $360,504 between 2024 and 2025.

| Expense Category | Annual Increase |
|---|---:|
| Salaries | $188,361 |
| Rent | $69,443 |
| Marketing | $47,667 |
| Logistics | $37,866 |
| Utilities | $17,167 |

Salaries contributed approximately **52.2%** of the total operating expense increase.

#### 5. Budget Variance Analysis

| Department | 2025 Revenue Variance |
|---|---:|
| Furniture | +88.01% |
| Office Supplies | +80.71% |
| Home Appliances | +51.17% |
| Accessories | +51.00% |
| Electronics | -9.17% |

The differences highlight the need to evaluate departmental budget assumptions alongside actual revenue and profitability.

#### 6. Product-Level Profitability

In 2025:

- Laptops generated approximately $4.27M in revenue and $888,901 in gross profit.
- USB hubs achieved a gross margin of 41.26%.
- Desks achieved a comparatively lower gross margin of 15.00%.

These findings demonstrate why product revenue and gross margin should be evaluated together.

---

## Business Recommendations

| Focus Area | Recommendation |
|---|---|
| Pricing and Procurement | Review Electronics pricing, supplier costs and discount strategies. |
| Product Portfolio | Evaluate higher-margin products and their potential contribution to profitability. |
| Cost Management | Investigate salary expenditure alongside workforce productivity. |
| Budget Planning | Recalibrate departmental budgets using historical performance and realistic assumptions. |
| Performance Monitoring | Track revenue growth alongside gross margin, operating margin and budget variances. |

These recommendations represent analytical opportunities rather than implemented or verified business outcomes.

---

## Data Quality and Validation

**19 out of 19 implemented validation checks passed.**

Validation procedures included:

- Missing value detection
- Duplicate record detection
- Transaction and dimension key uniqueness
- Referential integrity
- Transaction date validation
- Discount and quantity validation
- Non-negative financial value checks
- Revenue reconciliation
- Cost of goods sold reconciliation

[View Validation Results](reports/validation_checks.csv)

### Financial Reconciliation and Reproducibility

- Passed seven additional cross-report financial reconciliation checks.
- Verified consistency of revenue, gross profit and operating profit across relevant reports.
- Achieved 26 out of 26 combined validation and reconciliation checks.
- Successfully reproduced the complete analytical pipeline from a fresh GitHub clone in an isolated Python environment on macOS.
- Confirmed that regenerated financial results match the original analysis.

## SQL Analytical Techniques

- Common Table Expressions (CTEs)
- Window functions using LAG
- Conditional aggregation
- Relational joins
- Financial ratio calculations
- Year-on-year growth analysis
- Budget variance analysis
- Departmental and product profitability analysis

[View Financial Analysis SQL](sql/financial_analysis.sql)

[View Financial Data Model](sql/financial_model.sql)

---

## Repository Structure

```text
financial-performance-analysis/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── python/
│   ├── generate_data.py
│   ├── validate_data.py
│   ├── build_database.py
│   └── run_analysis.py
│
├── sql/
│   ├── financial_model.sql
│   └── financial_analysis.sql
│
├── reports/
│   ├── annual_financial_performance.csv
│   ├── budget_variance.csv
│   ├── data_quality_report.csv
│   ├── department_profitability.csv
│   ├── expense_drivers.csv
│   ├── product_profitability.csv
│   ├── validation_checks.csv
│   └── year_on_year_growth.csv
│
├── Tableau/
│   └── Apex_Retail_Financial_Dashboard.twbx
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## How to Reproduce the Analysis

### 1. Clone the Repository

```bash
git clone https://github.com/imnaveenks/financial-performance-analysis.git
cd financial-performance-analysis
```

### 2. Set Up the Python Environment

Python 3.12 was used during project development.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Execute the Analytics Pipeline

```bash
python python/generate_data.py
python python/validate_data.py
python python/build_database.py
python python/run_analysis.py
```

The pipeline generates synthetic datasets, validates data quality, builds the SQLite database and produces financial analysis reports.

### 4. Explore the Dashboard

Download and open the packaged Tableau workbook using a compatible version of Tableau.

[Download Tableau Workbook](Tableau/Apex_Retail_Financial_Dashboard.twbx)

Alternatively, explore the interactive dashboard online.

[Open Tableau Public Dashboard](https://public.tableau.com/app/profile/naveen.ks/viz/FinancialPerformanceProfitabilityAnalysis_17962308011650/ExecutiveFinancialDashboard)

The generated SQLite database is excluded from version control and can be rebuilt using the provided Python scripts.

---

## Project Limitations

- This project uses synthetic data and does not represent the actual financial performance of an existing retail organisation.
- Financial trends are influenced by predefined assumptions relating to demand growth, seasonal demand, pricing, unit costs, budget growth and operating expense inflation.
- Departmental budgets are illustrative targets rather than independently validated forecasts.
- Product profitability is measured at gross profit level without allocating departmental operating expenses to individual products.
- Reproduction on a separate computer has not yet been independently tested.

---

## Author

Naveen KS

Master of Science in Analytics  
University of Western Australia

[Portfolio Website](https://imnaveenks.com/) | [GitHub Profile](https://github.com/imnaveenks)

---

Independent analytics portfolio project demonstrating financial analysis, SQL, Python, data validation and business intelligence capabilities.

Portfolio Website | GitHub

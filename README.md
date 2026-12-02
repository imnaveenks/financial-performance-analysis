Financial Performance & Profitability Analysis

Apex Retail Australia | 2023–2025

Python | SQL | SQLite | Pandas | Tableau | Financial Analytics

Project Overview

An end-to-end financial analytics project designed to evaluate the financial performance, profitability and budget efficiency of a simulated Australian retail organisation.

The project investigates whether revenue growth translates into sustainable profitability by analysing transactional sales, cost of goods sold, operating expenditure, departmental performance and budget variances.

Interactive Dashboard

View the Executive Financial Dashboard on Tableau Public

The dashboard includes:

* Executive financial KPIs
* Annual revenue and operating profit trends
* Operating margin analysis
* Departmental profitability
* Budget versus actual revenue
* Interactive year and department filters

Business Objectives

* Evaluate revenue growth and financial performance.
* Identify drivers of declining profitability.
* Assess departmental and product-level profitability.
* Investigate budget-to-actual variances.
* Analyse operating expenditure and cost pressures.
* Develop evidence-based commercial recommendations.

Dataset Overview

Attribute	Description
Organisation	Apex Retail Australia (fictional)
Reporting period	January 2023 – December 2025
Sales transactions	50,000
Products	20
Departments	5
Australian states	5
Budget records	180
Operating expense records	900
Currency	AUD
Data source	Programmatically generated synthetic data

The dataset was generated using Python and NumPy with a fixed random seed to support reproducibility.

Technical Architecture

Synthetic Data Generation → Data Validation → Data Transformation → SQLite Database → SQL Financial Analysis → Tableau Dashboard → Business Recommendations

Tools and Technologies

Technology	Application
Python	Data generation, processing and automation
Pandas	Data cleaning, transformation and validation
NumPy	Synthetic data simulation
SQLite	Relational database management
SQL	Financial modelling and analytical queries
Tableau	Interactive executive reporting
Git & GitHub	Version control and project documentation

Financial Performance Summary

Financial Metric	2023	2024	2025
Revenue	$11.95M	$13.85M	$15.50M
Gross Profit	$3.59M	$3.78M	$3.82M
Operating Expenses	$1.82M	$2.15M	$2.51M
Operating Profit	$1.77M	$1.63M	$1.31M
Gross Margin	30.05%	27.28%	24.62%
Operating Margin	14.79%	11.77%	8.43%

Key Findings

1. Revenue Growth Without Profitability Growth

Revenue increased by approximately 29.8% between 2023 and 2025, while operating profit declined by approximately 26.0%.

Operating margin decreased from 14.79% to 8.43%, representing a decline of 6.36 percentage points.

2. Electronics Profitability Pressure

Electronics generated $6.52 million in revenue in 2025, making it the largest department by revenue.

However, it recorded an operating margin of only 0.93% and an operating profit of approximately $60,783.

The department also recorded a revenue shortfall of approximately $658,000 against budget.

3. Departmental Profitability Differences

Department	2025 Revenue	Operating Profit	Operating Margin
Furniture	$4.60M	$549,504	11.95%
Home Appliances	$3.20M	$500,690	15.62%
Accessories	$738,730	$103,514	14.01%
Office Supplies	$442,037	$92,285	20.88%
Electronics	$6.52M	$60,783	0.93%

Office Supplies achieved the highest operating margin, while Furniture generated the highest absolute operating profit in 2025.

4. Operating Expense Growth

Operating expenditure increased by approximately $360,504 between 2024 and 2025.

Salaries represented the largest expense increase, contributing approximately $188,361, or 52.2% of the total increase.

5. Budget Performance

Furniture exceeded its 2025 revenue budget by 88.01%, while Electronics underperformed its revenue budget by 9.17%.

These differences highlight the importance of evaluating budget assumptions alongside actual revenue and profitability.

6. Product-Level Profitability

In 2025, laptops generated approximately $4.27 million in revenue and $888,901 in gross profit.

USB hubs achieved a gross margin of 41.26%, compared with 15.00% for desks.

Product-level analysis demonstrates why revenue contribution and profit margins should be evaluated together.

Business Recommendations

* Pricing and procurement: Review Electronics pricing, supplier costs and discount strategies to investigate margin improvement opportunities.
* Product portfolio: Evaluate higher-margin products and their potential contribution to overall profitability.
* Cost management: Investigate salary expenditure and workforce productivity alongside operational requirements.
* Budget planning: Recalibrate departmental budgets using historical performance and realistic cost assumptions.
* Performance monitoring: Track revenue growth alongside gross margin, operating margin and budget variances.

These recommendations represent analytical opportunities rather than implemented or verified business outcomes.

Data Quality and Validation

The project passed all 19 implemented data validation checks, including:

* Missing value detection
* Duplicate record detection
* Transaction and dimension key uniqueness
* Referential integrity
* Transaction date validation
* Discount and quantity validation
* Financial value validation
* Revenue and COGS reconciliation

SQL Analytical Techniques

* Common Table Expressions (CTEs)
* Window functions using LAG
* Conditional aggregation
* Relational joins
* Financial ratio calculations
* Year-on-year growth analysis
* Budget variance analysis
* Departmental and product profitability analysis

Repository Structure

financial-performance-analysis/
├── data/
│   ├── raw/
│   └── processed/
├── python/
│   ├── generate_data.py
│   ├── validate_data.py
│   ├── build_database.py
│   └── run_analysis.py
├── sql/
│   ├── financial_model.sql
│   └── financial_analysis.sql
├── reports/
├── Tableau/
├── requirements.txt
├── .gitignore
└── README.md

How to Reproduce the Analysis

1. Clone the Repository

git clone https://github.com/imnaveenks/financial-performance-analysis.git
cd financial-performance-analysis

2. Set Up the Python Environment

Python 3.12 was used for project development.

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

3. Execute the Analytics Pipeline

python python/generate_data.py
python python/validate_data.py
python python/build_database.py
python python/run_analysis.py

The pipeline generates synthetic datasets, performs data validation, builds the SQLite database and produces financial analysis reports.

4. Explore the Dashboard

Open Tableau/Apex_Retail_Financial_Dashboard.twbx using a compatible version of Tableau Desktop or Tableau Public.

Alternatively, access the published interactive dashboard through the Tableau Public link provided above.

The SQLite database is excluded from version control because it can be regenerated using the provided Python scripts.

Project Limitations

This project uses synthetic data and does not represent the actual financial performance of any existing retail organisation.

The simulation incorporates predefined assumptions relating to demand growth, seasonal demand, pricing, unit costs, budget growth and operating expense inflation. Consequently, the observed financial trends are influenced by these assumptions.

Departmental budgets are illustrative targets rather than independently validated forecasts.

Product profitability is measured at gross profit level without allocating departmental operating expenses to individual products.

Author

Naveen KS

Master of Science in Analytics — University of Western Australia

Portfolio Website | GitHub
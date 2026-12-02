
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"

PROCESSED.mkdir(parents=True, exist_ok=True)

# 1. Load datasets
sales = pd.read_csv(RAW / "sales.csv", parse_dates=["date"])
products = pd.read_csv(RAW / "products.csv")
regions = pd.read_csv(RAW / "regions.csv")
budgets = pd.read_csv(RAW / "budgets.csv", parse_dates=["month"])
expenses = pd.read_csv(
    RAW / "operating_expenses.csv",
    parse_dates=["month"]
)

datasets = {
    "sales": sales,
    "products": products,
    "regions": regions,
    "budgets": budgets,
    "operating_expenses": expenses
}

# 2. Inspect dataset quality
print("=" * 60)
print("DATA QUALITY REPORT")
print("=" * 60)

quality_report = []

for name, df in datasets.items():
    missing = int(df.isna().sum().sum())
    duplicates = int(df.duplicated().sum())

    print(f"\nDataset: {name}")
    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print(f"Missing values: {missing}")
    print(f"Duplicate rows: {duplicates}")

    quality_report.append({
        "dataset": name,
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": missing,
        "duplicate_rows": duplicates
    })

# 3. Validate primary and foreign keys
checks = {
    "No missing values": all(
        not df.isna().any().any()
        for df in datasets.values()
    ),

    "No duplicate rows": all(
        not df.duplicated().any()
        for df in datasets.values()
    ),

    "Unique transaction IDs":
        sales["transaction_id"].is_unique,

    "Unique product IDs":
        products["product_id"].is_unique,

    "Unique region IDs":
        regions["region_id"].is_unique,

    "Unique monthly department budgets":
        not budgets.duplicated(
            ["month", "department"]
        ).any(),

    "Unique expense records":
        not expenses.duplicated(
            ["month", "department", "expense_category"]
        ).any(),

    "Valid product references":
        sales["product_id"].isin(
            products["product_id"]
        ).all(),

    "Valid region references":
        sales["region_id"].isin(
            regions["region_id"]
        ).all(),

    "Valid budget departments":
        budgets["department"].isin(
            products["department"]
        ).all(),

    "Valid expense departments":
        expenses["department"].isin(
            products["department"]
        ).all(),

    "Positive sales quantities":
        (sales["quantity"] > 0).all(),

    "Valid discounts":
        sales["discount_pct"].between(0, 1).all(),

    "Non-negative financial values":
        (sales[
            ["unit_price", "unit_cost", "revenue", "cogs"]
        ] >= 0).all().all(),

    "Non-negative budgets":
        (budgets[
            ["budget_revenue", "budget_cogs", "budget_opex"]
        ] >= 0).all().all(),

    "Non-negative operating expenses":
        (expenses["actual_expense"] >= 0).all(),

    "Valid transaction dates":
        sales["date"].between(
            "2023-01-01", "2025-12-31"
        ).all()
}

# 4. Reconcile financial calculations
expected_revenue = (
    sales["quantity"]
    * sales["unit_price"]
    * (1 - sales["discount_pct"])
).round(2)

expected_cogs = (
    sales["quantity"] * sales["unit_cost"]
).round(2)

checks["Revenue reconciliation"] = np.allclose(
    sales["revenue"],
    expected_revenue,
    atol=0.01,
    rtol=0
)

checks["COGS reconciliation"] = np.allclose(
    sales["cogs"],
    expected_cogs,
    atol=0.01,
    rtol=0
)

# 5. Display validation results
print("\n" + "=" * 60)
print("VALIDATION CHECKS")
print("=" * 60)

for check, passed in checks.items():
    status = "PASS" if passed else "FAIL"
    print(f"{status}: {check}")

passed_count = sum(bool(v) for v in checks.values())

print(f"\nChecks passed: {passed_count}/{len(checks)}")

# Stop processing if validation fails
if not all(checks.values()):
    raise ValueError(
        "Data validation failed. Review failed checks."
    )

# 6. Create additional analytical fields
sales["gross_profit"] = (
    sales["revenue"] - sales["cogs"]
).round(2)

sales["gross_margin_pct"] = (
    sales["gross_profit"]
    .div(sales["revenue"].replace(0, np.nan))
    .mul(100)
).round(2)

sales["year"] = sales["date"].dt.year

sales["month"] = (
    sales["date"].dt.to_period("M").astype(str)
)

sales["quarter"] = sales["date"].dt.quarter

# 7. Export validated datasets
for name, df in datasets.items():
    df.to_csv(PROCESSED / f"{name}.csv", index=False)

pd.DataFrame(quality_report).to_csv(
    ROOT / "reports" / "data_quality_report.csv",
    index=False
)

pd.DataFrame([
    {"check": name, "passed": bool(result)}
    for name, result in checks.items()
]).to_csv(
    ROOT / "reports" / "validation_checks.csv",
    index=False
)

# 8. Summary
print("\n" + "=" * 60)
print("FINANCIAL DATA SUMMARY")
print("=" * 60)

print(f"Transactions: {len(sales):,}")
print(f"Start date: {sales['date'].min().date()}")
print(f"End date: {sales['date'].max().date()}")
print(f"Total revenue: ${sales['revenue'].sum():,.2f}")
print(f"Total COGS: ${sales['cogs'].sum():,.2f}")
print(f"Gross profit: ${sales['gross_profit'].sum():,.2f}")
print(f"Operating expenses: ${expenses['actual_expense'].sum():,.2f}")

print("\nData validation completed successfully!")
print(f"Processed files saved to: {PROCESSED}")

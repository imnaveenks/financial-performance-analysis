
from pathlib import Path

import numpy as np
import pandas as pd

# 1. Project configuration
rng = np.random.default_rng(42)
N = 50_000

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "raw"
OUTPUT.mkdir(parents=True, exist_ok=True)

# 2. Product master data
catalogue = {
    "Electronics": [
        ("Laptop", 1200),
        ("Monitor", 350),
        ("Keyboard", 90),
        ("Headphones", 150),
    ],
    "Furniture": [
        ("Office Chair", 280),
        ("Desk", 450),
        ("Bookshelf", 220),
        ("Cabinet", 320),
    ],
    "Home Appliances": [
        ("Microwave", 180),
        ("Vacuum Cleaner", 300),
        ("Air Fryer", 160),
        ("Coffee Machine", 250),
    ],
    "Office Supplies": [
        ("Notebook", 12),
        ("Printer Paper", 15),
        ("Stationery Set", 25),
        ("Ink Cartridge", 65),
    ],
    "Accessories": [
        ("Laptop Bag", 75),
        ("USB Hub", 45),
        ("Mouse", 55),
        ("Charging Cable", 20),
    ],
}

products = []

for department, items in catalogue.items():
    for name, price in items:
        products.append({
            "product_id": f"P{len(products)+1:03d}",
            "product_name": name,
            "department": department,
            "base_price": price,
            "base_cost": round(
                price * rng.uniform(0.50, 0.75), 2
            ),
        })

products = pd.DataFrame(products)

# 3. Region master data
regions = pd.DataFrame({
    "region_id": ["R01", "R02", "R03", "R04", "R05"],
    "state": ["WA", "NSW", "VIC", "QLD", "SA"],
})

# 4. Generate transaction dates
dates = pd.date_range("2023-01-01", "2025-12-31")

# Simulate growth and seasonal demand
weights = (
    (1 + 0.12 * (dates.year - 2023))
    * np.where(dates.month.isin([11, 12]), 1.5, 1)
)

weights = np.asarray(weights, dtype=float)
weights /= weights.sum()

sales = pd.DataFrame({
    "transaction_id": [
        f"TXN{i:06d}" for i in range(1, N + 1)
    ],
    "date": rng.choice(dates, N, p=weights),
    "product_id": rng.choice(products["product_id"], N),
    "region_id": rng.choice(
        regions["region_id"],
        N,
        p=[0.20, 0.30, 0.25, 0.15, 0.10],
    ),
    "quantity": rng.integers(1, 8, N),
    "discount_pct": rng.choice(
        [0, 0.05, 0.10, 0.15, 0.20],
        N,
        p=[0.45, 0.20, 0.20, 0.10, 0.05],
    ),
})

sales = sales.merge(products, on="product_id")

year = sales["date"].dt.year - 2023

# Simulate selling-price growth and cost inflation
sales["unit_price"] = (
    sales["base_price"] * (1.03 ** year)
).round(2)

sales["unit_cost"] = (
    sales["base_cost"] * (1.07 ** year)
).round(2)

sales["revenue"] = (
    sales["quantity"]
    * sales["unit_price"]
    * (1 - sales["discount_pct"])
).round(2)

sales["cogs"] = (
    sales["quantity"] * sales["unit_cost"]
).round(2)

sales = sales[[
    "transaction_id", "date", "product_id",
    "region_id", "quantity", "unit_price",
    "unit_cost", "discount_pct", "revenue", "cogs"
]]

sales = sales.sort_values("date").reset_index(drop=True)

# 5. Generate monthly budgets
months = pd.date_range(
    "2023-01-01", "2025-12-01", freq="MS"
)

base_budgets = {
    "Electronics": 440_000,
    "Furniture": 150_000,
    "Home Appliances": 130_000,
    "Office Supplies": 15_000,
    "Accessories": 30_000,
}

budgets = []

for month in months:
    growth = 1.12 ** (month.year - 2023)
    season = 1.5 if month.month in [11, 12] else 1

    for department, base in base_budgets.items():
        target = base * growth * season

        budgets.append({
            "month": month,
            "department": department,
            "budget_revenue": round(target, 2),
            "budget_cogs": round(target * 0.65, 2),
            "budget_opex": round(target * 0.18, 2),
        })

budgets = pd.DataFrame(budgets)

# 6. Generate monthly operating expenses
expenses = []

expense_categories = {
    "Salaries": 0.50,
    "Rent": 0.20,
    "Marketing": 0.15,
    "Logistics": 0.10,
    "Utilities": 0.05,
}

for row in budgets.itertuples(index=False):
    inflation = 1.04 ** (row.month.year - 2023)

    for category, share in expense_categories.items():
        actual = (
            row.budget_opex
            * share
            * inflation
            * rng.uniform(0.90, 1.15)
        )

        expenses.append({
            "month": row.month,
            "department": row.department,
            "expense_category": category,
            "actual_expense": round(actual, 2),
        })

expenses = pd.DataFrame(expenses)

# 7. Export raw datasets
datasets = {
    "sales": sales,
    "products": products,
    "regions": regions,
    "budgets": budgets,
    "operating_expenses": expenses,
}

for name, df in datasets.items():
    df.to_csv(OUTPUT / f"{name}.csv", index=False)
    print(f"{name}.csv: {len(df):,} rows")

print("\nDataset generation successful!")
print(f"Files saved to: {OUTPUT}")

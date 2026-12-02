
from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
DB = DATA / "financial_analysis.db"

tables = {
    "sales": "sales.csv",
    "products": "products.csv",
    "regions": "regions.csv",
    "budgets": "budgets.csv",
    "operating_expenses": "operating_expenses.csv"
}

with sqlite3.connect(DB) as conn:

    for table, filename in tables.items():
        df = pd.read_csv(DATA / filename)

        df.to_sql(
            table,
            conn,
            if_exists="replace",
            index=False
        )

        print(f"{table}: {len(df):,} records loaded")

    # Create indexes for efficient queries
    conn.executescript("""
        CREATE UNIQUE INDEX IF NOT EXISTS
        idx_transaction ON sales(transaction_id);

        CREATE UNIQUE INDEX IF NOT EXISTS
        idx_product ON products(product_id);

        CREATE UNIQUE INDEX IF NOT EXISTS
        idx_region ON regions(region_id);

        CREATE INDEX IF NOT EXISTS
        idx_sales_product ON sales(product_id);

        CREATE INDEX IF NOT EXISTS
        idx_sales_date ON sales(date);

        CREATE INDEX IF NOT EXISTS
        idx_sales_region ON sales(region_id);

        CREATE UNIQUE INDEX IF NOT EXISTS
        idx_budget ON budgets(month, department);

        CREATE UNIQUE INDEX IF NOT EXISTS
        idx_expense ON operating_expenses(
            month, department, expense_category
        );
    """)

    print("\nDatabase tables:")

    result = conn.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
    """)

    for row in result:
        print(row[0])

print("\nDatabase created successfully!")
print(f"Location: {DB}")

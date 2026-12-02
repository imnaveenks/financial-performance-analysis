
from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

DB = ROOT / "data" / "processed" / "financial_analysis.db"
SQL = ROOT / "sql"
REPORTS = ROOT / "reports"

REPORTS.mkdir(exist_ok=True)

report_names = [
    "annual_financial_performance",
    "year_on_year_growth",
    "department_profitability",
    "budget_variance",
    "product_profitability",
    "expense_drivers"
]

with sqlite3.connect(DB) as conn:

    # Create the financial model
    conn.executescript(
        (SQL / "financial_model.sql").read_text()
    )

    # Export monthly financial model
    monthly = pd.read_sql_query(
        "SELECT * FROM monthly_financials",
        conn
    )

    monthly.to_csv(
        ROOT / "data" / "processed" / "monthly_financials.csv",
        index=False
    )

    print(f"Monthly financial records: {len(monthly)}")

    # Reconcile model totals against source data
    source = pd.read_sql_query("""
        SELECT
            SUM(revenue) AS revenue,
            SUM(cogs) AS cogs
        FROM sales
    """, conn).iloc[0]

    source_opex = conn.execute("""
        SELECT SUM(actual_expense)
        FROM operating_expenses
    """).fetchone()[0]

    assert len(monthly) == 180
    assert abs(monthly["revenue"].sum() - source["revenue"]) < 0.01
    assert abs(monthly["cogs"].sum() - source["cogs"]) < 0.01
    assert abs(monthly["operating_expenses"].sum() - source_opex) < 0.01

    print("Financial reconciliation: PASS")

    # Read individual analysis queries
    queries = [
        q.strip()
        for q in (SQL / "financial_analysis.sql")
        .read_text().split(";")
        if q.strip()
    ]

    assert len(queries) == len(report_names)

    for name, query in zip(report_names, queries):

        result = pd.read_sql_query(query, conn)

        print("\n" + "=" * 70)
        print(name.upper().replace("_", " "))
        print("=" * 70)
        print(result.to_string(index=False))

        result.to_csv(
            REPORTS / f"{name}.csv",
            index=False
        )

print("\nAll financial analyses completed!")

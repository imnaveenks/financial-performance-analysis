
DROP VIEW IF EXISTS monthly_financials;

CREATE VIEW monthly_financials AS

WITH sales_summary AS (
    SELECT
        s.month,
        p.department,
        SUM(s.revenue) AS revenue,
        SUM(s.cogs) AS cogs,
        SUM(s.quantity) AS units_sold,
        COUNT(*) AS transactions
    FROM sales s
    JOIN products p
        ON s.product_id = p.product_id
    GROUP BY s.month, p.department
),

expense_summary AS (
    SELECT
        SUBSTR(month, 1, 7) AS month,
        department,
        SUM(actual_expense) AS operating_expenses
    FROM operating_expenses
    GROUP BY SUBSTR(month, 1, 7), department
),

budget_summary AS (
    SELECT
        SUBSTR(month, 1, 7) AS month,
        department,
        SUM(budget_revenue) AS budget_revenue,
        SUM(budget_cogs) AS budget_cogs,
        SUM(budget_opex) AS budget_opex
    FROM budgets
    GROUP BY SUBSTR(month, 1, 7), department
)

SELECT
    b.month,
    SUBSTR(b.month, 1, 4) AS year,
    b.department,

    ROUND(COALESCE(s.revenue, 0), 2) AS revenue,
    ROUND(COALESCE(s.cogs, 0), 2) AS cogs,

    ROUND(
        COALESCE(s.revenue, 0)
        - COALESCE(s.cogs, 0), 2
    ) AS gross_profit,

    ROUND(
        COALESCE(e.operating_expenses, 0), 2
    ) AS operating_expenses,

    ROUND(
        COALESCE(s.revenue, 0)
        - COALESCE(s.cogs, 0)
        - COALESCE(e.operating_expenses, 0), 2
    ) AS operating_profit,

    COALESCE(s.units_sold, 0) AS units_sold,
    COALESCE(s.transactions, 0) AS transactions,

    b.budget_revenue,
    b.budget_cogs,
    b.budget_opex,

    ROUND(
        b.budget_revenue
        - b.budget_cogs
        - b.budget_opex, 2
    ) AS budget_operating_profit,

    ROUND(
        COALESCE(s.revenue, 0)
        - b.budget_revenue, 2
    ) AS revenue_variance,

    ROUND(
        COALESCE(e.operating_expenses, 0)
        - b.budget_opex, 2
    ) AS expense_variance

FROM budget_summary b

LEFT JOIN sales_summary s
    ON b.month = s.month
    AND b.department = s.department

LEFT JOIN expense_summary e
    ON b.month = e.month
    AND b.department = e.department;

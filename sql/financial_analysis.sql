
-- Q1: Annual financial performance

SELECT
    year,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(SUM(cogs), 2) AS cogs,
    ROUND(SUM(gross_profit), 2) AS gross_profit,
    ROUND(SUM(operating_expenses), 2) AS opex,
    ROUND(SUM(operating_profit), 2) AS operating_profit,

    ROUND(
        100.0 * SUM(gross_profit)
        / NULLIF(SUM(revenue), 0), 2
    ) AS gross_margin_pct,

    ROUND(
        100.0 * SUM(operating_profit)
        / NULLIF(SUM(revenue), 0), 2
    ) AS operating_margin_pct

FROM monthly_financials
GROUP BY year
ORDER BY year;


-- Q2: Year-on-year revenue and profit growth

WITH annual AS (
    SELECT
        year,
        SUM(revenue) AS revenue,
        SUM(operating_profit) AS profit
    FROM monthly_financials
    GROUP BY year
),

comparison AS (
    SELECT *,
        LAG(revenue) OVER (
            ORDER BY year
        ) AS previous_revenue,

        LAG(profit) OVER (
            ORDER BY year
        ) AS previous_profit
    FROM annual
)

SELECT
    year,
    ROUND(revenue, 2) AS revenue,
    ROUND(profit, 2) AS operating_profit,

    ROUND(
        100.0 * (revenue - previous_revenue)
        / NULLIF(previous_revenue, 0), 2
    ) AS revenue_growth_pct,

    ROUND(
        100.0 * (profit - previous_profit)
        / NULLIF(previous_profit, 0), 2
    ) AS profit_growth_pct

FROM comparison
ORDER BY year;


-- Q3: Department profitability in 2025

SELECT
    department,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(SUM(gross_profit), 2) AS gross_profit,
    ROUND(SUM(operating_profit), 2) AS operating_profit,

    ROUND(
        100.0 * SUM(operating_profit)
        / NULLIF(SUM(revenue), 0), 2
    ) AS operating_margin_pct

FROM monthly_financials
WHERE year = '2025'
GROUP BY department
ORDER BY operating_profit DESC;


-- Q4: Budget versus actual performance

SELECT
    department,
    ROUND(SUM(budget_revenue), 2) AS budget_revenue,
    ROUND(SUM(revenue), 2) AS actual_revenue,
    ROUND(SUM(revenue_variance), 2) AS revenue_variance,

    ROUND(
        100.0 * SUM(revenue_variance)
        / NULLIF(SUM(budget_revenue), 0), 2
    ) AS revenue_variance_pct,

    ROUND(SUM(expense_variance), 2)
        AS expense_variance,

    ROUND(
        SUM(operating_profit)
        - SUM(budget_operating_profit), 2
    ) AS profit_variance

FROM monthly_financials
WHERE year = '2025'
GROUP BY department
ORDER BY revenue_variance ASC;


-- Q5: Product gross profitability

SELECT
    p.product_name,
    p.department,
    SUM(s.quantity) AS units_sold,
    ROUND(SUM(s.revenue), 2) AS revenue,
    ROUND(SUM(s.gross_profit), 2) AS gross_profit,

    ROUND(
        100.0 * SUM(s.gross_profit)
        / NULLIF(SUM(s.revenue), 0), 2
    ) AS gross_margin_pct

FROM sales s
JOIN products p
    ON s.product_id = p.product_id

WHERE s.year = 2025

GROUP BY p.product_id,
         p.product_name,
         p.department

ORDER BY gross_profit DESC;


-- Q6: Operating expense drivers

SELECT
    expense_category,

    ROUND(
        SUM(CASE
            WHEN SUBSTR(month, 1, 4) = '2024'
            THEN actual_expense ELSE 0
        END), 2
    ) AS expense_2024,

    ROUND(
        SUM(CASE
            WHEN SUBSTR(month, 1, 4) = '2025'
            THEN actual_expense ELSE 0
        END), 2
    ) AS expense_2025,

    ROUND(
        SUM(CASE
            WHEN SUBSTR(month, 1, 4) = '2025'
            THEN actual_expense ELSE 0
        END)
        -
        SUM(CASE
            WHEN SUBSTR(month, 1, 4) = '2024'
            THEN actual_expense ELSE 0
        END), 2
    ) AS expense_increase

FROM operating_expenses
GROUP BY expense_category
ORDER BY expense_increase DESC;

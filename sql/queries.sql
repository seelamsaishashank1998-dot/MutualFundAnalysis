-- 1. Top 5 funds by AUM
SELECT scheme_name, aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- 2. Average NAV by AMFI Code
SELECT amfi_code, AVG(nav) AS average_nav
FROM fact_nav
GROUP BY amfi_code;

-- 3. Transaction count by State
SELECT state, COUNT(*) AS total_transactions
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;

-- 4. Funds with Expense Ratio less than 1%
SELECT scheme_name, expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1;

-- 5. Average 3-Year Return
SELECT AVG(return_3yr_pct) AS avg_return_3yr
FROM fact_performance;

-- 6. Number of Transactions by Type
SELECT transaction_type, COUNT(*) AS total
FROM fact_transactions
GROUP BY transaction_type;

-- 7. Number of Investors by KYC Status
SELECT kyc_status, COUNT(*) AS investors
FROM fact_transactions
GROUP BY kyc_status;

-- 8. Average Investment Amount by State
SELECT state, AVG(amount_inr) AS avg_amount
FROM fact_transactions
GROUP BY state;

-- 9. Top 10 Funds by 5-Year Return
SELECT scheme_name, return_5yr_pct
FROM fact_performance
ORDER BY return_5yr_pct DESC
LIMIT 10;

-- 10. Risk Grade Distribution
SELECT risk_grade, COUNT(*) AS total_funds
FROM fact_performance
GROUP BY risk_grade;
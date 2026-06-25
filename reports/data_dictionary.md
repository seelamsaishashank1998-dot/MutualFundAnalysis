# Data Dictionary

## 01_fund_master.csv

| Column | Data Type | Description |
|--------|-----------|-------------|
| amfi_code | Integer | Unique AMFI Scheme Code |
| fund_house | Text | Mutual Fund Company |
| scheme_name | Text | Name of the Mutual Fund Scheme |
| category | Text | Fund Category |
| sub_category | Text | Fund Sub Category |
| plan | Text | Regular/Direct Plan |
| launch_date | Date | Scheme Launch Date |
| benchmark | Text | Benchmark Index |
| expense_ratio_pct | Float | Expense Ratio (%) |
| exit_load_pct | Float | Exit Load (%) |
| min_sip_amount | Float | Minimum SIP Amount |
| min_lumpsum_amount | Float | Minimum Lumpsum Amount |
| fund_manager | Text | Fund Manager |
| risk_category | Text | Risk Level |
| sebi_category_code | Text | SEBI Category Code |

## 02_nav_history.csv

| Column | Data Type | Description |
|--------|-----------|-------------|
| amfi_code | Integer | Scheme Code |
| date | Date | NAV Date |
| nav | Float | Net Asset Value |

## 08_investor_transactions.csv

| Column | Data Type | Description |
|--------|-----------|-------------|
| investor_id | Text | Investor Identifier |
| transaction_date | Date | Transaction Date |
| transaction_type | Text | SIP / Lumpsum / Redemption |
| amount_inr | Float | Investment Amount |
| state | Text | Investor State |
| city | Text | Investor City |
| payment_mode | Text | Payment Method |
| kyc_status | Text | Investor KYC Status |

## 07_scheme_performance.csv

| Column | Data Type | Description |
|--------|-----------|-------------|
| return_1yr_pct | Float | One-Year Return |
| return_3yr_pct | Float | Three-Year Return |
| return_5yr_pct | Float | Five-Year Return |
| alpha | Float | Alpha Measure |
| beta | Float | Beta Measure |
| sharpe_ratio | Float | Sharpe Ratio |
| expense_ratio_pct | Float | Expense Ratio |
| risk_grade | Text | Risk Grade |
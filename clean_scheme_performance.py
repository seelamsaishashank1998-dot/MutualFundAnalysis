import pandas as pd
import os

# Load dataset
df = pd.read_csv("data/raw/07_scheme_performance.csv")

print("Original Shape:", df.shape)

# Columns that should contain numeric return values
return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct"
]

# Convert to numeric (invalid values become NaN)
for col in return_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Count missing numeric values (anomalies)
anomalies = df[return_columns].isnull().sum().sum()

# Validate expense ratio range (0.1% - 2.5%)
invalid_expense = (
    (df["expense_ratio_pct"] < 0.1) |
    (df["expense_ratio_pct"] > 2.5)
).sum()

# Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/07_scheme_performance_cleaned.csv"
df.to_csv(output_file, index=False)

print("\nCleaning Completed Successfully!")
print("--------------------------------")
print("Final Shape:", df.shape)
print("Numeric Anomalies Found:", anomalies)
print("Invalid Expense Ratio Records:", invalid_expense)
print("Cleaned file saved to:", output_file)
import pandas as pd
import os

# Load the dataset
df = pd.read_csv("data/raw/02_nav_history.csv")

print("Original Shape:", df.shape)

# 1. Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

# 2. Sort by AMFI code and date
df = df.sort_values(by=["amfi_code", "date"])

# 3. Forward-fill missing NAV values
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# 4. Remove duplicate rows
duplicates = df.duplicated().sum()
df = df.drop_duplicates()

# 5. Validate NAV > 0
invalid_nav = (df["nav"] <= 0).sum()

# Create processed folder if it doesn't exist
os.makedirs("data/processed", exist_ok=True)

# Save cleaned dataset
output_file = "data/processed/02_nav_history_cleaned.csv"
df.to_csv(output_file, index=False)

print("\nCleaning Completed Successfully!")
print("--------------------------------")
print("Final Shape:", df.shape)
print("Duplicates Removed:", duplicates)
print("Invalid NAV Values:", invalid_nav)
print("Cleaned file saved to:", output_file)
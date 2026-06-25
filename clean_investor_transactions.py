import pandas as pd
import os

# Load dataset
df = pd.read_csv("data/raw/08_investor_transactions.csv")

print("Original Shape:", df.shape)

# 1. Convert transaction_date to datetime
df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# 2. Standardize transaction_type values
df["transaction_type"] = (
    df["transaction_type"]
    .str.strip()
    .str.title()
)

# Replace common variations with standard values
df["transaction_type"] = df["transaction_type"].replace({
    "Sip": "SIP",
    "Lumpsum": "Lumpsum",
    "Redemption": "Redemption"
})

# 3. Keep only valid transaction types
valid_types = ["SIP", "Lumpsum", "Redemption"]
df = df[df["transaction_type"].isin(valid_types)]

# 4. Validate amount > 0
invalid_amounts = (df["amount_inr"] <= 0).sum()
df = df[df["amount_inr"] > 0]

# 5. Standardize KYC status
df["kyc_status"] = (
    df["kyc_status"]
    .str.strip()
    .str.title()
)

valid_kyc = ["Verified", "Pending", "Rejected"]
invalid_kyc = (~df["kyc_status"].isin(valid_kyc)).sum()

# Create processed folder if it doesn't exist
os.makedirs("data/processed", exist_ok=True)

# Save cleaned dataset
output_file = "data/processed/08_investor_transactions_cleaned.csv"
df.to_csv(output_file, index=False)

print("\nCleaning Completed Successfully!")
print("--------------------------------")
print("Final Shape:", df.shape)
print("Invalid Amounts Removed:", invalid_amounts)
print("Invalid KYC Status Records:", invalid_kyc)
print("Cleaned file saved to:", output_file)
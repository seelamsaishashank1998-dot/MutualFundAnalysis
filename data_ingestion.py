import pandas as pd
import os

data_folder = "data/raw"

csv_files = [file for file in os.listdir(data_folder) if file.endswith(".csv")]

print("=" * 60)
print("DATA INGESTION REPORT")
print("=" * 60)

for file in csv_files:
    print(f"\nLoading: {file}")

    filepath = os.path.join(data_folder, file)
    df = pd.read_csv(filepath)

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("-" * 60)
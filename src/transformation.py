import pandas as pd
import os
from validation import validate_data
print("Reading processed parquet...")

df = pd.read_parquet("data/processed/transactions_parquet.parquet")
validate_data(df)

df["transaction_date"] = pd.to_datetime(df["transaction_date"])

df["high_value_flag"] = (df["transaction_amount"] > 300).astype(int)
df["transaction_month"] = df["transaction_date"].dt.month

# Create partitioned output directory
base_path = "data/curated_partitioned"
os.makedirs(base_path, exist_ok=True)

print("Writing partitioned curated layer...")

for region in df["region"].unique():
    region_df = df[df["region"] == region]
    region_path = f"{base_path}/region={region}"
    os.makedirs(region_path, exist_ok=True)
    region_df.to_parquet(f"{region_path}/data.parquet", index=False)

print("Partitioned transformation complete.")
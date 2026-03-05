import pandas as pd
import json
import os
from datetime import datetime

print("Generating metadata catalog...")

curated_path = "data/curated_partitioned"

# Find one parquet file to extract schema
sample_file = None
for root, dirs, files in os.walk(curated_path):
    for file in files:
        if file.endswith(".parquet"):
            sample_file = os.path.join(root, file)
            break
    if sample_file:
        break

if not sample_file:
    print(" No parquet files found in curated_partitioned.")
    exit()

df = pd.read_parquet(sample_file)

schema = {}
for col in df.columns:
    schema[col] = str(df[col].dtype)

catalog_entry = {
    "table_name": "transactions_curated",
    "location": curated_path,
    "columns": schema,
    "partition_column": "region",
    "last_updated": str(datetime.now())
}

os.makedirs("catalog", exist_ok=True)

with open("catalog/data_catalog.json", "w") as f:
    json.dump(catalog_entry, f, indent=4)

print(" Metadata catalog updated successfully.")
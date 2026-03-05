import pandas as pd
import os
import json

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"
STATE_FILE = "state/processed_files.json"

os.makedirs(PROCESSED_PATH, exist_ok=True)
os.makedirs("state", exist_ok=True)

if not os.path.exists(STATE_FILE):
    with open(STATE_FILE, "w") as f:
        json.dump({}, f)

with open(STATE_FILE, "r") as f:
    processed_files = json.load(f)

new_data = []

for file in os.listdir(RAW_PATH):
    if file.endswith(".csv") and file not in processed_files:
        print(f"Processing new file: {file}")
        df = pd.read_csv(os.path.join(RAW_PATH, file))
        new_data.append(df)
        processed_files[file] = "processed"

if new_data:
    combined_df = pd.concat(new_data, ignore_index=True)
    combined_df.to_parquet(
        os.path.join(PROCESSED_PATH, "transactions_parquet.parquet"),
        engine="pyarrow",
        index=False
    )

    with open(STATE_FILE, "w") as f:
        json.dump(processed_files, f)

    print("Incremental ingestion complete.")
else:
    print("No new files to process.")
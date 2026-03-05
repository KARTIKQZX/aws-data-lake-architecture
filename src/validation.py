import pandas as pd

print("Running data validation...")

df = pd.read_parquet("data/processed/transactions.parquet")

# Check for null values
if df.isnull().sum().sum() > 0:
    print(" Null values detected!")
else:
    print(" No null values found.")

# Check for negative transaction amounts
if (df["transaction_amount"] < 0).any():
    print(" Negative transaction amounts found!")
else:
    print(" Transaction amounts valid.")

# Check for duplicate records
if df.duplicated().any():
    print(" Duplicate records found!")
else:
    print(" No duplicate records.")

#  Validate schema
expected_columns = ["customer_id", "transaction_amount", "transaction_date", "region"]

if list(df.columns) == expected_columns:
    print(" Schema validation passed.")
else:
    print(" Schema mismatch detected.")

print("Data validation complete.")

def validate_data(df):

    if df["transaction_amount"].isnull().sum() > 0:
        raise ValueError("Null transaction amount detected")

    if (df["transaction_amount"] < 0).any():
        raise ValueError("Negative transaction detected")

    print("Data validation passed.")
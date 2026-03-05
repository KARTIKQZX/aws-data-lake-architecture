import duckdb
import os

print("Connecting to warehouse...")

# Ensure warehouse folder exists
os.makedirs("warehouse", exist_ok=True)

# Create local warehouse DB file
con = duckdb.connect("warehouse/analytics.db")

print("Loading curated data into warehouse...")

con.execute("""
CREATE OR REPLACE TABLE transactions AS
SELECT * FROM 'data/curated/transactions_curated.parquet'
""")

print("Running analytics query...")

result = con.execute("""
SELECT region,
       COUNT(*) as total_transactions,
       SUM(transaction_amount) as total_sales,
       AVG(transaction_amount) as avg_transaction
FROM transactions
GROUP BY region
ORDER BY total_sales DESC
""").fetchdf()

print(result)

print("Warehouse layer complete.")
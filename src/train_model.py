import pandas as pd
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

print("Loading curated dataset...")

df = pd.read_parquet("data/curated/transactions_curated.parquet")

# Create simple target variable
# Example: classify high value transaction
df["target"] = (df["transaction_amount"] > 300).astype(int)

features = ["transaction_amount", "transaction_month"]
X = df[features]
y = df["target"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training model...")

model = RandomForestClassifier()
model.fit(X_train, y_train)

print("Evaluating model...")

predictions = model.predict(X_test)
print(classification_report(y_test, predictions))

os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/risk_model.pkl")

print("Model training complete. Saved to models/")
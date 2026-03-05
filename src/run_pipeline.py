import os

print("Starting Data Lake Pipeline...\n")

print("Step 1: Ingestion")
os.system("python src/ingestion.py")

print("\nStep 2: Transformation")
os.system("python src/transformation.py")

print("\nStep 3: Catalog Update")
os.system("python src/catalog.py")

print("\nStep 4: Warehouse Update")
os.system("python src/warehouse.py")

print("\nStep 5: ML Training")
os.system("python src/train_model.py")

print("\nPipeline Execution Completed Successfully.")
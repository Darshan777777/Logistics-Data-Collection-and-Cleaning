
from pathlib import Path
import pandas as pd

# Locate the cleaned dataset
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "processed" / "yellow_tripdata_2024-01_clean.csv"

print("=" * 60)
print("WEEK 6 - DATASET INSPECTION")
print("=" * 60)

# Read a small sample first
sample = pd.read_csv(DATA_FILE, nrows=5)

print("\n1. COLUMN NAMES")
print(sample.columns.tolist())

print("\n2. FIRST FIVE ROWS")
print(sample.to_string(index=False))

print("\n3. DATA TYPES")
print(sample.dtypes)

print("\n4. FILE SIZE")
print(f"{DATA_FILE.stat().st_size / (1024**2):.2f} MB")

# Count rows without loading the entire dataset into memory
with open(DATA_FILE, "rb") as file:
    row_count = sum(1 for _ in file) - 1

print("\n5. TOTAL ROWS")
print(f"{row_count:,}")

print("\nDataset inspection completed!")

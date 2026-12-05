
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = (
    BASE_DIR / "data" / "processed"
    / "yellow_tripdata_2024-01_clean.csv"
)

CHUNK_SIZE = 250_000

counts = {
    "Non-positive distance": 0,
    "Negative fare": 0,
    "Negative total amount": 0,
    "Distance and negative fare": 0,
    "Negative fare and total": 0,
    "All three conditions": 0
}

flag_values = {}

print("=" * 60)
print("WEEK 6 - DETAILED QUALITY REVIEW")
print("=" * 60)

for chunk in pd.read_csv(
    DATA_FILE,
    chunksize=CHUNK_SIZE,
    dtype={"store_and_fwd_flag": "string"}
):

    distance_invalid = chunk["trip_distance"] <= 0
    fare_negative = chunk["fare_amount"] < 0
    total_negative = chunk["total_amount"] < 0

    counts["Non-positive distance"] += int(
        distance_invalid.sum()
    )

    counts["Negative fare"] += int(
        fare_negative.sum()
    )

    counts["Negative total amount"] += int(
        total_negative.sum()
    )

    counts["Distance and negative fare"] += int(
        (distance_invalid & fare_negative).sum()
    )

    counts["Negative fare and total"] += int(
        (fare_negative & total_negative).sum()
    )

    counts["All three conditions"] += int(
        (
            distance_invalid
            & fare_negative
            & total_negative
        ).sum()
    )

    values = chunk["store_and_fwd_flag"].value_counts(
        dropna=False
    )

    for value, count in values.items():
        key = "<MISSING>" if pd.isna(value) else str(value)
        flag_values[key] = (
            flag_values.get(key, 0) + int(count)
        )

print("\nINVALID RECORD OVERLAP")
for issue, count in counts.items():
    print(f"{issue}: {count:,}")

print("\nSTORE AND FORWARD FLAG VALUES")
for value, count in flag_values.items():
    print(f"{value}: {count:,}")

print("\nDetailed quality review completed!")

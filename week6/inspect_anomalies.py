
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = (
    BASE_DIR / "data" / "processed"
    / "yellow_tripdata_2024-01_clean.csv"
)

columns = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime",
    "passenger_count",
    "trip_distance",
    "fare_amount",
    "tip_amount",
    "total_amount",
    "trip_duration_minutes"
]

samples = []

for chunk in pd.read_csv(
    DATA_FILE,
    usecols=columns,
    chunksize=250_000
):
    unusual = chunk[
        (chunk["trip_distance"] <= 0)
        | (chunk["fare_amount"] < 0)
        | (chunk["total_amount"] < 0)
    ]

    if not unusual.empty:
        samples.append(unusual.head(4))

    if sum(len(x) for x in samples) >= 20:
        break

if samples:
    result = pd.concat(samples).head(20)

    print("=" * 60)
    print("SAMPLE OF UNUSUAL TAXI RECORDS")
    print("=" * 60)

    print(result.to_string(index=False))
else:
    print("No unusual records found.")


from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

FILE = (
    BASE_DIR / "data" / "processed"
    / "hourly_demand.csv"
)

df = pd.read_csv(FILE, parse_dates=["pickup_hour_datetime"])

print("=" * 60)
print("HOURLY DATA VALIDATION")
print("=" * 60)

print("\nEarliest pickup hour:")
print(df["pickup_hour_datetime"].min())

print("\nLatest pickup hour:")
print(df["pickup_hour_datetime"].max())

print("\nRecords by month:")
print(
    df.groupby(df["pickup_hour_datetime"].dt.to_period("M"))
    .size()
)

print("\nRecords outside January 2024:")
outside = df[
    df["pickup_hour_datetime"].dt.month != 1
]

print(outside.to_string(index=False))

print("\nDuplicate hourly timestamps:")
print(df["pickup_hour_datetime"].duplicated().sum())

print("\nMissing hourly timestamps within January:")
jan = df[
    df["pickup_hour_datetime"].dt.to_period("M")
    == "2024-01"
]

expected = pd.date_range(
    "2024-01-01 00:00:00",
    "2024-01-31 23:00:00",
    freq="h"
)

missing = expected.difference(
    pd.DatetimeIndex(jan["pickup_hour_datetime"])
)

print("Missing hours:", len(missing))
print(missing.tolist())

print("\nValidation completed!")

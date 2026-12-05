
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# WEEK 6: DATA CLEANING AND FEATURE PREPARATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = (
    BASE_DIR / "data" / "processed"
    / "yellow_tripdata_2024-01_clean.csv"
)

OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CHUNK_SIZE = 250_000

# Store hourly and pickup-zone aggregates
hourly_results = []
zone_results = []

quality_counts = {
    "Total records": 0,
    "Valid demand records": 0,
    "Invalid timestamps": 0,
    "Invalid durations": 0,
    "Zero or negative distance": 0,
    "Negative fare": 0,
    "Negative total amount": 0,
    "Valid distance records": 0,
    "Valid financial records": 0
}

print("=" * 65)
print("WEEK 6 - DATA CLEANING AND AGGREGATION")
print("=" * 65)

# Read the large dataset in manageable chunks
for chunk_number, chunk in enumerate(
    pd.read_csv(
        DATA_FILE,
        chunksize=CHUNK_SIZE,
        dtype={"store_and_fwd_flag": "string"}
    ),
    start=1
):

    # Parse pickup timestamp
    pickup_time = pd.to_datetime(
        chunk["tpep_pickup_datetime"],
        errors="coerce"
    )

    # Identify valid demand records
    valid_timestamp = pickup_time.notna()
    valid_duration = chunk["trip_duration_minutes"] > 0

    valid_demand = valid_timestamp & valid_duration

    # Identify distance and financial quality
    valid_distance = chunk["trip_distance"] > 0

    valid_financial = (
        (chunk["fare_amount"] >= 0)
        & (chunk["total_amount"] >= 0)
    )

    # Update quality statistics
    quality_counts["Total records"] += len(chunk)

    quality_counts["Valid demand records"] += int(
        valid_demand.sum()
    )

    quality_counts["Invalid timestamps"] += int(
        (~valid_timestamp).sum()
    )

    quality_counts["Invalid durations"] += int(
        (~valid_duration).sum()
    )

    quality_counts["Zero or negative distance"] += int(
        (~valid_distance).sum()
    )

    quality_counts["Negative fare"] += int(
        (chunk["fare_amount"] < 0).sum()
    )

    quality_counts["Negative total amount"] += int(
        (chunk["total_amount"] < 0).sum()
    )

    quality_counts["Valid distance records"] += int(
        (valid_demand & valid_distance).sum()
    )

    quality_counts["Valid financial records"] += int(
        (valid_demand & valid_financial).sum()
    )

    # Keep valid demand observations for aggregation
    valid = chunk.loc[valid_demand].copy()
    valid["pickup_time"] = pickup_time.loc[valid_demand]

    # Create hourly demand features
    valid["pickup_hour_datetime"] = (
        valid["pickup_time"].dt.floor("h")
    )

    valid["valid_distance"] = (
        valid["trip_distance"] > 0
    )

    valid["valid_financial"] = (
        (valid["fare_amount"] >= 0)
        & (valid["total_amount"] >= 0)
    )

    valid["distance_for_average"] = (
        valid["trip_distance"].where(valid["valid_distance"])
    )

    valid["fare_for_average"] = (
        valid["fare_amount"].where(valid["valid_financial"])
    )

    hourly = valid.groupby(
        "pickup_hour_datetime"
    ).agg(
        Requested_Trips=("pickup_time", "size"),
        Valid_Distance_Trips=("valid_distance", "sum"),
        Average_Trip_Distance_Miles=(
            "distance_for_average", "mean"
        ),
        Valid_Financial_Trips=("valid_financial", "sum"),
        Average_Fare=("fare_for_average", "mean")
    )

    hourly_results.append(hourly)

    # Aggregate demand by pickup zone
    zones = (
        valid.groupby("pulocationid")
        .size()
    )

    zone_results.append(zones)

    print(f"Processed chunk {chunk_number}")

# Combine hourly results from all chunks
hourly_final = pd.concat(hourly_results).groupby(level=0).sum(
    numeric_only=True
)
hourly = hourly.reset_index()
# Recalculate weighted averages using counts and means
# Use weighted sums reconstructed from the chunk averages
hourly_final["Average_Trip_Distance_Miles"] = (
    pd.concat(hourly_results)
    .assign(
        distance_sum=lambda x:
            x["Average_Trip_Distance_Miles"]
            * x["Valid_Distance_Trips"]
    )
    .groupby(level=0)["distance_sum"].sum()
    / hourly_final["Valid_Distance_Trips"].replace(0, pd.NA)
)

hourly_final["Average_Fare"] = (
    pd.concat(hourly_results)
    .assign(
        fare_sum=lambda x:
            x["Average_Fare"] * x["Valid_Financial_Trips"]
    )
    .groupby(level=0)["fare_sum"].sum()
    / hourly_final["Valid_Financial_Trips"].replace(0, pd.NA)
)

hourly_final = hourly_final.reset_index()

hourly_final["Pickup_Date"] = (
    hourly_final["pickup_hour_datetime"].dt.date
)

hourly_final["Pickup_Hour"] = (
    hourly_final["pickup_hour_datetime"].dt.hour
)

hourly_final["Day_Of_Week"] = (
    hourly_final["pickup_hour_datetime"].dt.day_name()
)
# Restrict analysis to January 2024
hourly_final = hourly_final[
    (hourly_final["pickup_hour_datetime"] >= "2024-01-01 00:00:00") &
    (hourly_final["pickup_hour_datetime"] <= "2024-01-31 23:00:00")
].copy()
hourly_final.to_csv(
    OUTPUT_DIR / "hourly_demand.csv",
    index=False
)

# Combine pickup-zone demand
zone_final = (
    pd.concat(zone_results)
    .groupby(level=0)
    .sum()
    .reset_index()
)

zone_final.columns = ["Pickup_Zone", "Trip_Count"]

zone_final = zone_final.sort_values(
    "Trip_Count", ascending=False
)

zone_final.to_csv(
    OUTPUT_DIR / "pickup_zone_demand.csv",
    index=False
)

# Save quality report
quality_report = pd.DataFrame(
    list(quality_counts.items()),
    columns=["Quality_Metric", "Record_Count"]
)

quality_report.to_csv(
    BASE_DIR / "outputs" / "final_data_quality_report.csv",
    index=False
)

# Display results
print("\n" + "=" * 65)
print("DATA CLEANING SUMMARY")
print("=" * 65)

for metric, count in quality_counts.items():
    print(f"{metric}: {count:,}")

print("\nHourly demand records:", len(hourly_final))
print("Pickup zones:", len(zone_final))

print("\nTop 10 pickup zones:")
print(zone_final.head(10).to_string(index=False))

print("\nGenerated files:")
print("- data/processed/hourly_demand.csv")
print("- data/processed/pickup_zone_demand.csv")
print("- outputs/final_data_quality_report.csv")

print("\nWeek 6 data preparation completed successfully!")

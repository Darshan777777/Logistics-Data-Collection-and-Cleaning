
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"

hourly = pd.read_csv(
    DATA_DIR / "hourly_demand.csv",
    parse_dates=["pickup_hour_datetime"]
)

zones = pd.read_csv(
    DATA_DIR / "pickup_zone_demand.csv"
)

demand_by_hour = (
    hourly.assign(
        Hour=hourly["pickup_hour_datetime"].dt.hour
    )
    .groupby("Hour")["Requested_Trips"]
    .mean()
)

demand_by_day = (
    hourly.groupby("Day_Of_Week")["Requested_Trips"]
    .mean()
)

summary = {
    "Total_Trips": int(hourly["Requested_Trips"].sum()),
    "Hourly_Records": len(hourly),
    "Average_Hourly_Demand": round(
        hourly["Requested_Trips"].mean(), 2
    ),
    "Peak_Hour": int(demand_by_hour.idxmax()),
    "Lowest_Demand_Hour": int(demand_by_hour.idxmin()),
    "Busiest_Day": demand_by_day.idxmax(),
    "Busiest_Pickup_Zone": int(
        zones.loc[zones["Trip_Count"].idxmax(), "Pickup_Zone"]
    ),
    "Average_Hourly_Average_Distance_Miles": round(
        hourly["Average_Trip_Distance_Miles"].mean(), 2
    ),
    "Average_Hourly_Average_Fare": round(
        hourly["Average_Fare"].mean(), 2
    )
}

summary_df = pd.DataFrame(
    list(summary.items()),
    columns=["Metric", "Value"]
)

summary_df.to_csv(
    OUTPUT_DIR / "eda_summary.csv",
    index=False
)

print("=" * 60)
print("WEEK 6 EDA SUMMARY")
print("=" * 60)
print(summary_df.to_string(index=False))
print("\nEDA summary saved successfully!")

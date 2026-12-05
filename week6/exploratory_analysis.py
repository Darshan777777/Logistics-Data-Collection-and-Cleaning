
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Project directories
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"
VISUAL_DIR = BASE_DIR / "visualizations"

OUTPUT_DIR.mkdir(exist_ok=True)
VISUAL_DIR.mkdir(exist_ok=True)

# Load January 2024 aggregated data
hourly = pd.read_csv(
    DATA_DIR / "hourly_demand.csv",
    parse_dates=["pickup_hour_datetime"]
)

zones = pd.read_csv(
    DATA_DIR / "pickup_zone_demand.csv"
)

print("=" * 65)
print("WEEK 6 - EXPLORATORY DATA ANALYSIS")
print("=" * 65)

print("\nHOURLY DATASET OVERVIEW")
print("-" * 65)
print("Number of hourly records:", len(hourly))
print("Date range:",
      hourly["pickup_hour_datetime"].min(),
      "to",
      hourly["pickup_hour_datetime"].max())

print("\nTotal requested trips:",
      hourly["Requested_Trips"].sum())

print("Average hourly demand:",
      round(hourly["Requested_Trips"].mean(), 2))

print("Peak hourly demand:",
      hourly["Requested_Trips"].max())

print("Lowest hourly demand:",
      hourly["Requested_Trips"].min())

print("\nTOP 10 PICKUP ZONES")
print("-" * 65)
print(zones.nlargest(10, "Trip_Count").to_string(index=False))

print("\nEDA data loading completed successfully!")

# --------------------------------------------------
# 1. HOURLY TRIP DEMAND
# --------------------------------------------------

plt.figure(figsize=(14, 6))

plt.plot(
    hourly["pickup_hour_datetime"],
    hourly["Requested_Trips"],
    linewidth=1
)

plt.title("Hourly NYC Yellow Taxi Demand - January 2024")
plt.xlabel("Date")
plt.ylabel("Number of Trips")
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)

plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "hourly_demand.png",
    dpi=300
)

plt.show()

print("\nHourly demand visualization saved successfully!")

# --------------------------------------------------
# 2. AVERAGE DEMAND BY HOUR OF DAY
# --------------------------------------------------

hourly["Hour"] = hourly["pickup_hour_datetime"].dt.hour

demand_by_hour = (
    hourly.groupby("Hour")["Requested_Trips"]
    .mean()
    .reset_index()
)

demand_by_hour.to_csv(
    OUTPUT_DIR / "demand_by_hour.csv",
    index=False
)

plt.figure(figsize=(12, 6))

plt.bar(
    demand_by_hour["Hour"],
    demand_by_hour["Requested_Trips"]
)

plt.title("Average Taxi Demand by Hour of Day")
plt.xlabel("Hour of Day (0-23)")
plt.ylabel("Average Number of Trips")
plt.xticks(range(24))
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "demand_by_hour.png",
    dpi=300
)

plt.show()

print("\nAVERAGE DEMAND BY HOUR")
print(demand_by_hour.to_string(index=False))

print("\nPeak demand hour:",
      int(demand_by_hour.loc[
          demand_by_hour["Requested_Trips"].idxmax(), "Hour"
      ]))

print("\nDemand-by-hour visualization saved successfully!")

# --------------------------------------------------
# 3. AVERAGE DEMAND BY DAY OF WEEK
# --------------------------------------------------

day_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

demand_by_day = (
    hourly.groupby("Day_Of_Week")["Requested_Trips"]
    .mean()
    .reindex(day_order)
    .reset_index()
)

demand_by_day.to_csv(
    OUTPUT_DIR / "demand_by_day.csv",
    index=False
)

plt.figure(figsize=(11, 6))

plt.bar(
    demand_by_day["Day_Of_Week"],
    demand_by_day["Requested_Trips"]
)

plt.title("Average Hourly Taxi Demand by Day of Week")
plt.xlabel("Day of Week")
plt.ylabel("Average Trips per Hour")
plt.xticks(rotation=30)
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "demand_by_day.png",
    dpi=300
)

plt.show()

print("\nAVERAGE DEMAND BY DAY OF WEEK")
print(demand_by_day.to_string(index=False))

print("\nBusiest day:",
      demand_by_day.loc[
          demand_by_day["Requested_Trips"].idxmax(),
          "Day_Of_Week"
      ])

print("\nDay-of-week visualization saved successfully!")

# --------------------------------------------------
# 4. TOP 10 PICKUP ZONES
# --------------------------------------------------

top_zones = zones.nlargest(10, "Trip_Count").sort_values(
    "Trip_Count",
    ascending=True
)

plt.figure(figsize=(11, 7))

plt.barh(
    top_zones["Pickup_Zone"].astype(str),
    top_zones["Trip_Count"]
)

plt.title("Top 10 NYC Yellow Taxi Pickup Zones")
plt.xlabel("Total Number of Trips")
plt.ylabel("Pickup Zone ID")
plt.grid(axis="x", alpha=0.3)

plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "top_10_pickup_zones.png",
    dpi=300
)

plt.show()

print("\nTop pickup zone:",
      int(zones.loc[zones["Trip_Count"].idxmax(), "Pickup_Zone"]))

print("\nTop 10 pickup zone visualization saved successfully!")

# --------------------------------------------------
# 5. DEMAND HEATMAP: DAY VS HOUR
# --------------------------------------------------

hourly["Date"] = hourly["pickup_hour_datetime"].dt.day

heatmap_data = hourly.pivot(
    index="Date",
    columns="Hour",
    values="Requested_Trips"
)

plt.figure(figsize=(16, 9))

plt.imshow(
    heatmap_data,
    aspect="auto",
    interpolation="nearest"
)

plt.colorbar(label="Number of Trips")

plt.title("NYC Taxi Demand Heatmap - January 2024")
plt.xlabel("Hour of Day")
plt.ylabel("Day of January")

plt.xticks(range(24), range(24))
plt.yticks(
    range(len(heatmap_data.index)),
    heatmap_data.index
)

plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "demand_heatmap.png",
    dpi=300
)

plt.show()

print("\nDemand heatmap saved successfully!")

# --------------------------------------------------
# 6. TRIP DISTANCE AND FARE DISTRIBUTIONS
# --------------------------------------------------

# Trip distance distribution
plt.figure(figsize=(11, 6))

plt.hist(
    hourly["Average_Trip_Distance_Miles"].dropna(),
    bins=30,
    edgecolor="black"
)

plt.title("Distribution of Average Hourly Trip Distance")
plt.xlabel("Average Trip Distance (Miles)")
plt.ylabel("Number of Hours")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "trip_distance_distribution.png",
    dpi=300
)

plt.show()

# Average fare distribution
plt.figure(figsize=(11, 6))

plt.hist(
    hourly["Average_Fare"].dropna(),
    bins=30,
    edgecolor="black"
)

plt.title("Distribution of Average Hourly Taxi Fare")
plt.xlabel("Average Fare")
plt.ylabel("Number of Hours")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "fare_distribution.png",
    dpi=300
)

plt.show()

print("\nAVERAGE TRIP DISTANCE:")
print(round(hourly["Average_Trip_Distance_Miles"].mean(), 2), "miles")

print("\nAVERAGE FARE:")
print(round(hourly["Average_Fare"].mean(), 2))

print("\nDistance and fare distribution charts saved successfully!")

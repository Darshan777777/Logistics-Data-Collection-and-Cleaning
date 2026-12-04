
"""
Week 5: Logistics Operations Simulation
Part 1: Load and validate the Week 4 supply-chain datasets.
"""

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set the project directories.
BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
VISUAL_DIR = BASE_DIR / "visualizations"

# Create output directories if they do not exist.
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
VISUAL_DIR.mkdir(parents=True, exist_ok=True)

# Load the Week 4 supply-chain datasets.
transport = pd.read_csv(
    PROJECT_DIR / "week4" / "data" / "transportation_costs.csv"
)

capacity = pd.read_csv(
    PROJECT_DIR / "week4" / "data" / "warehouse_capacity.csv"
)

demand = pd.read_csv(
    PROJECT_DIR / "week4" / "data" / "distribution_demand.csv"
)

# Display dataset information.
print("=" * 55)
print("WEEK 5 - LOGISTICS SIMULATION")
print("=" * 55)

print("\nTransportation Costs:")
print(transport)

print("\nWarehouse Capacity:")
print(capacity)

print("\nDistribution Centre Demand:")
print(demand)

# Check that the datasets loaded correctly.
print("\nDataset Shapes:")
print("Transportation:", transport.shape)
print("Capacity:", capacity.shape)
print("Demand:", demand.shape)

print("\nAll Week 4 datasets loaded successfully!")

# ============================================================
# PART 2: LOGISTICS SIMULATION MODEL
# ============================================================

# Simulation settings
DAYS = 30
REPLICATIONS = 100
RANDOM_SEED = 42

# Operational scenarios
SCENARIOS = {
    "Baseline": {
        "demand_factor": 1.00,
        "traffic_factor": 1.00,
        "fleet_factor": 1.00
    },
    "High Demand": {
        "demand_factor": 1.20,
        "traffic_factor": 1.00,
        "fleet_factor": 1.00
    },
    "Traffic Disruption": {
        "demand_factor": 1.00,
        "traffic_factor": 1.50,
        "fleet_factor": 1.00
    },
    "Limited Fleet": {
        "demand_factor": 1.00,
        "traffic_factor": 1.00,
        "fleet_factor": 0.70
    },
    "Combined Disruption": {
        "demand_factor": 1.20,
        "traffic_factor": 1.50,
        "fleet_factor": 0.70
    }
}


def simulate_scenario(scenario_name, settings, seed):
    """
    Simulate 30 days of warehouse-to-distribution-centre
    operations for one scenario.

    Randomness represents daily demand variation,
    traffic variation, and vehicle availability.
    """

    rng = np.random.default_rng(seed)

    # Prepare route and warehouse information.
    routes = transport.copy()
    warehouse_limits = capacity.set_index("Warehouse")[
        "Supply_Capacity"
    ].to_dict()

    total_capacity = sum(warehouse_limits.values())

    # Convert original monthly demand into daily demand.
    daily_demand = (
        demand.set_index("Distribution_Centre")["Demand"] / DAYS
    ).to_dict()

    # Simulated fleet capacity: 20 vehicle-loads per day.
    base_fleet_capacity = 16

    daily_records = []

    for day in range(1, DAYS + 1):

        # Generate random demand for each distribution centre.
        requested = {
            centre: max(
                0,
                int(round(
                    average * settings["demand_factor"]
                    * rng.normal(1.0, 0.10)
                ))
            )
            for centre, average in daily_demand.items()
        }

        # Generate daily warehouse supply availability.
        available = {
    warehouse: int(
        (capacity_value / DAYS) * rng.uniform(0.85, 1.0)
    )
    for warehouse, capacity_value
    in warehouse_limits.items()
}

        # Calculate total available fleet capacity.
        fleet_capacity = int(
            base_fleet_capacity
            * settings["fleet_factor"]
            * rng.uniform(0.90, 1.10)
        )

        # Convert fleet capacity into available units.
        # Each vehicle carries approximately 3 units.
        transport_capacity = fleet_capacity * 3

        # Calculate route travel times with random traffic.
        routes["Actual_Time"] = (
            routes["Delivery_Time"]
            * settings["traffic_factor"]
            * rng.uniform(0.85, 1.25, len(routes))
        )

        remaining_supply = available.copy()
        delivered = {centre: 0 for centre in requested}

        # Prioritize lower-cost routes with shorter delivery times.
        sorted_routes = routes.sort_values(
            ["Cost_Per_Unit", "Actual_Time"]
        )

        remaining_transport_capacity = transport_capacity
        total_cost = 0
        total_delivery_time = 0
        total_route_units = 0
        on_time_units = 0

        # Allocate available supply to distribution centres.
        for _, route in sorted_routes.iterrows():

            warehouse = route["Warehouse"]
            centre = route["Distribution_Centre"]

            needed = requested[centre] - delivered[centre]

            shipment = min(
                needed,
                remaining_supply[warehouse],
                remaining_transport_capacity
            )

            if shipment <= 0:
                continue

            delivered[centre] += shipment
            remaining_supply[warehouse] -= shipment
            remaining_transport_capacity -= shipment

            total_cost += shipment * route["Cost_Per_Unit"]
            total_delivery_time += shipment * route["Actual_Time"]
            total_route_units += shipment

            # Count only shipments delivered within the 6-day limit.
            if route["Actual_Time"] <= 6:
                on_time_units += shipment

        total_requested = sum(requested.values())
        total_delivered = sum(delivered.values())

        unfulfilled = total_requested - total_delivered

        average_delivery_time = (
            total_delivery_time / total_route_units
            if total_route_units > 0 else 0
        )

        on_time_rate = (
            on_time_units / total_delivered * 100
            if total_delivered > 0 else 0
        )

        daily_records.append({
            "Scenario": scenario_name,
            "Day": day,
            "Requested_Units": total_requested,
            "Delivered_Units": total_delivered,
            "Unfulfilled_Units": unfulfilled,
            "Service_Level_Percent": (
                total_delivered / total_requested * 100
                if total_requested > 0 else 0
            ),
            "On_Time_Percent": on_time_rate,
            "Average_Delivery_Time": average_delivery_time,
            "Transportation_Cost": total_cost,
            "Warehouse_Utilization_Percent": (
                total_delivered / sum(available.values()) * 100
                if sum(available.values()) > 0 else 0
            )
        })

    return daily_records


print("\nSimulation model defined successfully!")
print("Scenarios configured:", len(SCENARIOS))
print("Simulation duration:", DAYS, "days")
print("Replications per scenario:", REPLICATIONS)

# ============================================================
# PART 3: RUN ALL SIMULATION EXPERIMENTS
# ============================================================

all_results = []

for scenario_index, (scenario_name, settings) in enumerate(
    SCENARIOS.items()
):

    print(f"\nRunning scenario: {scenario_name}")

    for replication in range(1, REPLICATIONS + 1):

        # Use a different reproducible random seed for each run.
        seed = RANDOM_SEED + scenario_index * 1000 + replication

        results = simulate_scenario(
            scenario_name,
            settings,
            seed
        )

        # Record which replication produced each daily result.
        for record in results:
            record["Replication"] = replication

        all_results.extend(results)

# Convert all simulation records into a DataFrame.
simulation_df = pd.DataFrame(all_results)

# Save the daily simulation results.
daily_output = OUTPUT_DIR / "daily_simulation_results.csv"
simulation_df.to_csv(daily_output, index=False)

print("\nAll simulation experiments completed!")
print("Total daily records:", len(simulation_df))
print("Expected daily records:", len(SCENARIOS) * REPLICATIONS * DAYS)
print("Saved:", daily_output)


# ============================================================
# PART 4: CALCULATE REPLICATION-LEVEL PERFORMANCE
# ============================================================

replication_results = (
    simulation_df
    .groupby(["Scenario", "Replication"])
    .agg(
        Total_Requested=("Requested_Units", "sum"),
        Total_Delivered=("Delivered_Units", "sum"),
        Total_Unfulfilled=("Unfulfilled_Units", "sum"),
        Total_Cost=("Transportation_Cost", "sum"),
        Average_Delivery_Time=("Average_Delivery_Time", "mean"),
        Average_On_Time_Percent=("On_Time_Percent", "mean"),
        Average_Warehouse_Utilization=(
            "Warehouse_Utilization_Percent", "mean"
        )
    )
    .reset_index()
)

# Calculate service level using total units across all 30 days.
replication_results["Service_Level_Percent"] = (
    replication_results["Total_Delivered"]
    / replication_results["Total_Requested"] * 100
)

replication_output = OUTPUT_DIR / "replication_results.csv"
replication_results.to_csv(replication_output, index=False)


# ============================================================
# PART 5: SCENARIO-LEVEL STATISTICAL SUMMARY
# ============================================================

scenario_summary = (
    replication_results
    .groupby("Scenario")
    .agg(
        Average_Requested=("Total_Requested", "mean"),
        Average_Delivered=("Total_Delivered", "mean"),
        Average_Unfulfilled=("Total_Unfulfilled", "mean"),
        Average_Service_Level=("Service_Level_Percent", "mean"),
        Service_Level_Std=("Service_Level_Percent", "std"),
        Average_Transportation_Cost=("Total_Cost", "mean"),
        Cost_Std=("Total_Cost", "std"),
        Average_Delivery_Time=("Average_Delivery_Time", "mean"),
        Average_On_Time=("Average_On_Time_Percent", "mean"),
        Average_Warehouse_Utilization=(
            "Average_Warehouse_Utilization", "mean"
        )
    )
    .reset_index()
    .round(2)
)

summary_output = OUTPUT_DIR / "scenario_summary.csv"
scenario_summary.to_csv(summary_output, index=False)

print("\n" + "=" * 75)
print("WEEK 5 - SCENARIO PERFORMANCE SUMMARY")
print("=" * 75)

print(scenario_summary.to_string(index=False))

print("\nSaved statistical results:")
print(replication_output)
print(summary_output)

# ============================================================
# PART 6: VISUALIZATION AND SCENARIO COMPARISON
# ============================================================

sns.set_theme(style="whitegrid")

# Load the scenario summary generated above.
summary = pd.read_csv(OUTPUT_DIR / "scenario_summary.csv")

# 1. Service level comparison
plt.figure(figsize=(10, 6))
sns.barplot(
    data=summary,
    x="Scenario",
    y="Average_Service_Level"
)
plt.title("Service Level Comparison Across Scenarios")
plt.xlabel("Logistics Scenario")
plt.ylabel("Service Level (%)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(VISUAL_DIR / "service_level_comparison.png", dpi=300)
plt.close()

# 2. Unfulfilled demand comparison
plt.figure(figsize=(10, 6))
sns.barplot(
    data=summary,
    x="Scenario",
    y="Average_Unfulfilled"
)
plt.title("Average Unfulfilled Demand Across Scenarios")
plt.xlabel("Logistics Scenario")
plt.ylabel("Unfulfilled Units")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(VISUAL_DIR / "unfulfilled_demand_comparison.png", dpi=300)
plt.close()

# 3. Transportation cost comparison
plt.figure(figsize=(10, 6))
sns.barplot(
    data=summary,
    x="Scenario",
    y="Average_Transportation_Cost"
)
plt.title("Average Transportation Cost Across Scenarios")
plt.xlabel("Logistics Scenario")
plt.ylabel("Total Cost")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(VISUAL_DIR / "transportation_cost_comparison.png", dpi=300)
plt.close()

# 4. Average delivery time comparison
plt.figure(figsize=(10, 6))
sns.barplot(
    data=summary,
    x="Scenario",
    y="Average_Delivery_Time"
)
plt.title("Average Delivery Time Across Scenarios")
plt.xlabel("Logistics Scenario")
plt.ylabel("Delivery Time (days)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(VISUAL_DIR / "delivery_time_comparison.png", dpi=300)
plt.close()

# 5. On-time delivery comparison
plt.figure(figsize=(10, 6))
sns.barplot(
    data=summary,
    x="Scenario",
    y="Average_On_Time"
)
plt.title("On-Time Delivery Performance")
plt.xlabel("Logistics Scenario")
plt.ylabel("On-Time Delivery (%)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(VISUAL_DIR / "on_time_delivery_comparison.png", dpi=300)
plt.close()

# 6. Service-level variability across all replications
replication_data = pd.read_csv(
    OUTPUT_DIR / "replication_results.csv"
)

plt.figure(figsize=(11, 6))
sns.boxplot(
    data=replication_data,
    x="Scenario",
    y="Service_Level_Percent"
)
plt.title("Service Level Variability Across 100 Replications")
plt.xlabel("Logistics Scenario")
plt.ylabel("Service Level (%)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(VISUAL_DIR / "service_level_variability.png", dpi=300)
plt.close()

print("\nAll six visualizations created successfully!")

for chart in VISUAL_DIR.glob("*.png"):
    print("Created:", chart.name)

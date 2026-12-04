
import pandas as pd
import pulp

# Load datasets
cost_df = pd.read_csv("week4/data/transportation_costs.csv")
warehouse_df = pd.read_csv("week4/data/warehouse_capacity.csv")
demand_df = pd.read_csv("week4/data/distribution_demand.csv")

# Prepare dictionaries
warehouses = warehouse_df["Warehouse"].tolist()
centres = demand_df["Distribution_Centre"].tolist()

cost = {
    (row.Warehouse, row.Distribution_Centre): row.Cost_Per_Unit
    for row in cost_df.itertuples()
}

supply = dict(zip(
    warehouse_df["Warehouse"],
    warehouse_df["Supply_Capacity"]
))

demand = dict(zip(
    demand_df["Distribution_Centre"],
    demand_df["Demand"]
))

# Define scenarios
scenarios = {
    "Baseline": {
        "supply": supply.copy(),
        "demand": demand.copy()
    },
    "High Demand (+5%)": {
        "supply": supply.copy(),
        "demand": {
            d: value * 1.05
            for d, value in demand.items()
        }
    },
    "Reduced W1 Capacity (-20%)": {
        "supply": {
            **supply,
            "W1": supply["W1"] * 0.80
        },
        "demand": demand.copy()
    }
}

results = []

# Solve each scenario
for scenario_name, scenario in scenarios.items():

    model = pulp.LpProblem(
        "Supply_Chain_" + scenario_name.replace(" ", "_"),
        pulp.LpMinimize
    )

    x = {
        (w, d): model.add_variable(
            f"Shipment_{w}_{d}",
            lowBound=0,
            cat="Continuous"
        )
        for w in warehouses
        for d in centres
    }

    # Objective function
    model += pulp.lpSum(
        cost[(w, d)] * x[(w, d)]
        for w in warehouses
        for d in centres
    )

    # Warehouse capacity constraints
    for w in warehouses:
        model += (
            pulp.lpSum(x[(w, d)] for d in centres)
            <= scenario["supply"][w]
        )

    # Distribution demand constraints
    for d in centres:
        model += (
            pulp.lpSum(x[(w, d)] for w in warehouses)
            == scenario["demand"][d]
        )

    # Delivery time constraint
    delivery_time = {
        (row.Warehouse, row.Distribution_Centre): row.Delivery_Time
        for row in cost_df.itertuples()
    }

    total_demand = sum(scenario["demand"].values())

    model += (
        pulp.lpSum(
            delivery_time[(w, d)] * x[(w, d)]
            for w in warehouses
            for d in centres
        )
        <= 3.6 * total_demand
    )

    # Solve
    stats = model.solve()

    if stats.status_str == "Optimal":

        average_time = (
            sum(
                delivery_time[(w, d)] * x[(w, d)].value()
                for w in warehouses
                for d in centres
            ) / total_demand
        )

        results.append({
            "Scenario": scenario_name,
            "Total_Demand": total_demand,
            "Total_Supply": sum(scenario["supply"].values()),
            "Minimum_Cost": pulp.value(model.objective),
            "Average_Delivery_Time": average_time,
            "Status": "Optimal"
        })

    else:
        results.append({
            "Scenario": scenario_name,
            "Total_Demand": total_demand,
            "Total_Supply": sum(scenario["supply"].values()),
            "Minimum_Cost": None,
            "Average_Delivery_Time": None,
            "Status": stats.status_str
        })

# Display and save results
results_df = pd.DataFrame(results)

print("\nSUPPLY CHAIN SCENARIO ANALYSIS")
print(results_df.to_string(index=False))

results_df.to_csv(
    "week4/outputs/scenario_analysis_results.csv",
    index=False
)

print("\nScenario results saved successfully!")
import matplotlib.pyplot as plt
import os

# Create visualization folder
os.makedirs("week4/visualizations", exist_ok=True)

# Keep only feasible scenarios
feasible = results_df[
    results_df["Status"] == "Optimal"
]

# Chart 1: Transportation cost
plt.figure(figsize=(9, 5))
plt.bar(
    feasible["Scenario"],
    feasible["Minimum_Cost"]
)
plt.title("Transportation Cost Comparison")
plt.xlabel("Scenario")
plt.ylabel("Minimum Transportation Cost")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("week4/visualizations/scenario_cost_comparison.png")
plt.close()

# Chart 2: Average delivery time
plt.figure(figsize=(9, 5))
plt.bar(
    feasible["Scenario"],
    feasible["Average_Delivery_Time"]
)
plt.title("Average Delivery Time Comparison")
plt.xlabel("Scenario")
plt.ylabel("Average Delivery Time")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("week4/visualizations/scenario_delivery_time.png")
plt.close()

print("Scenario visualizations saved successfully!")
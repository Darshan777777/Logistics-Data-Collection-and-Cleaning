
# ============================================================
# WEEK 6 - INTEGRATED LOGISTICS OPTIMIZATION
# ============================================================

from pathlib import Path
import pandas as pd
import pulp

# ------------------------------------------------------------
# 1. PROJECT PATHS
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent

DATA_DIR = PROJECT_DIR / "week4" / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# ------------------------------------------------------------
# 2. LOAD WEEK 4 HYPOTHETICAL NETWORK DATA
# ------------------------------------------------------------

transport = pd.read_csv(
    DATA_DIR / "transportation_costs.csv"
)

capacity = pd.read_csv(
    DATA_DIR / "warehouse_capacity.csv"
)

demand = pd.read_csv(
    DATA_DIR / "distribution_demand.csv"
)

print("\nWEEK 6 - INTEGRATED LOGISTICS OPTIMIZATION")
print("=" * 65)

print("\nTransportation routes:", len(transport))
print("Warehouses:", len(capacity))
print("Distribution centres:", len(demand))

print("\nTotal supply:", capacity["Supply_Capacity"].sum())
print("Total demand:", demand["Demand"].sum())

# ------------------------------------------------------------
# 3. CREATE OPTIMIZATION MODEL
# ------------------------------------------------------------

model = pulp.LpProblem(
    "Week6_Integrated_Logistics_Optimization",
    pulp.LpMinimize
)

warehouses = capacity["Warehouse"].tolist()
centres = demand["Distribution_Centre"].tolist()

# ------------------------------------------------------------
# 4. DECISION VARIABLES
# ------------------------------------------------------------

routes = list(
    zip(
        transport["Warehouse"],
        transport["Distribution_Centre"]
    )
)

shipment = model.add_variable_dict(
    "Shipment_%s_%s",
    routes,
    lowBound=0,
    cat="Continuous"
)
# ------------------------------------------------------------
# 5. OBJECTIVE: MINIMIZE TRANSPORTATION COST
# ------------------------------------------------------------

costs = {
    (row.Warehouse, row.Distribution_Centre):
        row.Cost_Per_Unit
    for row in transport.itertuples()
}

times = {
    (row.Warehouse, row.Distribution_Centre):
        row.Delivery_Time
    for row in transport.itertuples()
}

model += pulp.lpSum(
    costs[route] * shipment[route]
    for route in routes
)

# ------------------------------------------------------------
# 6. WAREHOUSE CAPACITY CONSTRAINTS
# ------------------------------------------------------------

capacity_dict = dict(
    zip(
        capacity["Warehouse"],
        capacity["Supply_Capacity"]
    )
)

for warehouse in warehouses:

    model += (
        pulp.lpSum(
            shipment[(warehouse, centre)]
            for centre in centres
        )
        <= capacity_dict[warehouse]
    )

# ------------------------------------------------------------
# 7. DISTRIBUTION DEMAND CONSTRAINTS
# ------------------------------------------------------------

demand_dict = dict(
    zip(
        demand["Distribution_Centre"],
        demand["Demand"]
    )
)

for centre in centres:

    model += (
        pulp.lpSum(
            shipment[(warehouse, centre)]
            for warehouse in warehouses
        )
        == demand_dict[centre]
    )

# ------------------------------------------------------------
# 8. DELIVERY TIME CONSTRAINT
# ------------------------------------------------------------

total_demand = demand["Demand"].sum()

model += (
    pulp.lpSum(
        times[route] * shipment[route]
        for route in routes
    )
    <= 3.6 * total_demand
)

# ------------------------------------------------------------
# 9. SOLVE MODEL
# ------------------------------------------------------------

stats = model.solve()

status = stats.status_str

print("\nOPTIMIZATION STATUS")
print("-" * 65)
print(status)

if stats.status == pulp.LpSolveStatus.Optimal:
    # --------------------------------------------------------
    # 10. EXTRACT RESULTS
    # --------------------------------------------------------

    results = []

    for route in routes:

        quantity = shipment[route].varValue or 0

        if quantity > 0:

            results.append({
                "Warehouse": route[0],
                "Distribution_Centre": route[1],
                "Shipment_Quantity": quantity,
                "Cost_Per_Unit": costs[route],
                "Delivery_Time": times[route],
                "Total_Cost": quantity * costs[route]
            })

    results_df = pd.DataFrame(results)

    # --------------------------------------------------------
    # 11. CALCULATE PERFORMANCE
    # --------------------------------------------------------

    total_cost = pulp.value(model.objective)

    total_delivery_time = sum(
        row["Shipment_Quantity"] * row["Delivery_Time"]
        for row in results
    )

    average_delivery_time = (
        total_delivery_time / total_demand
    )

    total_shipped = results_df["Shipment_Quantity"].sum()

    # --------------------------------------------------------
    # 12. SAVE OUTPUTS
    # --------------------------------------------------------

    results_df.to_csv(
        OUTPUT_DIR / "integrated_optimization_results.csv",
        index=False
    )

    warehouse_usage = (
        results_df.groupby("Warehouse")["Shipment_Quantity"]
        .sum()
        .reset_index()
    )

    warehouse_usage = warehouse_usage.merge(
        capacity,
        on="Warehouse"
    )

    warehouse_usage["Unused_Capacity"] = (
        warehouse_usage["Supply_Capacity"]
        - warehouse_usage["Shipment_Quantity"]
    )

    warehouse_usage.to_csv(
        OUTPUT_DIR / "warehouse_utilization.csv",
        index=False
    )

    # --------------------------------------------------------
    # 13. DISPLAY SUMMARY
    # --------------------------------------------------------

    print("\nOPTIMAL SHIPMENT PLAN")
    print("-" * 65)
    print(results_df.to_string(index=False))

    print("\nOPTIMIZATION PERFORMANCE")
    print("-" * 65)

    print("Total transportation cost:", total_cost)
    print("Total units shipped:", total_shipped)

    print(
        "Average delivery time:",
        round(average_delivery_time, 4)
    )

    print("Warehouse capacity:", capacity["Supply_Capacity"].sum())
    print("Unused capacity:",
          capacity["Supply_Capacity"].sum() - total_shipped)

    print("\nWAREHOUSE UTILIZATION")
    print(warehouse_usage.to_string(index=False))

    print("\nOptimization results saved successfully!")

else:

    print("\nNo optimal solution found.")
    print("Check network capacity and delivery-time constraints.")

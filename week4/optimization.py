
import pandas as pd
import pulp
import os

# Load datasets
cost_df = pd.read_csv("week4/data/transportation_costs.csv")
warehouse_df = pd.read_csv("week4/data/warehouse_capacity.csv")
demand_df = pd.read_csv("week4/data/distribution_demand.csv")

# Create optimization model
model = pulp.LpProblem(
    "Supply_Chain_Cost_Minimization",
    pulp.LpMinimize
)

# Define warehouses and distribution centres
warehouses = warehouse_df["Warehouse"].tolist()
centres = demand_df["Distribution_Centre"].tolist()

# Cost dictionary
cost = {
    (row.Warehouse, row.Distribution_Centre): row.Cost_Per_Unit
    for row in cost_df.itertuples()
}

# Supply and demand dictionaries
supply = dict(zip(
    warehouse_df["Warehouse"],
    warehouse_df["Supply_Capacity"]
))

demand = dict(zip(
    demand_df["Distribution_Centre"],
    demand_df["Demand"]
))

# Decision variables
x = {}

for w in warehouses:
    for d in centres:
        x[(w, d)] = model.add_variable(
            f"Shipment_{w}_{d}",
            lowBound=0,
            cat="Continuous"
        )
# Objective: Minimize total transportation cost
model += pulp.lpSum(
    cost[(w, d)] * x[(w, d)]
    for w in warehouses
    for d in centres
)

# Supply constraints
for w in warehouses:
    model += (
        pulp.lpSum(x[(w, d)] for d in centres)
        <= supply[w],
        f"Supply_{w}"
    )

# Demand constraints
for d in centres:
    model += (
        pulp.lpSum(x[(w, d)] for w in warehouses)
        == demand[d],
        f"Demand_{d}"
    )
# Delivery time constraint
delivery_time = {
    (row.Warehouse, row.Distribution_Centre): row.Delivery_Time
    for row in cost_df.itertuples()
}

model += (
    pulp.lpSum(
        delivery_time[(w, d)] * x[(w, d)]
        for w in warehouses
        for d in centres
    )
    <= 3.6 * sum(demand.values()),
    "Maximum_Average_Delivery_Time"
)
# Solve model
stats = model.solve()
print("OPTIMIZATION STATUS:", stats.status_str)

# Display results
print("OPTIMIZATION STATUS:", stats.status_str)
if stats.status_str == "Optimal":

    print("\nMINIMUM TOTAL TRANSPORTATION COST:")
    print(pulp.value(model.objective))

    results = []

    for w in warehouses:
        for d in centres:
            quantity = x[(w, d)].varValue

            if quantity > 0:
                results.append({
                    "Warehouse": w,
                    "Distribution_Centre": d,
                    "Units_Shipped": quantity,
                    "Cost_Per_Unit": cost[(w, d)],
                    "Delivery_Time": delivery_time[(w, d)],
                    "Total_Cost": quantity * cost[(w, d)]
                })

    results_df = pd.DataFrame(results)

    results_df = results_df[
        results_df["Units_Shipped"] > 0
    ]

    os.makedirs("week4/outputs", exist_ok=True)

    results_df.to_csv(
        "week4/outputs/optimal_shipping_plan.csv",
        index=False
    )

    print("\nOPTIMAL SHIPPING PLAN:")
    print(results_df.to_string(index=False))

    print("\nTOTAL UNITS SHIPPED:",
          results_df["Units_Shipped"].sum())
    # Calculate weighted average delivery time
    average_delivery_time = (
        (results_df["Units_Shipped"] * results_df["Delivery_Time"]).sum()
        / results_df["Units_Shipped"].sum()
    )

    print("\nAVERAGE DELIVERY TIME:",
          round(average_delivery_time, 2))

    print("\nResults saved successfully!")

else:
    print("No optimal solution was found.")
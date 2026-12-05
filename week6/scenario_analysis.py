
# ============================================================
# WEEK 6 - LOGISTICS SCENARIO ANALYSIS
# ============================================================

from pathlib import Path
import pandas as pd
import pulp

# ------------------------------------------------------------
# 1. PATHS AND DATA
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent

DATA_DIR = PROJECT_DIR / "week4" / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

transport = pd.read_csv(
    DATA_DIR / "transportation_costs.csv"
)

capacity = pd.read_csv(
    DATA_DIR / "warehouse_capacity.csv"
)

demand = pd.read_csv(
    DATA_DIR / "distribution_demand.csv"
)

warehouses = capacity["Warehouse"].tolist()
centres = demand["Distribution_Centre"].tolist()

routes = list(zip(
    transport["Warehouse"],
    transport["Distribution_Centre"]
))

costs = {
    (r.Warehouse, r.Distribution_Centre): r.Cost_Per_Unit
    for r in transport.itertuples()
}

times = {
    (r.Warehouse, r.Distribution_Centre): r.Delivery_Time
    for r in transport.itertuples()
}

# ------------------------------------------------------------
# 2. SCENARIO OPTIMIZATION FUNCTION
# ------------------------------------------------------------

def solve_scenario(
    scenario_name,
    demand_multiplier=1.0,
    w1_capacity_multiplier=1.0
):

    model = pulp.LpProblem(
        f"Scenario_{scenario_name.replace(' ', '_').replace('%', 'pct').replace('+', 'plus').replace('-', '_')}",
        pulp.LpMinimize
    )

    shipment = model.add_variable_dict(
        "Shipment_%s_%s",
        routes,
        lowBound=0,
        cat="Continuous"
    )

    # Objective
    model += pulp.lpSum(
        costs[route] * shipment[route]
        for route in routes
    )

    # Adjust warehouse capacity
    capacity_dict = dict(zip(
        capacity["Warehouse"],
        capacity["Supply_Capacity"]
    ))

    capacity_dict["W1"] *= w1_capacity_multiplier

    # Adjust demand
    demand_dict = dict(zip(
        demand["Distribution_Centre"],
        demand["Demand"]
    ))

    demand_dict = {
        centre: amount * demand_multiplier
        for centre, amount in demand_dict.items()
    }

    total_demand = sum(demand_dict.values())

    # Capacity constraints
    for warehouse in warehouses:

        model += (
            pulp.lpSum(
                shipment[(warehouse, centre)]
                for centre in centres
            )
            <= capacity_dict[warehouse]
        )

    # Demand constraints
    for centre in centres:

        model += (
            pulp.lpSum(
                shipment[(warehouse, centre)]
                for warehouse in warehouses
            )
            == demand_dict[centre]
        )

    # Delivery-time constraint
    model += (
        pulp.lpSum(
            times[route] * shipment[route]
            for route in routes
        )
        <= 3.6 * total_demand
    )

    # Solve
    stats = model.solve()
    status = stats.status_str

    if status != "Optimal":
        return {
            "Scenario": scenario_name,
            "Status": status,
            "Total_Demand": total_demand,
            "Total_Cost": None,
            "Average_Delivery_Time": None,
            "Total_Shipped": None,
            "Unfulfilled_Demand": None,
            "Explanation": (
                "Demand and delivery-time constraints cannot "
                "be satisfied together."
            )
        }
    total_cost = pulp.value(model.objective)

    total_shipped = sum(
        shipment[route].varValue or 0
        for route in routes
    )

    average_delivery_time = sum(
        times[route] * (shipment[route].varValue or 0)
        for route in routes
    ) / total_demand

    return {
        "Scenario": scenario_name,
        "Status": status,
        "Total_Demand": total_demand,
        "Total_Cost": round(total_cost, 2),
        "Average_Delivery_Time": round(
            average_delivery_time, 4
        ),
        "Total_Shipped": round(total_shipped, 2),
        "Unfulfilled_Demand": round(
            total_demand - total_shipped, 2
        ),
        "Explanation": "All constraints satisfied."
    }

# ------------------------------------------------------------
# 3. RUN SCENARIOS
# ------------------------------------------------------------

print("\nWEEK 6 - SCENARIO ANALYSIS")
print("=" * 65)

scenarios = [
    solve_scenario(
        "Baseline",
        demand_multiplier=1.0,
        w1_capacity_multiplier=1.0
    ),

    solve_scenario(
        "High Demand +5 Percent",
        demand_multiplier=1.05,
        w1_capacity_multiplier=1.0
    ),

    solve_scenario(
        "W1 Capacity -20%",
        demand_multiplier=1.0,
        w1_capacity_multiplier=0.80
    )
]

# ------------------------------------------------------------
# 4. SAVE AND DISPLAY RESULTS
# ------------------------------------------------------------

results = pd.DataFrame(scenarios)

results.to_csv(
    OUTPUT_DIR / "scenario_analysis_results.csv",
    index=False
)

print("\nSCENARIO COMPARISON")
print("-" * 65)

print(results.to_string(index=False))

print("\nScenario results saved successfully!")

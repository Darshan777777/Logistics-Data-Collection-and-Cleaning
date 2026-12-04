
import pandas as pd
import os

# Create output directory
os.makedirs("week4/data", exist_ok=True)

# Transportation cost per unit
cost_data = {
    "Warehouse": ["W1", "W1", "W1", "W1",
                  "W2", "W2", "W2", "W2",
                  "W3", "W3", "W3", "W3"],
    "Distribution_Centre": ["D1", "D2", "D3", "D4"] * 3,
    "Cost_Per_Unit": [
        4, 6, 9, 7,
        5, 4, 7, 6,
        8, 7, 5, 4
    ],
    "Delivery_Time": [
        3, 5, 9, 6,
        4, 3, 6, 5,
        7, 6, 4, 3
    ]
}

# Warehouse supply capacity
warehouse_data = {
    "Warehouse": ["W1", "W2", "W3"],
    "Supply_Capacity": [500, 400, 600]
}

# Distribution centre demand
demand_data = {
    "Distribution_Centre": ["D1", "D2", "D3", "D4"],
    "Demand": [300, 250, 400, 350]
}

# Convert to DataFrames
cost_df = pd.DataFrame(cost_data)
warehouse_df = pd.DataFrame(warehouse_data)
demand_df = pd.DataFrame(demand_data)

# Save CSV files
cost_df.to_csv("week4/data/transportation_costs.csv", index=False)
warehouse_df.to_csv("week4/data/warehouse_capacity.csv", index=False)
demand_df.to_csv("week4/data/distribution_demand.csv", index=False)

print("Supply chain datasets created successfully!")
print("\nTransportation Costs:")
print(cost_df)
print("\nWarehouse Capacity:")
print(warehouse_df)
print("\nDistribution Centre Demand:")
print(demand_df)

print("\nTotal Supply:", warehouse_df["Supply_Capacity"].sum())
print("Total Demand:", demand_df["Demand"].sum())

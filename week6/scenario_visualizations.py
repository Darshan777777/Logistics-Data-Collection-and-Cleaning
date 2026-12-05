
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "outputs" / "scenario_analysis_results.csv"
OUTPUT_DIR = BASE_DIR / "visualizations"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 65)
print("WEEK 6 - SCENARIO VISUALIZATIONS")
print("=" * 65)

# Load scenario results
df = pd.read_csv(INPUT_FILE)

# Keep only feasible scenarios for numerical comparisons
feasible = df[df["Status"] == "Optimal"].copy()

if feasible.empty:
    raise ValueError("No feasible scenarios found.")

# -----------------------------------------
# Chart 1: Transportation Cost Comparison
# -----------------------------------------

plt.figure(figsize=(9, 5))

plt.bar(
    feasible["Scenario"],
    feasible["Total_Cost"]
)

plt.title("Transportation Cost by Feasible Scenario")
plt.xlabel("Scenario")
plt.ylabel("Total Transportation Cost")
plt.xticks(rotation=15)
plt.tight_layout()

cost_path = OUTPUT_DIR / "scenario_cost_comparison.png"
plt.savefig(cost_path, dpi=300)
plt.close()

# -----------------------------------------
# Chart 2: Average Delivery Time Comparison
# -----------------------------------------

plt.figure(figsize=(9, 5))

plt.bar(
    feasible["Scenario"],
    feasible["Average_Delivery_Time"]
)

plt.axhline(
    y=3.6,
    linestyle="--",
    label="Maximum allowed: 3.6"
)

plt.title("Average Delivery Time by Feasible Scenario")
plt.xlabel("Scenario")
plt.ylabel("Average Delivery Time")
plt.xticks(rotation=15)
plt.legend()
plt.tight_layout()

time_path = OUTPUT_DIR / "scenario_delivery_time_comparison.png"
plt.savefig(time_path, dpi=300)
plt.close()

# -----------------------------------------
# Display results
# -----------------------------------------

print("\nFeasible scenarios:")
print(
    feasible[
        ["Scenario", "Total_Cost", "Average_Delivery_Time"]
    ].to_string(index=False)
)

print("\nInfeasible scenarios:")
print(
    df[df["Status"] != "Optimal"][
        ["Scenario", "Status", "Explanation"]
    ].to_string(index=False)
)

print("\nVisualizations saved successfully!")
print(f"Cost chart: {cost_path}")
print(f"Delivery time chart: {time_path}")

print("\n" + "=" * 65)

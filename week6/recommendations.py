
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

OUTPUT_DIR = BASE_DIR / "outputs"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Load project results
eda = pd.read_csv(OUTPUT_DIR / "eda_summary.csv")
models = pd.read_csv(OUTPUT_DIR / "model_performance.csv")
scenarios = pd.read_csv(OUTPUT_DIR / "scenario_analysis_results.csv")

# Identify the best predictive model
best_model = models.sort_values("MAE").iloc[0]

# Extract EDA findings
eda_values = dict(zip(eda["Metric"], eda["Value"]))

peak_hour = int(eda_values["Peak_Hour"])
busiest_day = eda_values["Busiest_Day"]
busiest_zone = int(eda_values["Busiest_Pickup_Zone"])

# Identify feasible scenarios
feasible = scenarios[scenarios["Status"] == "Optimal"]
infeasible = scenarios[scenarios["Status"] != "Optimal"]

# Build recommendations
recommendations = [
    {
        "Area": "Demand Planning",
        "Finding": f"Peak taxi demand occurs at {peak_hour}:00.",
        "Recommendation": (
            "Use hourly demand patterns to schedule vehicles and "
            "allocate operational resources before peak periods."
        )
    },
    {
        "Area": "Weekly Planning",
        "Finding": f"{busiest_day} has the highest average demand.",
        "Recommendation": (
            "Consider higher resource availability on the busiest "
            "days while monitoring demand variations."
        )
    },
    {
        "Area": "Location Planning",
        "Finding": f"Pickup zone {busiest_zone} has the highest trip volume.",
        "Recommendation": (
            "Prioritize demand monitoring and vehicle availability "
            "in high-volume pickup zones."
        )
    },
    {
        "Area": "Predictive Analytics",
        "Finding": (
            f"{best_model['Model']} achieved the lowest MAE "
            f"({best_model['MAE']:.2f})."
        ),
        "Recommendation": (
            "Use the best-performing model for rolling one-hour-ahead "
            "demand forecasts and regularly monitor prediction errors."
        )
    },
    {
        "Area": "Transportation Optimization",
        "Finding": (
            "The baseline network achieved a transportation cost "
            "of 5900 and average delivery time of 3.5385."
        ),
        "Recommendation": (
            "Use optimization models to allocate shipments while "
            "respecting warehouse capacity, customer demand, and "
            "delivery-time constraints."
        )
    },
    {
        "Area": "Scenario Risk Management",
        "Finding": (
            f"{len(infeasible)} scenario(s) were infeasible in the "
            "scenario analysis."
        ),
        "Recommendation": (
            "Test demand increases against route and delivery-time "
            "constraints before committing to operational plans. "
            "Evaluate alternative routes or additional capacity "
            "when a scenario is infeasible."
        )
    }
]

# Save recommendations as CSV
recommendations_df = pd.DataFrame(recommendations)

csv_path = OUTPUT_DIR / "week6_recommendations.csv"
recommendations_df.to_csv(csv_path, index=False)

# Save a readable text report
txt_path = REPORT_DIR / "Week6_Recommendations.txt"

with open(txt_path, "w", encoding="utf-8") as file:
    file.write("=" * 70 + "\n")
    file.write("WEEK 6 - LOGISTICS IMPROVEMENT RECOMMENDATIONS\n")
    file.write("=" * 70 + "\n\n")

    file.write("PROJECT FINDINGS AND RECOMMENDATIONS\n\n")

    for number, item in enumerate(recommendations, start=1):
        file.write(f"{number}. {item['Area']}\n")
        file.write(f"Finding: {item['Finding']}\n")
        file.write(
            f"Recommendation: {item['Recommendation']}\n\n"
        )

    file.write("\nSCENARIO ANALYSIS SUMMARY\n")
    file.write("-" * 70 + "\n")

    for _, row in scenarios.iterrows():
        file.write(
            f"{row['Scenario']}: {row['Status']}\n"
        )

    file.write("\nIMPORTANT PROJECT LIMITATION\n")
    file.write(
        "The NYC Yellow Taxi dataset and the hypothetical warehouse "
        "network are separate datasets. Their analytical methods are "
        "integrated as a demonstration of logistics decision-making; "
        "taxi demand is not treated as actual warehouse demand.\n"
    )

print("=" * 70)
print("WEEK 6 - RECOMMENDATIONS GENERATED SUCCESSFULLY")
print("=" * 70)

print("\nRecommendations:")
for item in recommendations:
    print(f"\n{item['Area']}")
    print(f"Finding: {item['Finding']}")
    print(f"Recommendation: {item['Recommendation']}")

print(f"\nCSV saved: {csv_path}")
print(f"Text report saved: {txt_path}")

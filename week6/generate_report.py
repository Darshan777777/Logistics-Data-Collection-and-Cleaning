
from pathlib import Path
import pandas as pd

from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT

# ============================================================
# PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent

OUTPUT_DIR = BASE_DIR / "outputs"
VISUAL_DIR = BASE_DIR / "visualizations"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = (
    REPORT_DIR /
    "Week6_Integrated_Logistics_Data_Science_Report.docx"
)

# ============================================================
# DOCUMENT SETUP
# ============================================================

doc = Document()

section = doc.sections[0]
section.top_margin = Inches(0.7)
section.bottom_margin = Inches(0.7)
section.left_margin = Inches(0.8)
section.right_margin = Inches(0.8)

styles = doc.styles
styles["Normal"].font.name = "Arial"
styles["Normal"].font.size = Pt(10)

for style_name in ["Heading 1", "Heading 2"]:
    styles[style_name].font.name = "Arial"

styles["Heading 1"].font.size = Pt(16)
styles["Heading 2"].font.size = Pt(12)

# ============================================================
# HELPER FUNCTIONS
# ============================================================

def add_paragraph(text):
    doc.add_paragraph(text)


def add_heading(text, level=1):
    doc.add_heading(text, level=level)


def add_table(headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = str(header)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

        for run in cell.paragraphs[0].runs:
            run.bold = True

    for row in rows:
        cells = table.add_row().cells

        for i, value in enumerate(row):
            cells[i].text = str(value)
            cells[i].vertical_alignment = (
                WD_CELL_VERTICAL_ALIGNMENT.CENTER
            )

    doc.add_paragraph()
    return table


def add_chart(filename, caption):
    image_path = VISUAL_DIR / filename

    if image_path.exists():
        doc.add_picture(
            str(image_path),
            width=Inches(6.0)
        )

        paragraph = doc.add_paragraph(caption)
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

        for run in paragraph.runs:
            run.italic = True
            run.font.size = Pt(9)

    else:
        add_paragraph(
            f"[Visualization not found: {filename}]"
        )


def add_bullet(text):
    doc.add_paragraph(text, style="List Bullet")


# ============================================================
# TITLE PAGE
# ============================================================

title = doc.add_heading(
    "INTEGRATED LOGISTICS EFFICIENCY IMPROVEMENT",
    0
)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph(
    "Using Data Science, Predictive Analytics and Optimization"
)
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph("\n\n")

p = doc.add_paragraph(
    "WEEK 6 - FINAL PROJECT REPORT"
)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph("\n\n")

p = doc.add_paragraph(
    "Student Name: Darshan Rathish Kumar\n"
    "Project Domain: Logistics and Data Science\n"
    "Programming Language: Python\n"
    "Tools: Pandas, NumPy, Matplotlib, Scikit-learn, PuLP"
)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_page_break()

# ============================================================
# 1. ABSTRACT
# ============================================================

add_heading("1. Abstract")

add_paragraph(
    "This project demonstrates the application of data science "
    "techniques to logistics and operational decision-making. "
    "The work combines data cleaning, exploratory data analysis, "
    "predictive modeling, mathematical optimization and scenario "
    "analysis."
)

add_paragraph(
    "The New York City Yellow Taxi January 2024 dataset is used "
    "to examine mobility demand patterns and develop hourly "
    "demand forecasts. A separate hypothetical warehouse and "
    "distribution-centre network is used to demonstrate "
    "transportation cost optimization and operational scenarios."
)

add_paragraph(
    "A Random Forest model achieved the lowest prediction MAE "
    "of approximately 281.81 trips. The hypothetical baseline "
    "transportation optimization achieved a total cost of 5900 "
    "and an average delivery time of 3.5385 time units."
)

add_paragraph(
    "The results demonstrate how data-driven analysis can "
    "support demand planning, resource allocation and operational "
    "risk assessment."
)

# ============================================================
# 2. INTRODUCTION
# ============================================================

add_heading("2. Introduction")

add_paragraph(
    "Logistics operations involve demand planning, transportation, "
    "resource allocation and delivery coordination. Inefficient "
    "planning can lead to increased costs, delays and unfulfilled "
    "demand."
)

add_paragraph(
    "Data science provides methods for understanding historical "
    "demand, predicting future activity and evaluating resource "
    "allocation decisions. This project demonstrates these "
    "methods through a sequence of analytical tasks."
)

add_heading("2.1 Problem Statement", 2)

add_paragraph(
    "The project addresses the challenge of improving logistics "
    "planning through data analysis and predictive decision "
    "support. It examines demand patterns, forecasts hourly "
    "activity and demonstrates how transportation resources "
    "can be allocated under operational constraints."
)

add_heading("2.2 Objectives", 2)

for item in [
    "Clean and validate a large logistics-related dataset.",
    "Identify hourly, daily and geographical demand patterns.",
    "Develop and compare machine-learning forecasting models.",
    "Minimize transportation cost using mathematical optimization.",
    "Evaluate operational scenarios and identify infeasible plans.",
    "Develop recommendations based on analytical findings."
]:
    add_bullet(item)

# ============================================================
# 3. DATA SOURCES AND SCOPE
# ============================================================

add_heading("3. Data Sources and Project Scope")

add_heading("3.1 NYC Yellow Taxi Dataset", 2)

add_paragraph(
    "The primary analytical dataset contains New York City "
    "Yellow Taxi trip records for January 2024. It includes "
    "pickup and drop-off timestamps, trip distances, pickup "
    "locations, fares, tips and other trip attributes."
)

add_paragraph(
    "The original working dataset contained 2,963,707 records "
    "and 23 columns. The January hourly aggregation contained "
    "744 hourly observations and 2,963,689 requested trips."
)

add_heading("3.2 Hypothetical Supply-Chain Dataset", 2)

add_paragraph(
    "A separate hypothetical network was created for the "
    "optimization and simulation stages. It contains three "
    "warehouses, four distribution centres, transportation "
    "costs, delivery times, warehouse capacities and centre "
    "demand values."
)

add_table(
    ["Warehouse", "Supply Capacity"],
    [
        ["W1", 500],
        ["W2", 400],
        ["W3", 600]
    ]
)

add_table(
    ["Distribution Centre", "Demand"],
    [
        ["D1", 300],
        ["D2", 250],
        ["D3", 400],
        ["D4", 350]
    ]
)

add_paragraph(
    "The taxi dataset and hypothetical supply-chain dataset "
    "represent separate operational contexts. Taxi trips are "
    "not treated as warehouse shipments. Their analytical "
    "methods are integrated as a demonstration of a broader "
    "data-driven logistics planning workflow."
)

# ============================================================
# 4. DATA CLEANING
# ============================================================

add_heading("4. Data Cleaning and Validation")

add_paragraph(
    "A Python data-cleaning pipeline was developed using "
    "Pandas and chunk-based CSV processing. Chunk processing "
    "helped handle the large dataset without loading all raw "
    "records into memory at once."
)

add_table(
    ["Data Quality Measure", "Records"],
    [
        ["Total records", "2,963,707"],
        ["Valid demand records", "2,963,707"],
        ["Invalid timestamps", "0"],
        ["Invalid trip durations", "0"],
        ["Non-positive trip distances", "59,609"],
        ["Negative fare amounts", "37,443"],
        ["Negative total amounts", "35,499"],
        ["Valid distance records", "2,904,098"],
        ["Valid financial records", "2,926,144"],
        ["January hourly observations", "744"],
        ["Pickup zones represented", "260"]
    ]
)

add_paragraph(
    "Records with valid pickup timestamps and positive trip "
    "durations were retained for demand aggregation. Distance "
    "and financial quality were assessed separately. This "
    "avoided unnecessarily removing valid demand observations "
    "because of unrelated distance or fare anomalies."
)

add_paragraph(
    "Missing store-and-forward flags were treated as unknown "
    "rather than automatically deleting the associated trips. "
    "The pipeline also checked hourly timestamp coverage and "
    "excluded observations outside January 2024 from the "
    "January hourly analysis."
)

# ============================================================
# 5. EXPLORATORY DATA ANALYSIS
# ============================================================

add_heading("5. Exploratory Data Analysis")

add_paragraph(
    "Exploratory analysis was conducted to understand demand "
    "patterns across hours, days and pickup zones. Additional "
    "visualizations examined trip distance and fare distributions."
)

add_table(
    ["EDA Measure", "Result"],
    [
        ["Total January trips", "2,963,689"],
        ["Hourly observations", "744"],
        ["Average hourly demand", "3,983.45"],
        ["Peak hourly demand", "9,151"],
        ["Lowest hourly demand", "157"],
        ["Peak average demand hour", "18:00"],
        ["Busiest day", "Thursday"],
        ["Busiest pickup zone", "132"],
        ["Average hourly average distance", "3.83 miles"],
        ["Average hourly average fare", "20.18"]
    ]
)

add_paragraph(
    "The average demand by hour was highest at 18:00, "
    "approximately 6,862.55 trips per hour when averaged "
    "across the month. The lowest average hourly demand "
    "occurred at 04:00, approximately 539.68 trips."
)

add_paragraph(
    "Thursday recorded the highest average daily demand. "
    "Pickup zone 132 had the highest total pickup volume, "
    "with 145,177 trips."
)

add_paragraph(
    "The distance and fare figures above are averages of "
    "hourly averages, not trip-weighted averages."
)

add_heading("5.1 Demand Visualizations", 2)

add_chart(
    "hourly_demand.png",
    "Figure 1. Hourly demand across January 2024."
)

add_chart(
    "demand_by_hour.png",
    "Figure 2. Average demand by hour of day."
)

add_chart(
    "demand_by_day.png",
    "Figure 3. Average demand by day of week."
)

add_chart(
    "top_10_pickup_zones.png",
    "Figure 4. Ten highest-volume pickup zones."
)

add_chart(
    "demand_heatmap.png",
    "Figure 5. Demand patterns across time."
)

add_chart(
    "trip_distance_distribution.png",
    "Figure 6. Trip distance distribution."
)

add_chart(
    "fare_distribution.png",
    "Figure 7. Fare distribution."
)

# ============================================================
# 6. PREDICTIVE MODELING
# ============================================================

add_heading("6. Predictive Modeling")

add_paragraph(
    "Machine-learning models were developed to forecast "
    "hourly taxi demand. Calendar variables and historical "
    "demand features were created, including hour, day of "
    "week, day of month, weekend indicator, one-hour lag, "
    "24-hour lag, 168-hour lag and a rolling 24-hour mean."
)

add_paragraph(
    "After lag-feature construction and removal of rows "
    "without sufficient historical observations, 576 records "
    "were available. A chronological split produced 460 "
    "training observations and 116 test observations."
)

add_paragraph(
    "The test period covered January 27 at 04:00 through "
    "January 31 at 23:00. The evaluation used a rolling "
    "one-hour-ahead approach: actual previous observations "
    "were available when generating features for subsequent "
    "test hours."
)

add_table(
    ["Model", "MAE", "RMSE", "R-squared"],
    [
        ["Linear Regression", "416.81", "552.21", "0.9430"],
        ["Decision Tree", "370.86", "562.48", "0.9409"],
        ["Random Forest", "281.81", "402.33", "0.9698"]
    ]
)

add_paragraph(
    "Random Forest achieved the lowest MAE and RMSE and the "
    "highest R-squared value among the evaluated models. "
    "It was selected as the best-performing model in this "
    "experiment."
)

add_heading("6.1 Feature Importance", 2)

add_table(
    ["Feature", "Importance"],
    [
        ["Lag_1", "0.591738"],
        ["Lag_168", "0.322193"],
        ["Hour", "0.055986"],
        ["Lag_24", "0.016495"],
        ["Rolling_Mean_24", "0.006928"],
        ["Day_Of_Month", "0.003752"],
        ["Day_Of_Week_Number", "0.002374"],
        ["Is_Weekend", "0.000534"]
    ]
)

add_paragraph(
    "The previous hour's demand had the highest feature "
    "importance, followed by demand at the same hour one "
    "week earlier. These values describe the model's "
    "predictive behavior and should not be interpreted "
    "as causal relationships."
)

add_chart(
    "actual_vs_predicted_demand.png",
    "Figure 8. Actual versus predicted hourly demand."
)

add_chart(
    "prediction_error_distribution.png",
    "Figure 9. Distribution of prediction errors."
)

add_chart(
    "random_forest_feature_importance.png",
    "Figure 10. Random Forest feature importance."
)

# ============================================================
# 7. TRANSPORTATION OPTIMIZATION
# ============================================================

add_heading("7. Transportation Network Optimization")

add_paragraph(
    "A linear optimization model was developed using PuLP "
    "to minimize transportation cost across a hypothetical "
    "warehouse network."
)

add_heading("7.1 Decision Variables", 2)

add_paragraph(
    "The decision variable represents the quantity shipped "
    "from each warehouse to each distribution centre."
)

add_heading("7.2 Objective Function", 2)

add_paragraph(
    "Minimize total transportation cost across all "
    "warehouse-to-distribution-centre routes."
)

add_heading("7.3 Constraints", 2)

for item in [
    "Warehouse shipments cannot exceed available capacity.",
    "Each distribution centre must receive its specified demand.",
    "Weighted average delivery time must not exceed 3.6 time units.",
    "Shipment quantities must be non-negative."
]:
    add_bullet(item)

add_heading("7.4 Optimal Shipment Plan", 2)

add_table(
    ["Route", "Shipment Quantity", "Cost"],
    [
        ["W1 to D1", 300, 1200],
        ["W2 to D2", 250, 1000],
        ["W2 to D4", 150, 900],
        ["W3 to D3", 400, 2000],
        ["W3 to D4", 200, 800]
    ]
)

add_table(
    ["Optimization Measure", "Result"],
    [
        ["Optimization status", "Optimal"],
        ["Total transportation cost", "5900"],
        ["Total shipped", "1300"],
        ["Total demand", "1300"],
        ["Average delivery time", "3.5385"],
        ["Available capacity", "1500"],
        ["Unused capacity", "200"]
    ]
)

add_paragraph(
    "The solution satisfies all demand and capacity "
    "constraints while maintaining the average delivery "
    "time below the specified maximum."
)

# ============================================================
# 8. SCENARIO ANALYSIS
# ============================================================

add_heading("8. Scenario Analysis")

add_paragraph(
    "Scenario analysis was used to evaluate the effect of "
    "changes in demand and warehouse capacity on the "
    "hypothetical transportation network."
)

add_table(
    ["Scenario", "Status", "Demand", "Cost", "Average Time"],
    [
        ["Baseline", "Optimal", "1300", "5900", "3.5385"],
        [
            "High Demand +5%",
            "Infeasible",
            "1365",
            "Not available",
            "Not available"
        ],
        [
            "W1 Capacity -20%",
            "Optimal",
            "1300",
            "5900",
            "3.5385"
        ]
    ]
)

add_paragraph(
    "The high-demand scenario was infeasible because the "
    "demand and delivery-time constraints could not be "
    "satisfied together. Although aggregate warehouse "
    "capacity exceeded the increased demand, the route "
    "and delivery-time restrictions prevented a feasible "
    "allocation."
)

add_paragraph(
    "Reducing W1 capacity by 20 percent did not change "
    "the optimal result because the baseline plan required "
    "only 300 units from W1, below its reduced capacity "
    "of 400 units."
)

add_chart(
    "scenario_cost_comparison.png",
    "Figure 11. Transportation cost for feasible scenarios."
)

add_chart(
    "scenario_delivery_time_comparison.png",
    "Figure 12. Average delivery time for feasible scenarios."
)

# ============================================================
# 9. SIMULATION FINDINGS FROM WEEK 5
# ============================================================

add_heading("9. Simulation Findings from Week 5")

add_paragraph(
    "The earlier simulation stage evaluated five hypothetical "
    "operational scenarios over 30 days, with 100 replications "
    "per scenario. This produced 500 replications and 15,000 "
    "daily records."
)

add_table(
    [
        "Scenario",
        "Service Level",
        "Unfulfilled",
        "Avg. Time",
        "On-Time",
        "Cost"
    ],
    [
        ["Baseline", "98.29%", "22.30", "3.98", "88.41%", "6048.06"],
        ["High Demand", "84.64%", "240.24", "3.71", "92.25%", "5924.18"],
        ["Traffic Disruption", "98.34%", "21.57", "5.97", "75.83%", "6041.16"],
        ["Limited Fleet", "74.23%", "335.26", "3.23", "99.90%", "3939.22"],
        ["Combined", "62.01%", "592.33", "4.68", "99.75%", "3870.45"]
    ]
)

add_paragraph(
    "The high-demand and combined scenarios produced lower "
    "service levels and more unfulfilled demand. Traffic "
    "disruption increased average delivery time and reduced "
    "on-time performance."
)

add_paragraph(
    "The lower total costs in the limited-fleet and combined "
    "scenarios do not indicate improved efficiency. They "
    "reflect fewer units being delivered. The on-time "
    "percentages in these scenarios apply to delivered units, "
    "not all requested units."
)

add_paragraph(
    "The simulation used a simplified cost-first route "
    "heuristic and should be interpreted as an illustrative "
    "model rather than a validated operational forecast."
)

# ============================================================
# 10. RECOMMENDATIONS
# ============================================================

add_heading("10. Recommendations")

recommendations = [
    (
        "Demand-based resource planning",
        "Use historical hourly demand patterns to plan vehicle "
        "availability before peak periods, particularly around 18:00."
    ),
    (
        "Weekly demand planning",
        "Consider additional resource availability on Thursdays "
        "while monitoring changes in daily demand."
    ),
    (
        "Location-based planning",
        "Prioritize demand monitoring in high-volume pickup zones, "
        "especially zone 132."
    ),
    (
        "Predictive planning",
        "Use the Random Forest model as a rolling one-hour-ahead "
        "forecasting aid and monitor its errors over time."
    ),
    (
        "Transportation optimization",
        "Use optimization models to evaluate shipment allocation "
        "against cost, capacity and delivery-time constraints."
    ),
    (
        "Scenario risk management",
        "Test demand increases and capacity changes before "
        "implementing operational plans. Investigate alternative "
        "routes or additional capacity when a scenario is infeasible."
    )
]

for heading, recommendation in recommendations:
    add_heading(heading, 2)
    add_paragraph(recommendation)

# ============================================================
# 11. CHALLENGES AND LIMITATIONS
# ============================================================

add_heading("11. Challenges and Limitations")

add_heading("11.1 Data Quality", 2)

add_paragraph(
    "The taxi dataset contained non-positive distances, "
    "negative financial values and missing categorical flags. "
    "These were handled through separate quality checks "
    "rather than indiscriminate record deletion."
)

add_heading("11.2 Large Dataset Processing", 2)

add_paragraph(
    "The large CSV required chunk-based processing and "
    "aggregation to make the cleaning pipeline more manageable."
)

add_heading("11.3 Forecasting Limitations", 2)

add_paragraph(
    "The forecasting evaluation used rolling one-hour-ahead "
    "features with actual previous observations. It does not "
    "represent a fixed-origin multi-day forecast. Further "
    "validation on additional months and changing demand "
    "conditions would be needed before operational deployment."
)

add_heading("11.4 Optimization Limitations", 2)

add_paragraph(
    "The warehouse and distribution-centre network is "
    "hypothetical. The model simplifies real logistics "
    "operations and does not include every practical factor, "
    "such as vehicle routing, driver schedules or uncertain "
    "travel times."
)

add_heading("11.5 Integration Limitation", 2)

add_paragraph(
    "The taxi dataset and hypothetical warehouse network "
    "are not directly linked operational datasets. The "
    "project integrates analytical techniques and decision "
    "frameworks, not actual taxi demand quantities with "
    "warehouse shipment demand."
)

# ============================================================
# 12. CONCLUSION
# ============================================================

add_heading("12. Conclusion")

add_paragraph(
    "This project demonstrated a multi-stage data science "
    "workflow for logistics analysis and decision support. "
    "Data cleaning and exploratory analysis identified "
    "important demand patterns in the January 2024 NYC "
    "Yellow Taxi dataset."
)

add_paragraph(
    "Predictive modeling showed that Random Forest achieved "
    "the strongest test performance among the three evaluated "
    "models. A separate hypothetical transportation network "
    "was optimized successfully, and scenario analysis "
    "identified conditions under which the network became "
    "infeasible."
)

add_paragraph(
    "The findings illustrate how data preparation, forecasting, "
    "optimization and scenario evaluation can support better "
    "planning decisions. Future work could incorporate longer "
    "historical datasets, more realistic network constraints "
    "and integrated operational data."
)

# ============================================================
# 13. REFERENCES
# ============================================================

add_heading("13. References")

for item in [
    "New York City Taxi and Limousine Commission (TLC), "
    "Yellow Taxi Trip Records, January 2024.",

    "Python Software Foundation, Python Documentation.",

    "Pandas Development Team, Pandas Documentation.",

    "Scikit-learn Developers, Scikit-learn User Guide.",

    "PuLP Project, Linear Programming Optimization Documentation."
]:
    add_bullet(item)

# ============================================================
# SAVE REPORT
# ============================================================

doc.save(OUTPUT_FILE)

print("=" * 70)
print("WEEK 6 FINAL REPORT GENERATED SUCCESSFULLY")
print("=" * 70)
print(f"\nReport saved at:\n{OUTPUT_FILE}")
print("\nCharts included when available.")
print("Report generation completed.")

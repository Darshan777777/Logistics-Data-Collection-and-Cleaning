
"""
Week 5: Logistics Operations Simulation
Word Report Generator

Reads simulation outputs and visualizations,
then creates a structured DOCX report.
"""

from pathlib import Path
import pandas as pd

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION

# ------------------------------------------------------------
# 1. PROJECT PATHS
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
VISUAL_DIR = BASE_DIR / "visualizations"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

SUMMARY_FILE = OUTPUT_DIR / "scenario_summary.csv"
REPLICATION_FILE = OUTPUT_DIR / "replication_results.csv"

REPORT_FILE = (
    REPORT_DIR
    / "Week5_Logistics_Simulation_Report_Darshan_Rathish_Kumar.docx"
)

# Load actual simulation results.
summary = pd.read_csv(SUMMARY_FILE)
replications = pd.read_csv(REPLICATION_FILE)

# ------------------------------------------------------------
# 2. DOCUMENT FORMATTING
# ------------------------------------------------------------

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
    styles[style_name].font.color.rgb = RGBColor(31, 78, 121)

def add_paragraph(text, bold=False, alignment=None):
    paragraph = doc.add_paragraph()
    if alignment is not None:
        paragraph.alignment = alignment

    run = paragraph.add_run(str(text))
    run.bold = bold
    return paragraph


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
        doc.add_picture(str(image_path), width=Inches(6.2))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        p = doc.add_paragraph(caption)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.italic = True
            run.font.size = Pt(9)
    else:
        add_paragraph(f"Chart unavailable: {filename}")


def metric(scenario, column):
    value = summary.loc[
        summary["Scenario"] == scenario, column
    ].iloc[0]
    return float(value)


# ------------------------------------------------------------
# 3. COVER PAGE
# ------------------------------------------------------------

title = doc.add_heading(
    "LOGISTICS OPERATIONS SIMULATION AND SCENARIO ANALYSIS",
    level=0
)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

add_paragraph(
    "Week 5 Project Report",
    bold=True,
    alignment=WD_ALIGN_PARAGRAPH.CENTER
)

doc.add_paragraph("\n")

cover_details = [
    ("Student Name", "Darshan Rathish Kumar"),
    ("Project", "Logistics Operations Simulation"),
    ("Technology", "Python, Pandas, NumPy, Matplotlib, Seaborn"),
    ("Simulation Period", "30 days"),
    ("Scenario Replications", "100 per scenario"),
    ("Total Scenarios", "5"),
    ("Total Daily Records", str(len(pd.read_csv(
        OUTPUT_DIR / "daily_simulation_results.csv"
    )))),
]

add_table(["Field", "Details"], cover_details)

add_paragraph(
    "This project evaluates how demand fluctuations, traffic "
    "disruptions and fleet limitations influence warehouse "
    "distribution performance."
)

doc.add_page_break()

# ------------------------------------------------------------
# 4. ABSTRACT
# ------------------------------------------------------------

doc.add_heading("Abstract", level=1)

doc.add_paragraph(
    "This project develops a Python-based simulation model to "
    "study logistics operations across three warehouses and four "
    "distribution centres. The model uses transportation costs, "
    "warehouse supply capacities and distribution demand from "
    "the previous supply-chain optimization project. Random "
    "variations are introduced to represent daily demand changes, "
    "warehouse supply availability, traffic conditions and fleet "
    "capacity. Five operational scenarios are evaluated using "
    "100 replications of a 30-day simulation per scenario. "
    "Performance is measured through service level, unfulfilled "
    "demand, transportation cost, delivery time, on-time delivery "
    "and warehouse utilization. The results show that fleet "
    "limitations and combined disruptions can substantially "
    "reduce fulfilment performance."
)

# ------------------------------------------------------------
# 5. INTRODUCTION AND OBJECTIVES
# ------------------------------------------------------------

doc.add_heading("1. Introduction", level=1)

doc.add_paragraph(
    "Logistics operations involve coordinating warehouses, "
    "transportation resources and distribution centres to satisfy "
    "customer demand. Real-world operations are affected by "
    "uncertain demand, changing traffic conditions and limited "
    "vehicle availability. A simulation model helps evaluate "
    "these uncertainties before operational decisions are made."
)

doc.add_heading("2. Project Objectives", level=1)

objectives = [
    "Develop a Python-based logistics simulation model.",
    "Represent daily demand and supply variability using random values.",
    "Simulate warehouse distribution and vehicle capacity constraints.",
    "Compare five different operational scenarios.",
    "Measure service level, cost, delivery time and resource utilization.",
    "Present findings using statistical summaries and visualizations."
]

for item in objectives:
    doc.add_paragraph(item, style="List Bullet")

# ------------------------------------------------------------
# 6. DATASET DESCRIPTION
# ------------------------------------------------------------

doc.add_heading("3. Dataset Description", level=1)

doc.add_paragraph(
    "The simulation reuses the hypothetical supply-chain datasets "
    "developed in Week 4. These datasets describe transportation "
    "routes, warehouse capacities and distribution centre demand."
)

dataset_rows = [
    ["Transportation routes", "12"],
    ["Warehouses", "3"],
    ["Distribution centres", "4"],
    ["Total warehouse capacity", "1,500 units"],
    ["Total original demand", "1,300 units"]
]

add_table(["Dataset Information", "Value"], dataset_rows)

doc.add_paragraph(
    "Warehouse capacities are distributed across the 30 simulated "
    "days. Original distribution demand is also converted into "
    "average daily demand. Random variation is applied to represent "
    "uncertain operating conditions."
)

# ------------------------------------------------------------
# 7. METHODOLOGY
# ------------------------------------------------------------

doc.add_heading("4. Simulation Methodology", level=1)

doc.add_paragraph(
    "The simulation uses a daily time-step approach. Each replication "
    "represents 30 days of logistics operations. Five scenarios are "
    "evaluated, with 100 independent replications for each scenario."
)

doc.add_heading("4.1 Random Variables", level=2)

random_rows = [
    ["Daily demand", "Normal variation around scenario-adjusted demand"],
    ["Warehouse supply", "Uniform variation between 85% and 100% of daily capacity"],
    ["Traffic", "Uniform variation between 85% and 125% of adjusted route time"],
    ["Fleet availability", "Uniform variation between 90% and 110% of adjusted fleet size"]
]

add_table(["Variable", "Simulation Method"], random_rows)

doc.add_heading("4.2 Operational Constraints", level=2)

constraints = [
    "Shipments cannot exceed available warehouse supply.",
    "Shipments cannot exceed outstanding distribution centre demand.",
    "Total shipments cannot exceed available vehicle transport capacity.",
    "Shipments are allocated using a cost-first, shorter-time tie-breaking route heuristic.",
    "A shipment is classified as on time when its simulated route time is no more than six days."
]

for item in constraints:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("4.3 Performance Measures", level=2)

doc.add_paragraph(
    "Service Level (%) = (Total Delivered Units / Total Requested Units) × 100"
)

doc.add_paragraph(
    "Unfulfilled Demand = Total Requested Units − Total Delivered Units"
)

doc.add_paragraph(
    "Warehouse Utilization (%) = (Delivered Units / Available Warehouse Supply) × 100"
)

doc.add_paragraph(
    "On-Time Delivery (%) = (Units Delivered Within the Six-Day Threshold "
    "/ Total Delivered Units) × 100"
)

doc.add_paragraph(
    "Transportation Cost is calculated by multiplying the shipment "
    "quantity on each route by its cost per unit and summing the "
    "result across all routes."
)

# ------------------------------------------------------------
# 8. SCENARIO DEFINITIONS
# ------------------------------------------------------------

doc.add_heading("5. Scenario Definitions", level=1)

scenario_rows = [
    ["Baseline", "Normal demand, traffic and fleet availability"],
    ["High Demand", "Demand increased by 20%"],
    ["Traffic Disruption", "Route delivery times increased by 50%"],
    ["Limited Fleet", "Fleet availability reduced by 30%"],
    ["Combined Disruption", "High demand, traffic disruption and reduced fleet"]
]

add_table(["Scenario", "Operating Conditions"], scenario_rows)

# ------------------------------------------------------------
# 9. SIMULATION RESULTS
# ------------------------------------------------------------

doc.add_heading("6. Simulation Results", level=1)

doc.add_paragraph(
    f"The model completed {len(replications)} independent "
    f"replications and generated {len(pd.read_csv(OUTPUT_DIR / 'daily_simulation_results.csv'))} "
    "daily records. Each replication covered 30 simulated days."
)

result_rows = []

for _, row in summary.iterrows():
    result_rows.append([
        row["Scenario"],
        f'{row["Average_Service_Level"]:.2f}%',
        f'{row["Average_Unfulfilled"]:.2f}',
        f'{row["Average_Transportation_Cost"]:.2f}',
        f'{row["Average_Delivery_Time"]:.2f}',
        f'{row["Average_On_Time"]:.2f}%'
    ])

add_table(
    [
        "Scenario",
        "Service Level",
        "Unfulfilled Units",
        "Transportation Cost",
        "Delivery Time",
        "On-Time Delivery"
    ],
    result_rows
)

doc.add_heading("6.1 Statistical Variability", level=2)

doc.add_paragraph(
    "The model records results from 100 replications per scenario. "
    "The standard deviation of service level and transportation cost "
    "indicates how much performance varies between independent runs."
)

variability_rows = []

for _, row in summary.iterrows():
    variability_rows.append([
        row["Scenario"],
        f'{row["Service_Level_Std"]:.2f}',
        f'{row["Cost_Std"]:.2f}'
    ])

add_table(
    ["Scenario", "Service Level Std. Dev.", "Cost Std. Dev."],
    variability_rows
)

# ------------------------------------------------------------
# 10. VISUALIZATIONS
# ------------------------------------------------------------

doc.add_heading("7. Visual Analysis", level=1)

add_chart(
    "service_level_comparison.png",
    "Figure 1: Service level comparison across five scenarios."
)

add_chart(
    "unfulfilled_demand_comparison.png",
    "Figure 2: Average unfulfilled demand across scenarios."
)

add_chart(
    "transportation_cost_comparison.png",
    "Figure 3: Average transportation cost across scenarios."
)

add_chart(
    "delivery_time_comparison.png",
    "Figure 4: Average delivery time across scenarios."
)

add_chart(
    "on_time_delivery_comparison.png",
    "Figure 5: On-time delivery performance across scenarios."
)

add_chart(
    "service_level_variability.png",
    "Figure 6: Distribution of service level across 100 replications."
)

# ------------------------------------------------------------
# 11. FINDINGS AND DISCUSSION
# ------------------------------------------------------------

doc.add_heading("8. Findings and Discussion", level=1)

baseline_service = metric("Baseline", "Average_Service_Level")
high_service = metric("High Demand", "Average_Service_Level")
traffic_ontime = metric("Traffic Disruption", "Average_On_Time")
fleet_service = metric("Limited Fleet", "Average_Service_Level")
combined_service = metric("Combined Disruption", "Average_Service_Level")

findings = [
    (
        f"The Baseline scenario achieved an average service level "
        f"of {baseline_service:.2f}%, indicating strong fulfilment "
        "under normal operating conditions."
    ),
    (
        f"The High Demand scenario reduced service level to "
        f"{high_service:.2f}%, showing that increased demand places "
        "pressure on available resources."
    ),
    (
        f"Traffic Disruption reduced on-time delivery to "
        f"{traffic_ontime:.2f}%. Delivery delays can therefore occur "
        "even when the overall service level remains high."
    ),
    (
        f"The Limited Fleet scenario achieved a service level of "
        f"{fleet_service:.2f}%, demonstrating the impact of reduced "
        "transportation capacity."
    ),
    (
        f"The Combined Disruption scenario had the lowest service "
        f"level at {combined_service:.2f}%, showing the cumulative "
        "effect of multiple operational challenges."
    )
]

for finding in findings:
    doc.add_paragraph(finding, style="List Bullet")

doc.add_paragraph(
    "Transportation cost must be interpreted together with the "
    "number of units delivered. Lower total cost in scenarios with "
    "limited fleet capacity does not necessarily represent better "
    "efficiency, because fewer units were transported. Cost per "
    "delivered unit would provide an additional efficiency measure."
)

# ------------------------------------------------------------
# 12. RECOMMENDATIONS
# ------------------------------------------------------------

doc.add_heading("9. Recommendations", level=1)

recommendations = [
    "Maintain sufficient vehicle availability to protect fulfilment performance.",
    "Use demand forecasts to prepare additional resources during demand increases.",
    "Monitor traffic conditions and consider alternative routes during disruptions.",
    "Maintain contingency transportation capacity for unexpected operational events.",
    "Track service level, on-time delivery and cost per delivered unit together.",
    "Use repeated simulation experiments to evaluate operational plans before implementation."
]

for item in recommendations:
    doc.add_paragraph(item, style="List Bullet")

# ------------------------------------------------------------
# 13. LIMITATIONS
# ------------------------------------------------------------

doc.add_heading("10. Limitations", level=1)

limitations = [
    "The warehouse, route and demand datasets are hypothetical.",
    "The simulation uses simplified daily demand and supply distributions.",
    "The route allocation method is a cost-first heuristic, not a mathematical optimization solver.",
    "Vehicle capacity is represented as a simplified daily unit limit.",
    "The six-day on-time threshold is an assumed project parameter.",
    "The model does not include vehicle breakdowns, fuel price changes, driver schedules or warehouse handling delays."
]

for item in limitations:
    doc.add_paragraph(item, style="List Bullet")

# ------------------------------------------------------------
# 14. CONCLUSION
# ------------------------------------------------------------

doc.add_heading("11. Conclusion", level=1)

doc.add_paragraph(
    "The Week 5 project developed a Python-based logistics "
    "simulation to evaluate warehouse distribution under uncertain "
    "operating conditions. Five scenarios were tested using 100 "
    "replications of a 30-day simulation. The results demonstrate "
    "that demand increases, traffic disruptions and fleet shortages "
    "affect different dimensions of logistics performance. In "
    "particular, limited fleet availability and combined disruptions "
    "created substantial fulfilment challenges. Statistical summaries "
    "and visualizations provided a structured way to compare "
    "operational outcomes. The project demonstrates how simulation "
    "can support logistics planning, risk assessment and resource "
    "allocation decisions."
)

# ------------------------------------------------------------
# 15. TOOLS AND OUTPUT FILES
# ------------------------------------------------------------

doc.add_heading("12. Tools and Technologies", level=1)

tools_used = [
    "Python 3.12",
    "Pandas for dataset handling and statistical summaries",
    "NumPy for random simulation and variability",
    "Matplotlib and Seaborn for visualizations",
    "python-docx for report generation",
    "Visual Studio Code for development"
]

for item in tools_used:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("Appendix: Project Outputs", level=1)

appendix_items = [
    "simulation.py - Main simulation model",
    "outputs/daily_simulation_results.csv - Daily results",
    "outputs/replication_results.csv - Replication-level results",
    "outputs/scenario_summary.csv - Scenario statistics",
    "visualizations/ - Six comparison charts",
    "reports/ - Generated project report"
]

for item in appendix_items:
    doc.add_paragraph(item, style="List Bullet")

# ------------------------------------------------------------
# 16. SAVE REPORT
# ------------------------------------------------------------

doc.save(REPORT_FILE)

print("\n" + "=" * 60)
print("WEEK 5 REPORT GENERATED SUCCESSFULLY!")
print("=" * 60)
print("Report:", REPORT_FILE)
print("Scenarios included:", len(summary))
print("Replications analyzed:", len(replications))
print("Visualizations included: 6")

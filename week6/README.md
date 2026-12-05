
# Week 6: Integrated Logistics Data Science Project

## Project Overview
This project integrates data cleaning, exploratory data analysis, predictive modeling, transportation optimization, scenario analysis, and operational recommendations to study logistics efficiency.

## Objectives
- Clean and validate large-scale transportation data.
- Analyze demand patterns by hour, day, and pickup location.
- Predict hourly transportation demand using machine learning.
- Optimize transportation allocation under capacity and delivery-time constraints.
- Evaluate operational scenarios.
- Generate data-driven recommendations.

## Datasets
### NYC Yellow Taxi Dataset
The January 2024 NYC Yellow Taxi dataset is used for demand analysis, data cleaning, and predictive modeling.

### Hypothetical Supply Chain Dataset
Separate hypothetical warehouse, transportation-cost, and distribution-demand datasets from Week 4 are used for optimization and scenario analysis.

**Note:** The taxi dataset and hypothetical supply-chain network represent separate operational contexts. They are connected through the broader logistics demand-planning framework, not treated as the same system.

## Technologies Used
- Python
- Pandas and NumPy
- Matplotlib
- Scikit-learn
- PuLP
- Python-docx
- Joblib

## Project Structure
```text
week6/
├── data/
│   ├── raw/
│   └── processed/
├── models/
├── outputs/
├── reports/
├── visualizations/
├── data_cleaning.py
├── exploratory_analysis.py
├── predictive_modeling.py
├── integrated_optimization.py
├── scenario_analysis.py
├── scenario_visualizations.py
├── recommendations.py
├── generate_report.py
└── README.md
```

## Key Results

### Data Cleaning
- 2,963,707 source records processed.
- 744 hourly records retained for January 2024.
- 260 pickup zones analyzed.

### Exploratory Data Analysis
- Total January demand: 2,963,689 trips.
- Peak hourly demand: 9,151 trips.
- Highest average demand hour: 6 PM.
- Busiest day: Thursday.
- Highest-volume pickup zone: Zone 132.

### Predictive Modeling
Random Forest achieved the best test performance:

| Metric | Result |
|---|---:|
| MAE | 281.81 |
| RMSE | 402.33 |
| R² | 0.9698 |

The evaluation uses rolling one-hour-ahead predictions with actual prior observations.

### Transportation Optimization
- Optimal transportation cost: 5,900.
- Total shipments: 1,300 units.
- Average delivery time: 3.5385 time units.
- Unused warehouse capacity: 200 units.

### Scenario Analysis
Three scenarios were evaluated:
- Baseline
- High demand (+5%)
- W1 warehouse capacity reduction (-20%)

The high-demand scenario was infeasible under the combined demand and delivery-time constraints.

## Execution Order
Run the scripts from the project root in this order:

1. `python week6/data_cleaning.py`
2. `python week6/exploratory_analysis.py`
3. `python week6/predictive_modeling.py`
4. `python week6/integrated_optimization.py`
5. `python week6/scenario_analysis.py`
6. `python week6/scenario_visualizations.py`
7. `python week6/recommendations.py`
8. `python week6/generate_report.py`

## Final Report
The comprehensive report is available at:

`reports/Week6_Integrated_Logistics_Data_Science_Report.docx`

It includes methodology, results, visualizations, optimization findings, scenario analysis, recommendations, and project limitations.

## Limitations
- The taxi dataset represents January 2024 and may not represent current demand.
- The supply-chain network uses hypothetical input data.
- Forecasting results are based on a chronological test period.
- Optimization results depend on the assumed capacities, costs, and delivery-time constraints.
- Model performance does not guarantee identical results in real-world operations.

## Conclusion
This project demonstrates how data science techniques can support logistics demand analysis, forecasting, resource allocation, scenario evaluation, and operational decision-making.

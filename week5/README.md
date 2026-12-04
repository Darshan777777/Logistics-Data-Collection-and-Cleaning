# Week 5: Simulation and Scenario Analysis for Logistics Operations

## 1. Project Overview

This project develops a Python-based simulation model to evaluate logistics operations under different operating conditions. It examines how changes in customer demand, traffic conditions, and available fleet capacity affect delivery performance, transportation costs, and warehouse utilization.

The simulation uses the transportation network datasets developed in Week 4.

## 2. Objectives

- Simulate daily logistics operations over a 30-day period.
- Evaluate five different operational scenarios.
- Introduce randomness to represent real-world uncertainty.
- Measure delivery performance, transportation costs, and resource utilization.
- Compare scenario outcomes using statistical summaries and visualizations.

## 3. Tools and Technologies

- Python 3
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Python-docx

## 4. Dataset

The simulation reuses the datasets created in Week 4:

- `transportation_costs.csv` – transportation costs and delivery times between warehouses and distribution centres.
- `warehouse_capacity.csv` – available warehouse supply capacities.
- `distribution_demand.csv` – demand at each distribution centre.

These datasets provide the foundation for the simulated logistics network.

## 5. Simulation Configuration

| Parameter | Value |
|---|---:|
| Simulation duration | 30 days |
| Replications per scenario | 100 |
| Number of scenarios | 5 |
| Total replications | 500 |
| Total daily records | 15,000 |
| Random seed | 42 |
| Base fleet capacity | 16 |

Random variation is introduced into daily demand, warehouse availability, fleet capacity, and delivery times.

## 6. Scenarios Analyzed

1. **Baseline:** Normal demand, traffic, and fleet capacity.
2. **High Demand:** Customer demand increases by 20%.
3. **Traffic Disruption:** Delivery times increase by 50%.
4. **Limited Fleet:** Available fleet capacity decreases by 30%.
5. **Combined Disruption:** Demand increases by 20%, delivery times increase by 50%, and fleet capacity decreases by 30%.

## 7. Simulation Methodology

The simulation runs each scenario for 30 days and repeats it 100 times using reproducible random seeds.

For each simulated day, the program:

1. Generates demand using a normal random variation.
2. Calculates available warehouse supply.
3. Adjusts fleet capacity according to the scenario.
4. Applies traffic-related variation to delivery times.
5. Allocates shipments using a cost-first route selection heuristic.
6. Calculates delivery performance and operational costs.

The simulation uses available supply and transport capacity as operational constraints. It is an illustrative model rather than a full mathematical optimization system.

## 8. Performance Metrics

- Service level (%)
- Requested and delivered units
- Unfulfilled demand
- Transportation cost
- Average delivery time
- On-time delivery percentage
- Warehouse utilization (%)
- Service-level variability

## 9. Key Results

| Scenario | Service Level | Unfulfilled Units | Avg. Delivery Time | On-Time Delivery |
|---|---:|---:|---:|---:|
| Baseline | 98.29% | 22.30 | 3.98 | 88.41% |
| High Demand | 84.64% | 240.24 | 3.71 | 92.25% |
| Traffic Disruption | 98.34% | 21.57 | 5.97 | 75.83% |
| Limited Fleet | 74.23% | 335.26 | 3.23 | 99.90% |
| Combined Disruption | 62.01% | 592.33 | 4.68 | 99.75% |

The baseline scenario achieves a high service level of 98.29%. High demand reduces service performance, while traffic disruption significantly increases average delivery time and reduces on-time delivery.

Limited fleet capacity causes substantial unfulfilled demand. The combined disruption scenario produces the lowest service level, at 62.01%.

The high on-time percentages in the limited-fleet and combined-disruption scenarios must be interpreted alongside service level: they describe the proportion of delivered units meeting the time threshold, not the proportion of all requested units delivered.

## 10. Visualizations

The project generates six charts:

- `service_level_comparison.png`
- `unfulfilled_demand_comparison.png`
- `transportation_cost_comparison.png`
- `delivery_time_comparison.png`
- `on_time_delivery_comparison.png`
- `service_level_variability.png`

These visualizations are stored in the `visualizations/` folder.

## 11. Project Structure

```text
week5/
├── data/
├── outputs/
│   ├── daily_simulation_results.csv
│   ├── replication_results.csv
│   └── scenario_summary.csv
├── visualizations/
├── reports/
│   └── Week5_Logistics_Simulation_Report_Darshan_Rathish_Kumar.docx
├── simulation.py
├── generate_report.py
└── README.md
```

The input datasets are reused from `week4/data/`.

## 12. How to Run the Project

Run these commands from the main project directory:

```bash
python week5/simulation.py
python week5/generate_report.py
```

The first command runs the simulation and generates CSV outputs and visualizations. The second command creates the Word report.

## 13. Limitations and Future Improvements

The current model uses a simplified cost-first route allocation heuristic and hypothetical operational assumptions. It does not represent every real-world factor, such as vehicle breakdowns, driver working-hour restrictions, fuel-price changes, or detailed route-level scheduling.

Future improvements could include:

- Implementing vehicle routing optimization.
- Introducing vehicle breakdown and maintenance scenarios.
- Modeling inventory replenishment and stockouts.
- Adding fuel costs and driver scheduling constraints.
- Comparing heuristic routing with optimization algorithms.

## 14. Conclusion

This project demonstrates how simulation and scenario analysis can help evaluate logistics operations under uncertainty. The results show that demand increases, traffic disruptions, and fleet limitations affect logistics performance in different ways. Simulation provides a useful foundation for identifying operational risks and developing more resilient logistics strategies.
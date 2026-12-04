# Week 4: Supply Chain Network Optimization

## Project Overview

This project develops an optimization model for a hypothetical supply chain network involving three warehouses and four distribution centres.

The objective is to minimize total transportation costs while satisfying distribution-centre demand, respecting warehouse capacity limits, and maintaining an average delivery-time limit.

The optimization model is implemented in Python using PuLP and the CBC solver.

## Objectives

- Minimize total transportation costs.
- Allocate shipments efficiently across warehouses.
- Satisfy the demand of every distribution centre.
- Respect warehouse supply capacities.
- Maintain a weighted average delivery time of no more than 3.6 time units.
- Evaluate the impact of changing demand and warehouse capacity.

## Technologies Used

- Python 3.12
- Pandas
- NumPy
- Matplotlib
- Seaborn
- PuLP
- CBC Solver

## Network Description

The hypothetical network contains:

- 3 warehouses: W1, W2, W3
- 4 distribution centres: D1, D2, D3, D4
- Total warehouse capacity: 1,500 units
- Total distribution demand: 1,300 units

### Warehouse Capacities

| Warehouse | Capacity |
|---|---:|
| W1 | 500 |
| W2 | 400 |
| W3 | 600 |
| **Total** | **1,500** |

### Distribution Centre Demand

| Distribution Centre | Demand |
|---|---:|
| D1 | 300 |
| D2 | 250 |
| D3 | 400 |
| D4 | 350 |
| **Total** | **1,300** |

## Optimization Methodology

The model uses linear programming to determine the quantity shipped from each warehouse to each distribution centre.

### Objective Function

Minimize total transportation cost:

Minimize Z = Σ (Transportation Cost × Shipment Quantity)

### Constraints

1. **Warehouse capacity:** Total shipments from each warehouse cannot exceed its available capacity.
2. **Demand satisfaction:** Each distribution centre must receive its required demand.
3. **Delivery-time limit:** Weighted average delivery time must not exceed 3.6 time units.
4. **Non-negativity:** Shipment quantities cannot be negative.

## Baseline Optimization Results

The CBC solver returned an optimal solution.

- **Minimum transportation cost:** 5,900 cost units
- **Total quantity shipped:** 1,300 units
- **Weighted average delivery time:** 3.54 time units
- **Unused warehouse capacity:** 200 units
- **Solver status:** Optimal

### Optimal Shipping Plan

| Warehouse | Distribution Centre | Quantity |
|---|---|---:|
| W1 | D1 | 300 |
| W2 | D2 | 250 |
| W2 | D4 | 150 |
| W3 | D3 | 400 |
| W3 | D4 | 200 |
| **Total** | | **1,300** |

## Scenario Analysis

Three scenarios were evaluated.

| Scenario | Total Demand | Total Supply | Minimum Cost | Status |
|---|---:|---:|---:|---|
| Baseline | 1,300 | 1,500 | 5,900 | Optimal |
| High Demand (+5%) | 1,365 | 1,500 | Infeasible | Infeasible |
| Reduced W1 Capacity (-20%) | 1,300 | 1,400 | 5,900 | Optimal |

### Findings

- The baseline scenario produced an optimal solution with a transportation cost of 5,900.
- The high-demand scenario was infeasible under the 3.6 average delivery-time constraint. Although total supply exceeded total demand, the additional demand could not be allocated while satisfying all model constraints.
- Reducing W1 capacity by 20% did not affect the optimal cost because the baseline plan used only 300 units from W1, within its revised capacity of 400 units.

The scenario comparison charts are available in the `visualizations` folder.

## Project Structure

```text
week4/
│
├── data/
│   ├── transportation_costs.csv
│   ├── warehouse_capacity.csv
│   └── distribution_demand.csv
│
├── outputs/
│   ├── optimal_shipping_plan.csv
│   └── scenario_analysis_results.csv
│
├── visualizations/
│   ├── scenario_cost_comparison.png
│   └── scenario_delivery_time.png
│
├── reports/
│   └── Week4_Supply_Chain_Network_Optimization_Report_Darshan_Rathish_Kumar.docx
│
├── create_dataset.py
├── optimization.py
├── scenario_analysis.py
└── README.md
```

## How to Run the Project

### 1. Install dependencies

```bash
python -m pip install pandas numpy matplotlib seaborn pulp
python -m pip install "pulp[cbc]"
```

### 2. Generate datasets

```bash
python week4/create_dataset.py
```

### 3. Run the optimization model

```bash
python week4/optimization.py
```

### 4. Run scenario analysis

```bash
python week4/scenario_analysis.py
```

Run these commands from the main project directory.

## Limitations

- The dataset is hypothetical and designed for educational purposes.
- Transportation costs and delivery times are assumed to be fixed.
- The model uses continuous shipment quantities.
- Real-world uncertainty, vehicle availability, fuel price changes, and demand fluctuations are not fully represented.

## Future Improvements

- Use real-world transportation and demand datasets.
- Include vehicle capacity and fleet availability.
- Introduce multiple transportation modes.
- Add uncertain demand and delivery times.
- Extend the model to multiple planning periods.

## Conclusion

This project demonstrates how linear programming can support supply chain network decisions. The PuLP optimization model identifies a cost-efficient shipping plan while satisfying warehouse capacities, distribution demand, and delivery-time requirements.

Scenario analysis further demonstrates how changes in demand and warehouse capacity can affect the feasibility and performance of a supply chain network.

---

**Project:** Supply Chain Network Optimization  
**Week:** 4  
**Author:** Darshan Rathish Kumar  
**Date:** 4 December 2026
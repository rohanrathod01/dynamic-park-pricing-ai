# 📊 Theme Park Data Analytics & Pricing Logic
### **Deloitte Digital Camp 2026 | Team B: Data Insights Repository**

This repository contains the technical analysis, data simulations, and visualization logic used to identify revenue leakage and power the AI-driven pricing engine for the Deloitte Digital Camp 2026.

---

## 🎯 Analytical Objective
The goal of this analysis was to move beyond basic surcharges by identifying the **Environmental-Temporal Intersection**. We analyzed how external factors (Weather) impact attendance during internal factors (Seasonality/Holidays) to create a multi-objective pricing strategy.

---

## 🛠 Data Science Stack
- **Language:** Python 3.x
- **Libraries:**
  - `Pandas` & `NumPy`: For data cleaning and feature engineering.
  - `Matplotlib` & `Seaborn`: For high-fidelity business visualizations.
  - `Scikit-learn`: For demand elasticity modeling and predictive logic.
- **Tools:** VS Code, Jupyter Notebooks

---

## 📈 Key Insights & Visualizations

### 1. Weather Impact Simulation
Analyzed the correlation between precipitation levels and visitor volume. 
- **Finding:** A >40% rain probability leads to a 35% drop in attendance, even on peak holidays.

### 2. Seasonality vs. Environmental Intersection
Generated grouped bar charts to compare "Normal" vs. "Peak" days under various weather conditions.
- **The Revenue Trap:** Identified that static "Peak Surcharges" during rain lead to the lowest visitor satisfaction and secondary spend.

### 3. Dynamic Pricing Logic (The "Smart" Engine)
Developed the Python logic to trigger:
- **Surge Premium:** Sunny + Peak Days.
- **Rainy Day Bundle:** Rainy + Peak Days (Incentivizing F&B/Retail).
- **Volume Optimization:** Standard Weekdays.

---

## 📁 Repository Structure
```text
├── notebooks/           # Jupyter notebooks with full EDA
├── scripts/             # Python scripts for data generation
├── visuals/             # Exported PNGs for the Slide Deck
├── data/                # Sample CSVs (Attendance & Weather Logs)
└── README.md
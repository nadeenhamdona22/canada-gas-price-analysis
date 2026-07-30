# 🛢️ Global Oil Prices & Canadian Gas Prices (2020–2026)

## What This Project Is About
This project analyzes the relationship between global crude oil prices 
and Canadian retail gasoline prices from 2020 to 2026, merging two 
public datasets into a single unified pipeline. Built as a full 
end-to-end data analytics project covering data cleaning, exploratory 
analysis, predictive modeling, and dashboard visualization.

## Key Findings
- Correlation between WTI crude and Canadian gas price: **0.94** (very strong)
- Prediction model R² score: **0.84**
- Most expensive city: **Vancouver (avg 169.65 ¢/L)**
- Biggest price spike: **June 2022 — 209.97 ¢/L**
- A secondary price increase occurred in 2026, pushing prices upward from approximately 131 ¢/L

## Tools Used
| Tool | Purpose |
|------|---------|
| Python (pandas, matplotlib, scikit-learn) | ETL, EDA, prediction model |
| SQLite | Data storage and SQL queries |
| Tableau Public | Interactive dashboard |

## How To Run This Project
1. Download both CSVs into `data/raw/`
2. Run scripts in order: step1 → step2 → step3 → step4 → step5 → step6 → step7 → step8
3. Open Tableau and connect to `data/cleaned/merged_final.csv`

## Project Structure
gas_project/
├── data/
│   ├── raw/           ← original unmodified CSVs
│   └── cleaned/       ← cleaned files + charts
├── notebooks/         ← Python scripts (step2–step8)
├── sql/               ← queries.sql + data_dictionary.md
└── README.md

## Dashboard
[View on Tableau Public](https://public.tableau.com/app/profile/nadeen.hamdona/viz/COSCPROJECT_GAS/Dashboard1?publish=yes)


## Data Sources
1. Ontario Open Government Portal — Canadian Gas Prices (Ontario Open Gov Licence)
2. FRED / U.S. EIA — WTI Crude Oil Prices (Public Domain)

# 🛢️ Global Conflict & Canadian Gas Prices (2020–2026)

## What This Project Is About
This project analyzes how global conflict events — specifically the 
Russia-Ukraine war (2022) and US/Israel strikes on Iran (2026) — 
drove up Canadian retail gasoline prices. Built as a full end-to-end 
data analytics pipeline for a university course project.

## Key Findings
- Correlation between WTI crude and Canadian gas price: **0.94** (very strong)
- Prediction model R² score: **0.84**
- Most expensive city: **Vancouver (avg 169.65 ¢/L)**
- Biggest price spike: **June 2022 — 209.97 ¢/L during Russia-Ukraine War**
- Iran conflict (2026) caused a secondary spike, pushing prices from ~131 to rising

## Tools Used
| Tool | Purpose |
|------|---------|
| Python (pandas, matplotlib, scikit-learn) | ETL, EDA, prediction model |
| SQLite | Data storage and SQL queries |
| Tableau Public | Interactive dashboard |

## How To Run This Project
1. Download both CSVs into `data/raw/`
2. Run scripts in order: step2 → step3 → step4 → step5 → step6 → step7 → step8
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
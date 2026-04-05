# Data Dictionary

## Table: canada_gas
| Column | Type   | Description                              | Transformation Applied         |
|--------|--------|------------------------------------------|-------------------------------|
| date   | date   | First day of each month                  | Converted from string to date |
| city   | text   | Canadian city name                       | Melted from wide to long format|
| price  | float  | Total pump price in cents per litre (¢/L)| Filtered to Total rows only   |

## Table: wti_crude
| Column        | Type  | Description                        | Transformation Applied         |
|---------------|-------|------------------------------------|-------------------------------|
| date          | date  | First day of each month            | Converted from string to date |
| wti_price_usd | float | WTI crude oil price in USD/barrel  | Rounded to 2 decimal places   |

## Table: merged_data
| Column               | Type  | Description                              | Transformation Applied                    |
|----------------------|-------|------------------------------------------|------------------------------------------|
| date                 | date  | First day of each month                  | Joined on year-month period              |
| avg_canada_gas_price | float | Average gas price across all cities (¢/L)| Grouped mean of all cities per month     |
| wti_price_usd        | float | WTI crude oil price (USD/barrel)         | Joined from wti_crude table              |
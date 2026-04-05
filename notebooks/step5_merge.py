import pandas as pd

gas = pd.read_csv(r'C:\Users\nadee\gas_project\data\cleaned\canada_gas_clean.csv')
oil = pd.read_csv(r'C:\Users\nadee\gas_project\data\cleaned\wti_crude_clean.csv')

gas['date'] = pd.to_datetime(gas['date'])
oil['date'] = pd.to_datetime(oil['date'])

# Average gas price across all cities per month
gas_monthly = gas.groupby('date')['price'].mean().reset_index()
gas_monthly.columns = ['date', 'avg_canada_gas_price']
gas_monthly['avg_canada_gas_price'] = gas_monthly['avg_canada_gas_price'].round(2)

# Match by year-month
gas_monthly['month'] = gas_monthly['date'].dt.to_period('M')
oil['month'] = oil['date'].dt.to_period('M')

# Merge
merged = pd.merge(gas_monthly, oil[['month', 'wti_price_usd']], on='month', how='inner')
merged = merged.drop(columns=['month'])

# Save
merged.to_csv(r'C:\Users\nadee\gas_project\data\cleaned\merged_final.csv', index=False)
print("✅ Merged!")
print(merged.shape)
print(merged.head(10))
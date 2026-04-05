import pandas as pd

oil = pd.read_csv(r'C:\Users\nadee\gas_project\data\raw\wti_crude_raw.csv')

# Rename columns to simple names
oil.columns = ['date', 'wti_price_usd']

# Convert date
oil['date'] = pd.to_datetime(oil['date'])

# Keep 2020 onwards
oil = oil[oil['date'] >= '2020-01-01']

# Drop missing
oil = oil.dropna()

# Round to 2 decimals
oil['wti_price_usd'] = oil['wti_price_usd'].round(2)

# Save
oil.to_csv(r'C:\Users\nadee\gas_project\data\cleaned\wti_crude_clean.csv', index=False)
print("✅ Oil data cleaned!")
print(oil.head(10))
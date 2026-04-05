import pandas as pd

# Load raw data
gas = pd.read_csv(r'C:\Users\nadee\gas_project\data\raw\canada_gas_raw.csv')

# Make column names lowercase
gas.columns = gas.columns.str.strip().str.lower().str.replace(' ', '_')

# Keep only TOTAL rows (not Base or Tax separately)
print("Tax Status values:", gas['tax_status'].unique())
gas = gas[gas['tax_status'] == 'Total']

# Convert date
gas['date'] = pd.to_datetime(gas['date'])

# Keep only 2020 onwards
gas = gas[gas['date'] >= '2020-01-01']

# The cities are columns — let's melt them into rows
# This turns: Date | Toronto | Ottawa | Calgary ...
# Into:        Date | City   | Price
city_columns = ['toronto', 'ottawa', 'thunder_bay',
                "st._john's,_newfoundland", 'charlottetown',
                'halifax', 'saint_john,_new_brunswick',
                'montreal', 'winnipeg', 'regina', 'calgary', 'vancouver']

gas = gas.melt(id_vars=['date'], value_vars=city_columns,
               var_name='city', value_name='price')

# Clean up city names
gas['city'] = gas['city'].str.replace('_', ' ').str.title()

# Drop missing
print("Missing values:", gas.isnull().sum())
gas = gas.dropna(subset=['price'])

# Drop duplicates
gas = gas.drop_duplicates()

# Final shape check
print("✅ Gas data cleaned!")
print(gas.shape)
print(gas.head(10))

# Save
gas.to_csv(r'C:\Users\nadee\gas_project\data\cleaned\canada_gas_clean.csv', index=False)
print("✅ Saved to cleaned folder!")
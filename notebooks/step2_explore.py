import pandas as pd

gas = pd.read_csv(r'C:\Users\nadee\gas_project\data\raw\canada_gas_raw.csv')
oil = pd.read_csv(r'C:\Users\nadee\gas_project\data\raw\wti_crude_raw.csv')

print("=== GAS DATASET ===")
print(gas.head(10))
print(gas.columns.tolist())
print(gas.shape)
print(gas.dtypes)

print("\n=== OIL DATASET ===")
print(oil.head(10))
print(oil.columns.tolist())
print(oil.shape)
print(oil.dtypes)

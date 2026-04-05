import pandas as pd
import sqlite3

df     = pd.read_csv(r'C:\Users\nadee\gas_project\data\cleaned\merged_final.csv')
gas    = pd.read_csv(r'C:\Users\nadee\gas_project\data\cleaned\canada_gas_clean.csv')
oil    = pd.read_csv(r'C:\Users\nadee\gas_project\data\cleaned\wti_crude_clean.csv')

# Create the database
conn = sqlite3.connect(r'C:\Users\nadee\gas_project\data\gas_project.db')

# Load tables in
gas.to_sql('canada_gas',   conn, if_exists='replace', index=False)
oil.to_sql('wti_crude',    conn, if_exists='replace', index=False)
df.to_sql('merged_data',   conn, if_exists='replace', index=False)
print("✅ 3 tables loaded into database!")

# Query 1: Average gas price per year
q1 = pd.read_sql("""
    SELECT strftime('%Y', date) AS year,
           ROUND(AVG(avg_canada_gas_price), 2) AS avg_price
    FROM merged_data
    GROUP BY year
    ORDER BY year
""", conn)
print("\n📊 Average gas price by year:")
print(q1)

# Query 2: Most expensive months
q2 = pd.read_sql("""
    SELECT date, avg_canada_gas_price, wti_price_usd
    FROM merged_data
    ORDER BY avg_canada_gas_price DESC
    LIMIT 10
""", conn)
print("\n📊 Top 10 most expensive months:")
print(q2)

# Query 3: Most expensive cities
q3 = pd.read_sql("""
    SELECT city, ROUND(AVG(price), 2) AS avg_price
    FROM canada_gas
    GROUP BY city
    ORDER BY avg_price DESC
""", conn)
print("\n📊 Most expensive cities:")
print(q3)

conn.close()
print("\n✅ All done! Database saved.")
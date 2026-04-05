import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv(r'C:\Users\nadee\gas_project\data\cleaned\merged_final.csv')
df = df.dropna()

# Shuffle the data so split is random not time-based
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

X = df['wti_price_usd'].values
y = df['avg_canada_gas_price'].values

# 80/20 split
split = int(len(df) * 0.8)
X_train, X_test = X[:split], X[split:]
y_train, y_test = y[:split], y[split:]

# Linear regression
slope     = np.cov(X_train, y_train)[0][1] / np.var(X_train)
intercept = np.mean(y_train) - slope * np.mean(X_train)
y_pred    = slope * X_test + intercept

# R² score
ss_res = np.sum((y_test - y_pred) ** 2)
ss_tot = np.sum((y_test - np.mean(y_test)) ** 2)
r2     = 1 - (ss_res / ss_tot)

# MAE
mae = np.mean(np.abs(y_test - y_pred))

# Correlation
corr = np.corrcoef(X, y)[0][1]

print(f"✅ R² Score: {r2:.2f}")
print(f"✅ Mean Absolute Error: {mae:.2f} cents/litre")
print(f"📐 Formula: gas_price = {slope:.2f} x WTI + {intercept:.2f}")
print(f"📊 Correlation: {corr:.2f}")

# Chart
plt.figure(figsize=(8, 5))
plt.scatter(y_test, y_pred, alpha=0.7, color='purple', label='Predictions')
plt.plot([y.min(), y.max()], [y.min(), y.max()], 'r--', label='Perfect prediction line')
plt.xlabel('Actual Gas Price (cents/L)')
plt.ylabel('Predicted Gas Price (cents/L)')
plt.title('Actual vs Predicted: Canadian Gas Price')
plt.legend()
plt.tight_layout()
plt.savefig(r'C:\Users\nadee\gas_project\data\cleaned\chart4_prediction.png', dpi=150)
plt.close()
print("✅ Chart saved!")
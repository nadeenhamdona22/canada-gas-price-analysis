import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

df = pd.read_csv(r'C:\Users\nadee\gas_project\data\cleaned\merged_final.csv')
gas = pd.read_csv(r'C:\Users\nadee\gas_project\data\cleaned\canada_gas_clean.csv')

df['date'] = pd.to_datetime(df['date'])
gas['date'] = pd.to_datetime(gas['date'])

# ── CONFLICT EVENT DATES ──────────────────────────────────────────
conflicts = {
    'COVID Crash\n(Apr 2020)': '2020-04-01',
    'Russia Invades\nUkraine (Feb 2022)': '2022-02-24',
    'US/Israel\nStrikes Iran (Mar 2026)': '2026-03-01'
}

# ══════════════════════════════════════════════════════
# CHART 1 — Dual axis: Gas price + Oil price over time
# ══════════════════════════════════════════════════════
fig, ax1 = plt.subplots(figsize=(14, 6))
ax2 = ax1.twinx()

ax1.plot(df['date'], df['avg_canada_gas_price'], color='#E63946', linewidth=2.5, label='Canadian Gas Price (¢/L)')
ax2.plot(df['date'], df['wti_price_usd'], color='#457B9D', linewidth=2.5, linestyle='--', label='WTI Crude (USD/barrel)')

for label, date in conflicts.items():
    ax1.axvline(pd.Timestamp(date), color='gray', linestyle=':', linewidth=1.5)
    ax1.text(pd.Timestamp(date), ax1.get_ylim()[0], label, fontsize=7.5, color='gray', rotation=90, va='bottom')

ax1.set_xlabel('Date', fontsize=12)
ax1.set_ylabel('Canadian Gas Price (¢/L)', color='#E63946', fontsize=11)
ax2.set_ylabel('WTI Crude Oil (USD/barrel)', color='#457B9D', fontsize=11)
ax1.set_title('Canadian Gas Price vs WTI Crude Oil (2020–2026)\nwith Global Conflict Events Annotated', fontsize=14, fontweight='bold')

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')

plt.tight_layout()
plt.savefig(r'C:\Users\nadee\gas_project\data\cleaned\chart1_dual_axis.png', dpi=150)
plt.show()
print("✅ Chart 1 done!")

# ══════════════════════════════════════════════════════
# CHART 2 — Bar chart: Average gas price by city
# ══════════════════════════════════════════════════════
city_avg = gas.groupby('city')['price'].mean().sort_values(ascending=True)

colors = ['#E63946' if p == city_avg.max() else '#457B9D' for p in city_avg]

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.barh(city_avg.index, city_avg.values, color=colors, edgecolor='white')

for bar, val in zip(bars, city_avg.values):
    ax.text(val + 0.5, bar.get_y() + bar.get_height()/2,
            f'{val:.1f}¢', va='center', fontsize=10)

ax.set_xlabel('Average Gas Price (¢/L)', fontsize=12)
ax.set_title('Average Gas Price by Canadian City (2020–2026)\n🔴 Most Expensive City', fontsize=14, fontweight='bold')
ax.set_xlim(0, city_avg.max() + 15)
plt.tight_layout()
plt.savefig(r'C:\Users\nadee\gas_project\data\cleaned\chart2_by_city.png', dpi=150)
plt.show()
print("✅ Chart 2 done!")

# ══════════════════════════════════════════════════════
# CHART 3 — Scatter plot (FIXED): WTI vs Gas price
#            each dot = one month
# ══════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(9, 6))

# Color dots by year so you can see the trend over time
years = df['date'].dt.year
cmap = plt.cm.RdYlGn
scatter = ax.scatter(df['wti_price_usd'], df['avg_canada_gas_price'],
                     c=years, cmap=cmap, s=80, alpha=0.85, edgecolors='white', linewidth=0.5)

# Add trend line
z = np.polyfit(df['wti_price_usd'], df['avg_canada_gas_price'], 1)
p = np.poly1d(z)
x_line = np.linspace(df['wti_price_usd'].min(), df['wti_price_usd'].max(), 100)
ax.plot(x_line, p(x_line), color='black', linestyle='--', linewidth=1.5, label='Trend line')

corr = df['wti_price_usd'].corr(df['avg_canada_gas_price'])
ax.set_title(f'WTI Crude Oil vs Canadian Gas Price\nCorrelation: r = {corr:.2f}', fontsize=14, fontweight='bold')
ax.set_xlabel('WTI Crude Oil Price (USD/barrel)', fontsize=12)
ax.set_ylabel('Avg Canadian Gas Price (¢/L)', fontsize=12)
ax.legend()

cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Year', fontsize=10)
plt.tight_layout()
plt.savefig(r'C:\Users\nadee\gas_project\data\cleaned\chart3_scatter_fixed.png', dpi=150)
plt.show()
print("✅ Chart 3 done!")

# ══════════════════════════════════════════════════════
# CHART 4 — Heatmap: Gas price by city and year
# ══════════════════════════════════════════════════════
gas['year'] = gas['date'].dt.year
pivot = gas.pivot_table(values='price', index='city', columns='year', aggfunc='mean').round(1)

fig, ax = plt.subplots(figsize=(12, 7))
im = ax.imshow(pivot.values, cmap='RdYlGn_r', aspect='auto')

ax.set_xticks(range(len(pivot.columns)))
ax.set_xticklabels(pivot.columns, fontsize=11)
ax.set_yticks(range(len(pivot.index)))
ax.set_yticklabels(pivot.index, fontsize=10)

for i in range(len(pivot.index)):
    for j in range(len(pivot.columns)):
        val = pivot.values[i][j]
        if not np.isnan(val):
            ax.text(j, i, f'{val:.0f}', ha='center', va='center', fontsize=9, color='black', fontweight='bold')

plt.colorbar(im, ax=ax, label='Avg Gas Price (¢/L)')
ax.set_title('Gas Price Heatmap by City and Year (¢/L)\n🔴 Dark Red = Most Expensive', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(r'C:\Users\nadee\gas_project\data\cleaned\chart4_heatmap.png', dpi=150)
plt.show()
print("✅ Chart 4 done!")

# ══════════════════════════════════════════════════════
# CHART 5 — % Price change: Before vs After conflict
# ══════════════════════════════════════════════════════
before_ukraine = df[df['date'] < '2022-02-01']['avg_canada_gas_price'].mean()
after_ukraine  = df[(df['date'] >= '2022-02-01') & (df['date'] < '2023-01-01')]['avg_canada_gas_price'].mean()
before_iran    = df[df['date'] < '2026-02-01']['avg_canada_gas_price'].mean()
after_iran     = df[df['date'] >= '2026-02-01']['avg_canada_gas_price'].mean()

pct_ukraine = ((after_ukraine - before_ukraine) / before_ukraine) * 100
pct_iran    = ((after_iran - before_iran) / before_iran) * 100

events  = ['Russia-Ukraine War\n(Feb 2022)', 'US/Israel-Iran\n(Mar 2026)']
changes = [pct_ukraine, pct_iran]
colors  = ['#E63946' if c > 0 else '#2A9D8F' for c in changes]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(events, changes, color=colors, width=0.5, edgecolor='white')

for bar, val in zip(bars, changes):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
            f'+{val:.1f}%', ha='center', fontsize=13, fontweight='bold', color='#E63946')

ax.set_ylabel('% Change in Gas Price', fontsize=12)
ax.set_title('How Much Did Gas Prices Rise\nAfter Each Conflict?', fontsize=14, fontweight='bold')
ax.axhline(0, color='black', linewidth=0.8)
ax.set_ylim(0, max(changes) + 10)
plt.tight_layout()
plt.savefig(r'C:\Users\nadee\gas_project\data\cleaned\chart5_conflict_impact.png', dpi=150)
plt.show()
print("✅ Chart 5 done!")

# ══════════════════════════════════════════════════════
# CHART 6 — Rolling average: Smoothed gas price trend
# ══════════════════════════════════════════════════════
df_sorted = df.sort_values('date')
df_sorted['rolling_3mo'] = df_sorted['avg_canada_gas_price'].rolling(window=3).mean()

fig, ax = plt.subplots(figsize=(14, 5))
ax.plot(df_sorted['date'], df_sorted['avg_canada_gas_price'],
        color='lightcoral', linewidth=1.2, alpha=0.6, label='Monthly price')
ax.plot(df_sorted['date'], df_sorted['rolling_3mo'],
        color='#E63946', linewidth=2.5, label='3-Month Rolling Average')

for label, date in conflicts.items():
    ax.axvline(pd.Timestamp(date), color='gray', linestyle=':', linewidth=1.5)
    ax.text(pd.Timestamp(date), ax.get_ylim()[0] if ax.get_ylim()[0] > 0 else 100,
            label, fontsize=7.5, color='gray', rotation=90, va='bottom')

ax.set_title('Canadian Gas Price Trend with 3-Month Rolling Average', fontsize=14, fontweight='bold')
ax.set_xlabel('Date', fontsize=12)
ax.set_ylabel('Gas Price (¢/L)', fontsize=12)
ax.legend()
plt.tight_layout()
plt.savefig(r'C:\Users\nadee\gas_project\data\cleaned\chart6_rolling_avg.png', dpi=150)
plt.show()
print("✅ Chart 6 done!")

print("\n🎉 ALL 6 CHARTS DONE AND SAVED!")
corr = df['wti_price_usd'].corr(df['avg_canada_gas_price'])
print(f"📊 Final Correlation value: {corr:.2f}")
import pandas as pd
import numpy as np
import statsmodels.api as sm
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler

# 1. Load and Clean Real Risk Premium Data
df_rp = pd.read_csv('/content/REAL RISK PREMIUM.csv')
df_rp.columns = [c.strip() for c in df_rp.columns]

# Identify date and value columns
date_col_rp = 'observation_date' if 'observation_date' in df_rp.columns else df_rp.columns[0]
df_rp['Date'] = pd.to_datetime(df_rp[date_col_rp])
val_col_rp = df_rp.columns[1]
df_rp['Risk_Premium'] = pd.to_numeric(df_rp[val_col_rp], errors='coerce')

# Resample only the numeric Risk_Premium column to Monthly Start
df_rp_m = df_rp.set_index('Date')[['Risk_Premium']].resample('MS').mean().ffill().reset_index()

# 2. Merge into the aligned Master Analytical Database
df_quant = pd.merge(df_analy, df_rp_m[['Date', 'Risk_Premium']], on='Date', how='inner').dropna().reset_index(drop=True)

print("--- MASTER QUANT DATABASE ALIGNED WITH RISK PREMIUM ---")
print(f"Aligned Records: {len(df_quant)} months ({df_quant['Date'].min().strftime('%Y-%m-%d')} to {df_quant['Date'].max().strftime('%Y-%m-%d')})")
display(df_quant[['Date', 'SP500_Return', 'NASDAQ_Return', 'Inflation_YoY', 'Fed_Funds', 'Risk_Premium']].head())

# 3. Correlation Structure including Risk Premium
plt.figure(figsize=(8, 6))
quant_corr = df_quant[['SP500_Return', 'NASDAQ_Return', 'Inflation_YoY', 'Fed_Funds', 'Risk_Premium']].corr()
sns.heatmap(quant_corr, annot=True, cmap='mako', vmin=-1, vmax=1, fmt=".2f")
plt.title("Correlation Matrix: Macro & Risk Premium Vector")
plt.tight_layout()
plt.show()
# find results in datavisualisation.py

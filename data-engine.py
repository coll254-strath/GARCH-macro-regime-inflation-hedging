#/*Macroeconomic Regime Analysis & Tailored Allocation Strategy
##To address how rising inflation and interest rates impact stock market indices, we will:

##Identify periods where inflation is high or rising ( Inflation>3% ) and monetary policy is tightening ( Fed_Funds  increasing).
##Calculate index performances during these specific regimes.
##Design and backtest a structural Macro-Defensive Allocation Strategy.# */


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Classify Regimes
df_regime = df_quant.copy()
df_regime['Inflation_Rising'] = df_regime['Inflation_YoY'].diff() > 0
df_regime['Rates_Rising'] = df_regime['Fed_Funds'].diff() > 0
df_regime['Tightening_Regime'] = df_regime['Rates_Rising'] & (df_regime['Inflation_YoY'] > 3.0)

# 2. Analyze Returns inside vs outside the tightening regime
tightening_perf = df_regime.groupby('Tightening_Regime')[['SP500_Return', 'NASDAQ_Return']].agg(['mean', 'std', 'count'])
print("=== INDEX PERFORMANCE BY MACRO REGIME ===")
display(tightening_perf)

# 3. Design Strategy:
# If Tightening_Regime is True: Allocation goes defensive (100% Cash / T-Bills)
# Else: Allocate 100% to NASDAQ 100 (high growth during expansion/low-rate environments)

strat_returns = []
for idx, row in df_regime.iterrows():
    tbill_rate = (row['TBill_3M'] / 100.0) / 12.0 * 100 # monthly rate in %
    if row['Tightening_Regime']:
        # Defensive allocation
        strat_returns.append(tbill_rate)
    else:
        # High beta / expansion allocation
        strat_returns.append(row['NASDAQ_Return'])

df_regime['Macro_Strategy_Return'] = strat_returns

# Calculate Cumulative performance
df_regime['Cum_SP500'] = (1 + df_regime['SP500_Return']/100).cumprod()
df_regime['Cum_NASDAQ'] = (1 + df_regime['NASDAQ_Return']/100).cumprod()
df_regime['Cum_Macro_Strategy'] = (1 + df_regime['Macro_Strategy_Return']/100).cumprod()

# Plot Strategy vs Buy & Hold
plt.figure(figsize=(10, 6))
plt.plot(df_regime['Date'], df_regime['Cum_SP500'], label='Buy & Hold S&P 500', color='#1f77b4', linestyle='--')
plt.plot(df_regime['Date'], df_regime['Cum_NASDAQ'], label='Buy & Hold NASDAQ 100', color='#ff7f0e', linestyle=':')
plt.plot(df_regime['Date'], df_regime['Cum_Macro_Strategy'], label='Adaptive Macro Strategy', color='green', linewidth=2.5)
plt.title('Inflation-Rate Adaptive Strategy Performance')
plt.xlabel('Date')
plt.ylabel('Cumulative Performance (1.0 Base)')
plt.legend(loc='upper left')
plt.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.show()


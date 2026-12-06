import pandas as pd
import numpy as np

def run_adaptive_hedging_strategy(df, fed_funds_col="Fed_Funds", inflation_col="Inflation_YoY"):
    df_strat = df.copy()
    
    # Define Tightening Regime
    # Rates are rising relative to last month and inflation is above 3.0%
    rates_diff = df_strat[fed_funds_col].diff()
    df_strat['Tightening_Regime'] = (rates_diff > 0) & (df_strat[inflation_col] > 3.0)
    
    strat_returns = []
    for idx, row in df_strat.iterrows():
        if row['Tightening_Regime']:
            # Allocate to 0% benchmark or cash proxy (e.g. 0.05% monthly interest)
            strat_returns.append(0.05 * 100)
        else:
            # Allocate 100% to NASDAQ returns
            strat_returns.append(row['NASDAQ_Return'])
            
    df_strat['Macro_Strategy_Return'] = strat_returns
    return df_strat

def get_performance_metrics(returns, name="Strategy"):
    cum_returns = (1 + returns/100).cumprod()
    total_return = (cum_returns.iloc[-1] - 1) * 100
    ann_vol = (returns / 100).std() * np.sqrt(12) * 100
    peaks = cum_returns.cummax()
    drawdowns = (cum_returns - peaks) / peaks * 100
    max_dd = drawdowns.min()
    sharpe = (returns.mean() / returns.std()) * np.sqrt(12) if returns.std() != 0 else 0
    
    return {
        "Name": name,
        "Total Return (%)": round(total_return, 2),
        "Annualized Volatility (%)": round(ann_vol, 2),
        "Max Drawdown (%)": round(max_dd, 2),
        "Sharpe Ratio": round(sharpe, 3)
    }

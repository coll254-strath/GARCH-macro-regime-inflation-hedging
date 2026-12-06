import pandas as pd
import numpy as np
from statsmodels.tsa.stattools import adfuller
try:
    from arch import arch_model
except ImportError:
    import subprocess
    import sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "arch"])
    from arch import arch_model

def load_and_clean_data(sp500_path, nasdaq_path, cpi_path, gdp_path, risk_premium_path):
    # 1. S&P 500
    df_sp = pd.read_csv(sp500_path)
    df_sp.columns = [c.strip() for c in df_sp.columns]
    date_col = 'observation_date' if 'observation_date' in df_sp.columns else df_sp.columns[0]
    df_sp['Date'] = pd.to_datetime(df_sp[date_col])
    price_col = 'SP500' if 'SP500' in df_sp.columns else df_sp.columns[1]
    df_sp['SP500'] = pd.to_numeric(df_sp[price_col], errors='coerce').ffill()
    df_sp_m = df_sp.set_index('Date').resample('MS').last().reset_index()
    df_sp_m['Return'] = df_sp_m['SP500'].pct_change()

    # 2. NASDAQ 100
    df_ndx = pd.read_csv(nasdaq_path)
    df_ndx.columns = [c.strip() for c in df_ndx.columns]
    date_col_ndx = 'observation_date' if 'observation_date' in df_ndx.columns else df_ndx.columns[0]
    df_ndx['Date'] = pd.to_datetime(df_ndx[date_col_ndx])
    price_col_ndx = 'NASDAQ100' if 'NASDAQ100' in df_ndx.columns else df_ndx.columns[1]
    df_ndx['NASDAQ100'] = pd.to_numeric(df_ndx[price_col_ndx], errors='coerce').ffill()
    df_ndx_m = df_ndx.set_index('Date').resample('MS').last().reset_index()
    df_ndx_m['NASDAQ_Return'] = df_ndx_m['NASDAQ100'].pct_change() * 100

    # 3. US CPI
    df_cpi = pd.read_csv(cpi_path)
    df_cpi.columns = [c.strip() for c in df_cpi.columns]
    date_col_cpi = 'observation_date' if 'observation_date' in df_cpi.columns else df_cpi.columns[0]
    df_cpi['Date'] = pd.to_datetime(df_cpi[date_col_cpi])
    df_cpi_clean = pd.DataFrame({'Date': df_cpi['Date'], 'CPI': pd.to_numeric(df_cpi.iloc[:, 1], errors='coerce')}).dropna()
    df_cpi_m = df_cpi_clean.set_index('Date').resample('MS').mean().interpolate().reset_index()
    df_cpi_m['Inflation_YoY'] = df_cpi_m['CPI'].pct_change(12) * 100
    if df_cpi_m['Inflation_YoY'].isnull().all():
        df_cpi_m['Inflation_YoY'] = df_cpi_m['CPI']

    # 4. Real GDP
    df_gdp = pd.read_csv(gdp_path)
    df_gdp.columns = [c.strip() for c in df_gdp.columns]
    date_col_gdp = 'observation_date' if 'observation_date' in df_gdp.columns else df_gdp.columns[0]
    df_gdp['Date'] = pd.to_datetime(df_gdp[date_col_gdp])
    df_gdp_clean = pd.DataFrame({'Date': df_gdp['Date'], 'GDP': pd.to_numeric(df_gdp.iloc[:, 1], errors='coerce')}).dropna()
    df_gdp_m = df_gdp_clean.set_index('Date').resample('MS').ffill().reset_index()
    df_gdp_m['GDP_YoY'] = df_gdp_m['GDP'].pct_change(12) * 100
    if df_gdp_m['GDP_YoY'].isnull().all():
        df_gdp_m['GDP_YoY'] = df_gdp_m['GDP']

    # 5. Real Risk Premium
    df_rp = pd.read_csv(risk_premium_path)
    df_rp.columns = [c.strip() for c in df_rp.columns]
    date_col_rp = 'observation_date' if 'observation_date' in df_rp.columns else df_rp.columns[0]
    df_rp['Date'] = pd.to_datetime(df_rp[date_col_rp])
    df_rp_m = df_rp.set_index('Date')[[df_rp.columns[1]]].resample('MS').mean().ffill().reset_index()
    df_rp_m.rename(columns={df_rp_m.columns[1]: 'Risk_Premium'}, inplace=True)

    # Merge master analytical timeline
    df_merged = pd.merge(df_sp_m, df_ndx_m[['Date', 'NASDAQ100', 'NASDAQ_Return']], on='Date', how='inner')
    df_merged = pd.merge(df_merged, df_cpi_m[['Date', 'Inflation_YoY']], on='Date', how='inner')
    df_merged = pd.merge(df_merged, df_gdp_m[['Date', 'GDP_YoY']], on='Date', how='inner')
    df_merged = pd.merge(df_merged, df_rp_m[['Date', 'Risk_Premium']], on='Date', how='inner')
    df_merged = df_merged.sort_values('Date').dropna().reset_index(drop=True)

    # Calculate GARCH Volatility
    returns_series = df_merged['Return'].values * 100
    garch_vol = np.zeros(len(returns_series))
    initial_window = min(120, len(returns_series) // 2) if len(returns_series) > 10 else 1
    for t in range(initial_window, len(returns_series)):
        sub_returns = returns_series[:t]
        try:
            garch_spec = arch_model(sub_returns, vol="Garch", p=1, q=1, dist="normal")
            res = garch_spec.fit(update_freq=0, disp="off")
            forecasts = res.forecast(horizon=1)
            garch_vol[t] = np.sqrt(forecasts.variance.values[-1, 0]) / 100.0
        except Exception:
            garch_vol[t] = np.std(sub_returns) / 100.0
    df_merged['GARCH_Vol'] = garch_vol
    df_merged.iloc[:initial_window, df_merged.columns.get_loc('GARCH_Vol')] = df_merged['GARCH_Vol'].iloc[initial_window]

    # Generate lags to prevent Lookahead Bias
    df_merged['Lag_Return'] = df_merged['Return'].shift(1)
    df_merged['Lag_CPI'] = df_merged['Inflation_YoY'].shift(1)
    df_merged['Lag_GDP'] = df_merged['GDP_YoY'].shift(1)
    df_merged['Lag_Vol'] = df_merged['GARCH_Vol'].shift(1)
    return df_merged.dropna().reset_index(drop=True)

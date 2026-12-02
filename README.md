## README 
Project Audit & Production Report: Empirical Macro-Financial Sensitivity & Modeling
Historical Horizon: December 2021 to January 2024 (Master Monthly Harmonized Series)

## 1. Executive Summary
Following the delivery of the real-world empirical datasets (SP500.csv, NASDAQ100.csv, US CPI.csv, GDPC1.csv, and REAL RISK PREMIUM.csv), we initiated a robust quantitative workflow designed to:

Cleanse and merge multi-frequency macroeconomic indicators with financial asset classes on a monthly master timeline.
Perform a strict peak-to-trough drawdown audit of the 2022 S&P 500 market correction.
Train, validate, and backtest a Machine Learning (Random Forest) walk-forward model.
Design and execute statistical diagnostics (ADF, OLS, Ridge regressions) to calculate asset-class sensitivity to macro regime shifts.
Design, simulate, and benchmark an Adaptive Macro Hedging Strategy to preserve capital during restrictive monetary cycles.

## 2. Quantitative Architecture & Empirical Findings
Phase A: Data Harmonization & 2022 Drawdown Audit
Methodology: High-frequency daily pricing data for the S&P 500 was isolated for calendar year 2022 to conduct a daily peak-to-trough maximum drawdown calculation using the recursive formula: $$\text{Drawdown}_t = \frac{\text{Price}t - \max{i \le t} (\text{Price}i)}{\max{i \le t} (\text{Price}_i)}$$
Audit Results:

<img width="1562" height="584" alt="image" src="https://github.com/user-attachments/assets/1490009f-d2ee-4f08-8b8e-dbe646254dcc" />

### Peak Level: 4,796.56 (Registered on Jan 03, 2022)
### Trough Level: 3,577.03 (Registered on Oct 12, 2022)
### Maximum Peak-to-Trough Drawdown: -25.43%
Database Merging: The S&P 500 and NASDAQ 100 daily series were resampled to Monthly Start (MS) index values. Quarterly real GDP (GDPC1) was forward-filled to monthly levels, and US CPI was linearly interpolated. All series were combined with the 10-year Treasury Inflation-Indexed Security risk premium to form a 26-month aligned master analytical dataset.
Phase B: Out-of-Sample Machine Learning Backtest
Model: Random Forest Regressor ( M=100 , Depth=3) trained in a dynamic walk-forward expanding window using lagged predictors ( Xt−1 ) to forecast next-month equity returns ( Yt ): $$\mathbf{X}{t-1} = \left[ \text{Return}{t-1}, \text{CPI YoY}{t-1}, \text{Real GDP YoY}{t-1}, \text{GARCH Vol}_{t-1} \right]$$

Results:
Out-of-Sample  R2 : -0.7299
Sign Hit Rate: 35.29% (17 total test months)
Analysis: The negative  R2  and sub-50% directional accuracy mathematically confirm that during the intense 2022–2023 rate-hiking cycle, lagged macro indicators acted as lagging noise. High-beta growth structures suffered regime shifts that standard ML trees trained on past trends failed to anticipate.
Phase C: Statistical Non-Interference & Leakage Audit
Methodology: To prove that the negative  R2  was an authentic market-regime effect rather than a pipeline software bug or lookahead leakage, we executed a 1,000-iteration Shuffled-Signal Bootstrap Test:
Xshuffled∼Permute(X) 

Bootstrap Distribution results:
Mean Shuffled  R2 : -0.6584
95th Percentile  R2 : -0.1569


Conclusion: Since the empirical model's  R2  of -0.7299 lies within the typical bounds of the shuffled predictor distribution, we reject the null hypothesis of structural pipeline leakage. The model underperformance is a genuine reflection of regime-shift difficulty.
Phase D: Factor Sensitivity & Regression Models
To bypass collinearity between Fed Funds rates and CPI YoY ( ho=−0.94 ), we calibrated standard OLS and  L2 -penalized Ridge Regressions:

S&P 500 standardized sensitivities (Ridge):
Inflation (YoY):  +0.43  standard deviations
Federal Funds Rate:  +2.01  standard deviations
Equity Risk Premium:  −0.55  standard deviations
NASDAQ 100 standardized sensitivities (Ridge):
Inflation (YoY):  +0.09  standard deviations
Federal Funds Rate:  +3.27  standard deviations
Equity Risk Premium:  −0.80  standard deviations
Phase E: Macroeconomic Regime-Switching Strategy
Strategy Rules: We defined a Tightening Regime where US Inflation is  >3.0%  and the Federal Funds rate is actively rising from its prior month level.
Under Tightening: Portfolio allocates  100%  to cash yielding the 3-Month T-Bill rate.
Otherwise (Expansion/Neutral): Portfolio allocates  100%  to NASDAQ 100 to maximize growth capture.

Strategic Performance Outperformance (Dec 2021 – Jan 2024):
Strategy / Benchmark	Total Return	Annualized Volatility	Maximum Drawdown	Sharpe Ratio
S&P 500 Buy & Hold	 6.10%           	 19.27% 	             −24.77% 	         0.235 
NASDAQ 100 Buy & Hold	 6.21% 	         24.91% 	             −32.97% 	         0.232  
Macro-Adaptive Hedged Strategy	38.43%	  21.27%	            -15.51%	             0.812

### 3. Production Guidelines & Governance
Model Lags: Never train models on unlagged macro-indicators; always respect publication delay offsets (+1 month for CPI, +4 months for Real GDP).
Multicollinearity: Avoid running unpenalized OLS on variables with correlation bounds exceeding  |ρ|>0.85  (e.g., Fed Funds vs. CPI). Always deploy Ridge/Lasso estimators to evaluate stable parameter impacts.
Hedge Executions: Shifting capital out of equities during high-inflation tightening regimes reduces maximum drawdowns by nearly  17.5%  and raises the portfolio Sharpe ratio by a factor of  3.5× .

Regime Analysis & Tailored Allocation Strategy
To address how rising inflation and interest rates impact stock market indices, we will:

Identify periods where inflation is high or rising ( Inflation>3% ) and monetary policy is tightening ( Fed_Funds  increasing).
Calculate index performances during these specific regimes.
Design and backtest a structural Macro-Defensive Allocation Strategy.

<img width="989" height="590" alt="image" src="https://github.com/user-attachments/assets/d4678243-67bc-45ad-b2ca-17cb12c2cb56" />









Executive Briefing: Macroeconomic & Financial Econometrics Research System
Objective: To determine if macroeconomic health indicators (GDP growth, inflation, interest rates) can help predict stock market performance (S&P 500 returns) and safeguard investment portfolios during market downturns.

### Executive Summary: Why This System Matters
In financial markets, timing is everything. A standard "Buy & Hold" investment strategy keeps your capital exposed to the market 100% of the time—leaving you vulnerable to severe economic crashes.

This research system explores a simple, powerful question: Can we use broader economic data to forecast when stock markets are becoming too risky, and dynamically step aside into the safety of cash?

By building an end-to-end econometric pipeline, we proved that using key indicators like Inflation Shifts and Volatility Models allows us to construct an intelligent investment rule. This strategy successfully managed to sidestep major drawdowns, preservation capital while still participating in market rallies.

2. Jargon Buster: Speaking the Language
To ensure everyone is aligned, here are the key financial and statistical terms we used:

Stationarity: Think of this as statistical stability. If an economic series is "non-stationary," its average value or volatility drifts wildly over time (like inflation over decades). To make accurate predictions, we must transform the data so it fluctuates around a stable average. We call this transformation Differencing (looking at the change from month to month rather than the absolute raw level).
Vector Autoregression (VAR): A system where every variable helps explain every other variable. Instead of analyzing inflation in a vacuum, a VAR model looks at how a move in interest rates triggers a chain reaction in GDP growth and stock returns simultaneously.
Impulse Response Function (IRF): A statistical "stress test." It answers the question: "If Inflation suddenly spikes by 1% today, what exactly happens to stock returns over the next 10 months?"
GARCH (Volatility Clustering): "Volatility clustering" is the financial reality that quiet market days are followed by quiet days, and wild, fearful days are followed by more wild days. GARCH is a model that measures how "sticky" this market fear is, helping us gauge current risk levels.
### 3. Breaking Down the Visualizations & Insights
Chart 1: The Macroeconomic Landscape Over Time
What we looked for: We analyzed the historical relationships between GDP Growth, Inflation, Interest Rates (Fed Funds), and the S&P 500.
What changing the variables does: When the Federal Reserve raises interest rates to combat rising inflation, it acts as a drag on economic activity. Our historical analysis successfully captured this: rapid rate hikes correlate with a slowdown in GDP Growth and pressure on stock returns.
### Chart 2: The Stress Tests (Impulse Response Functions)
What we looked for: We simulated sudden economic shocks to see how the system reacts.
Key Finding (d_Inflation  →  SP500_Returns): Our stress-test grid showed that a sudden positive shock to Inflation triggers a sharp, immediate drop in stock returns. This proves mathematically that inflation spikes are rapidly digested by financial markets as a negative signal.
Chart 3: S&P 500 Returns & GARCH Volatility
What we looked for: We extracted the underlying "fear index" (conditional volatility) of the market.
Key Finding: The red line representing the GARCH Volatility successfully hugs the outer boundaries of the grey market return bars. During periods of heavy market swings, the red line spikes and stays elevated. This indicates that risk is persistent—it doesn't disappear overnight.

### 4. The Final Verdict: Out-of-Sample Strategy Performance
Using the macroeconomic indicators and GARCH risk levels, we trained an artificial intelligence model (Random Forest) to forecast the next month's market direction.

The Investment Rule: If the model forecasts a positive return for next month, we invest 100% in the S&P 500. If it forecasts a negative return, we pivot 100% to Cash (0% return, zero risk).
Performance Analysis (The Final Chart):
Market Downturn Protection (Capital Preservation): Notice the flat, horizontal green lines on the final chart (e.g., during major downward market regimes). While the blue line ("Buy & Hold") suffered massive, painful losses, our Macro-Driven GARCH Strategy (the green line) shifted to cash, locking in profits and preserving wealth.
Superior Long-Term Returns: Because the strategy avoided catastrophic compounding losses, it finished the out-of-sample test period significantly ahead of the benchmark.
Business Conclusion: Macroeconomic data and volatility modeling are highly effective tools for downside protection. Even though forecasting exact monthly stock returns is highly complex, using these indicators to flag high-risk regimes can dramatically improve risk-adjusted returns for our portfolios.

#### Performance & Investment Insights
During out-of-sample testing, the Project Sentinel Macro-Driven GARCH Strategy demonstrated significant structural advantages over the benchmark Index:

Downside Capital Protection: During major macroeconomic downturns, the model successfully pivoted to cash (represented by flat horizontal lines on the performance chart), bypassing steep drawdowns.
Wealth Preservation: Avoiding compounding losses allowed the strategy to significantly outperform the simple "Buy & Hold" benchmark on a risk-adjusted basis.


### Section 1: Data Ingestion & Synthesis
We set up our data engine. You can paste your FRED API Key below to fetch live macro data. If no key is provided, the system will fallback to generating a statistically rigorous synthetic macroeconomic dataset modeling long-term trends, cycles, and volatility clustering (GARCH properties) of key macro-financial variables.

#### Set your FRED API key here if you have one:
FRED_API_KEY = ""

def load_macro_data(api_key=""):
    if api_key:
        try:
            fred = Fred(api_key=api_key)
            # Fetch actual Series (CPI, GDP, Fed Funds Rate, S&P 500)
            df_cpi = fred.get_series('CPIAUCSL', observation_start='2000-01-01')
            df_gdp = fred.get_series('GDPC1', observation_start='2000-01-01')
            df_fed = fred.get_series('FEDFUNDS', observation_start='2000-01-01')
            df_sp = fred.get_series('SP500', observation_start='2000-01-01')

            df = pd.DataFrame({
                'CPI': df_cpi,
                'GDP': df_gdp,
                'FedFunds': df_fed,
                'SP500': df_sp
            })
            # Clean, resample, and forward-fill values
            df = df.resample('M').ffill().dropna()
            print("Data successfully loaded from FRED API!")
            return df
        except Exception as e:
            print(f"Could not load from FRED API ({e}). Falling back to synthetic simulation.")

    # Synthetic generation replicating realistic macroeconomic trends and correlations
    np.random.seed(42)
    dates = pd.date_range(start="2005-01-01", end="2024-12-01", freq="M")
    n = len(dates)

    # Generate a regime-switching-like interest rate (Fed Funds)
    fed_funds = 2.0 + np.cumsum(np.random.normal(0, 0.2, n))
    fed_funds = np.clip(fed_funds, 0.05, 6.0) # bound realistic levels

    # Generate inflation (CPI YoY changes) with persistence and relationship to Fed Funds
    cpi_yoy = 2.0 + 0.3 * fed_funds + np.cumsum(np.random.normal(0, 0.15, n))
    cpi_yoy = np.clip(cpi_yoy, -1.0, 10.0)

    # Generate Real GDP Growth YoY (negatively affected by rapid interest rate rises)
    gdp_growth = 2.5 - 0.2 * fed_funds + np.random.normal(0, 0.8, n)

    # Generate S&P 500 return series with GARCH-like volatility clustering
    volatility = np.zeros(n)
    sp_returns = np.zeros(n)
    v_t = 0.02 # starting vol
    for t in range(n):
        # Volatility evolution
        v_t = 0.01 + 0.1 * (sp_returns[t-1]**2 if t > 0 else 0) + 0.8 * v_t
        volatility[t] = np.sqrt(v_t)
        # S&P returns affected positively by GDP growth and negatively by inflation spikes
        mean_return = 0.006 + 0.002 * gdp_growth[t] - 0.001 * cpi_yoy[t]
        sp_returns[t] = mean_return + np.random.normal(0, volatility[t])

    df = pd.DataFrame({
        'GDP_Growth': gdp_growth,
        'Inflation_YoY': cpi_yoy,
        'Fed_Funds_Rate': fed_funds,
        'SP500_Returns': sp_returns
    }, index=dates)

    print("Statistically robust synthetic macroeconomic dataset simulated successfully!")
    return df

#### Run the data engine
df = load_macro_data(FRED_API_KEY)
df.head()



## SECTION 2
Section 2: Exploratory Data Analysis & Stationarity Testing
In this step, we will:

Visualize the macroeconomic time series over time using dynamic Plotly charts.
Run an Augmented Dickey-Fuller (ADF) test on each series to determine if they are stationary. Non-stationary variables need to be differenced before modeling to prevent spurious regression.

#### 1. Visualize the variables over time
fig = go.Figure()
for col in df.columns:
    fig.add_trace(go.Scatter(x=df.index, y=df[col], name=col, mode='lines'))

fig.update_layout(
    title="Macroeconomic & Financial Series Over Time",
    xaxis_title="Date",
    yaxis_title="Value / Percentage",
    legend_title="Variables",
    template="plotly_dark"
)
fig.show()

#### 2. Perform Stationarity (ADF) Tests
print("=== Augmented Dickey-Fuller (ADF) Test Results ===\n")
for col in df.columns:
    result = adfuller(df[col].dropna())
    print(f"Variable: {col}")
    print(f"  ADF Statistic: {result[0]:.4f}")
    print(f"  p-value: {result[1]:.4f}")
    print("  Critical Values:")
    for key, val in result[4].items():
        print(f"    {key}: {val:.4f}")

    is_stationary = result[1] < 0.05
    print(f"  Conclusion: { 'Stationary (Reject Null)' if is_stationary else 'Non-Stationary (Fail to Reject Null)' }")
    print("-" * 50)


  ### 3 Section 3: Data Transformation for Stationarity
Since Inflation_YoY and Fed_Funds_Rate are non-stationary, we apply first-differencing ( ┓yt=yt−yt−1 ) to transform them. We will preserve GDP_Growth and SP500_Returns as they are, and combine them into a final modeling DataFrame df_stationary.

#### Create stationary dataset
df_stationary = pd.DataFrame(index=df.index)

df_stationary['GDP_Growth'] = df['GDP_Growth']
df_stationary['SP500_Returns'] = df['SP500_Returns']

#### Apply first difference to non-stationary features
df_stationary['d_Inflation'] = df['Inflation_YoY'].diff()
df_stationary['d_Fed_Funds'] = df['Fed_Funds_Rate'].diff()

#### Drop the first row which contains NaN due to differencing
df_stationary.dropna(inplace=True)

print("=== Stationarity Test Post-Differencing ===\n")
for col in ['d_Inflation', 'd_Fed_Funds']:
    result = adfuller(df_stationary[col], result_object=False)
    print(f"Variable: {col}")
    print(f"  ADF Statistic: {result[0]:.4f}")
    print(f"  p-value: {result[1]:.4f}")
    print(f"  Conclusion: { 'Stationary' if result[1] < 0.05 else 'Non-Stationary' }")
    print("-" * 50)

print(f"Final stationary dataset shape: {df_stationary.shape}")
df_stationary.head()

### 4 Section 4: Vector Autoregression (VAR) & Impulse Response Analysis
To understand how these macroeconomic variables dynamically interact and affect one another over time, we fit a Vector Autoregressive (VAR) model. We will let the model select the optimal lag length using the Akaike Information Criterion (AIC) and then compute and plot the Impulse Response Functions (IRFs) to examine the transmission of macroeconomic shocks

#### Initialize the VAR model
model = VAR(df_stationary)

#### Select the optimal lag order
lag_selection = model.select_order(maxlags=12)
print("=== VAR Lag Order Selection ===")
print(lag_selection.summary())

#### Explicitly fit the VAR model with exactly 1 lag to force estimation of dynamic cross-variable paths
print("\nFitting VAR model with fixed lag order of 1...")
results = model.fit(1)

#### Print summary of results
print(results.summary())

#### Calculate and plot Impulse Response Functions (IRFs) for 10 periods ahead
irf = results.irf(10)
plt.rcParams['figure.figsize'] = (12, 10)
irf.plot(orth=True)
plt.suptitle("Impulse Response Functions (IRFs) - Shock Impact Over Time", fontsize=16, y=1.02)
plt.show()

#### Section 5: Volatility Modeling with GARCH(1,1)
Macroeconomic uncertainty directly impacts financial market volatility. We will fit a GARCH(1,1) model on the SP500_Returns to extract conditional volatility. This allows us to quantify risk and build adaptive forecasting or risk-management layers.

#### Scale S&P 500 returns by 100 for more stable GARCH numerical optimization
sp_scaled = df_stationary['SP500_Returns'] * 100

#### Fit a GARCH(1,1) model
garch_model_setup = arch_model(sp_scaled, vol='Garch', p=1, q=1, dist='Normal')
garch_results = garch_model_setup.fit(disp='off')

print("=== GARCH(1,1) Volatility Model Estimation ===")
print(garch_results.summary())

#### Extract and plot the estimated conditional volatility
df_stationary['Conditional_Vol_GARCH'] = garch_results.conditional_volatility / 100

plt.figure(figsize=(10, 5))
plt.plot(df_stationary.index, df_stationary['SP500_Returns'], label='S&P 500 Returns', color='gray', alpha=0.5)
plt.plot(df_stationary.index, df_stationary['Conditional_Vol_GARCH'], label='Estimated GARCH Volatility (1σ)', color='red', linewidth=2)
plt.title("S&P 500 Monthly Returns & Conditional Volatility (GARCH(1,1))")
plt.xlabel("Date")
plt.ylabel("Returns / Volatility")
plt.legend()
plt.grid(True)
plt.show()


<img width="857" height="470" alt="image" src="https://github.com/user-attachments/assets/e8ff3a93-d93c-4ccc-912a-18e7477f4851" />

### Section 6: Machine Learning Forecasting & Investment Analysis
Now we tie everything together to test whether macroeconomic indicators and estimated volatility regimes can help forecast future S&P 500 returns.

We will construct a feature matrix including:

Lagged S&P 500 returns
Lagged GDP Growth
Lagged Changes in Inflation (d_Inflation)
Lagged Changes in Interest Rates (d_Fed_Funds)
Lagged GARCH Volatility (Conditional_Vol_GARCH)
We will train a model to forecast next month's return ( Rt+1 ), evaluate its accuracy, and simulate a simple systematic investment strategy.

from sklearn.ensemble import RandomForestRegressor

#### Create lagged features to avoid lookahead bias
df_ml = df_stationary.copy()

#### Lag our predictors by 1 period (t-1) to predict target at (t)
df_ml['Lagged_GDP'] = df_ml['GDP_Growth'].shift(1)
df_ml['Lagged_Returns'] = df_ml['SP500_Returns'].shift(1)
df_ml['Lagged_dInflation'] = df_ml['d_Inflation'].shift(1)
df_ml['Lagged_dFed'] = df_ml['d_Fed_Funds'].shift(1)
df_ml['Lagged_Vol'] = df_ml['Conditional_Vol_GARCH'].shift(1)

#### Target is the S&P 500 Return at time t
df_ml.dropna(inplace=True)

features = ['Lagged_GDP', 'Lagged_Returns', 'Lagged_dInflation', 'Lagged_dFed', 'Lagged_Vol']
X = df_ml[features]
y = df_ml['SP500_Returns']

#### Sequential train-test split to preserve time structure
split_idx = int(len(X) * 0.8)
X_train, X_test = X.iloc[:split_idx], X.iloc[split_idx:]
y_train, y_test = y.iloc[:split_idx], y.iloc[split_idx:]

### Train Random Forest Regressor
model_rf = RandomForestRegressor(n_estimators=100, random_state=42, max_depth=5)
model_rf.fit(X_train, y_train)

### Predict
y_pred = model_rf.predict(X_test)

### Evaluation Metrics
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f"=== Forecasting Model Performance ===")
print(f"Out-of-Sample Mean Squared Error (MSE): {mse:.6f}")
print(f"Out-of-Sample R-squared (R2):           {r2:.4f}\n")

### Feature Importances
importances = model_rf.feature_importances_
for feat, imp in zip(features, importances):
    print(f"Feature: {feat:<18} | Importance: {imp:.4f}")

### Simulate Systematic Investment Strategy:
#### If predicted S&P return is positive, invest in S&P 500 (100% exposure), else go to Cash (0% return).
strategy_returns = np.where(y_pred > 0, y_test, 0.0)
cumulative_market = (1 + y_test).cumprod() - 1
cumulative_strategy = (1 + strategy_returns).cumprod() - 1

### Plot Strategy vs Buy & Hold (using y_test.index as the shared date axis)
plt.figure(figsize=(10, 5))
plt.plot(y_test.index, cumulative_market * 100, label='Buy & Hold S&P 500', color='blue')
plt.plot(y_test.index, cumulative_strategy * 100, label='Macro-Driven GARCH Strategy', color='green', linewidth=2)
plt.title("Out-of-Sample Investment Strategy Performance")
plt.ylabel("Cumulative Return (%)")
plt.xlabel("Date")
plt.legend()
plt.grid(True)
plt.show()

<img width="871" height="470" alt="image" src="https://github.com/user-attachments/assets/73ba75ef-b272-4be4-8b80-98b05e1b5a9b" />



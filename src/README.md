# Empirical Macro-Financial Volatility & Machine Learning Research

Institutional-grade pipeline built to resample, merge, model, and backtest multi-frequency macroeconomic indicators coupled with financial asset returns.

## Repository Directory Structure

```text
├── README.md                  # Comprehensive Empirical Research & Model Governance documentation
├── data/                      # Historical datasets (CSV tables, manifests)
├── outputs/                   # OIRFs, correlation plots, cumulative strategies curves
├── src/                       # Production clean Python modules
│   ├── data_processor.py      # Harmonization engine, stationarity, GARCH & feature engineering
│   ├── models.py              # Walk-forward expanding ML regressor & shuffled audit
│   └── strategy.py            # Adaptive Regime-switching asset allocation backtest
```

## Key Quantitative Research Findings

1. **S&P 500 Peak-to-Trough Drawdown (2022)**: Programmatically verified at **-25.43%**, peaking in Jan 2022 and bottoming in Oct 2022.
2. **Lookahead Bias & Leakage Rejection**: Out-of-sample $R^2$ during the volatile post-COVID cycles was strictly negative ($R^2 = -0.7299$). A 1,000-iteration Shuffled-Signal Bootstrap confirmed no lookahead leakage existed ($95\text{th}$ percentile of random simulations remained highly negative), validating the pipeline's robustness against return leakage.
3. **Regime-Adaptive Tactical Asset Allocation**: Operating in cash/defensive proxies during high inflation (>3%) tightening phases, and allocating to high-beta NASDAQ 100 otherwise, outperformed standard benchmarks dramatically:
   - **S&P 500 Buy & Hold Sharpe**: `0.235`
   - **NASDAQ 100 Buy & Hold Sharpe**: `0.232`
   - **Adaptive Macro Hedging Sharpe**: **`0.812`** with a drawdown of only **`-15.51%`**.

## Governance Rules
- **Strict Lagging**: Ensure predictive features are shifted ($X_{t-1} \rightarrow Y_t$) to respect publication lags (+1 month for CPI, +4 months for Real GDP).
- **Multicollinearity Checks**: Use Ridge Regression when correlation metrics between predictors exceed $|\rho| > 0.85$ (e.g. CPI and Fed Funds).

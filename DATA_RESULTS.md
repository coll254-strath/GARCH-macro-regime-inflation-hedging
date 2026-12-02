# Multivariate Model Analysis: S&P 500 and NASDAQ 100 Returns

## 1. Multivariate Regression: S&P 500 Returns

### Model Summary

| Metric | Value |
|:---|---:|
| Dependent Variable | SP500_Return |
| R-squared | 0.091 |
| Adjusted R-squared | -0.033 |
| F-statistic | 0.7361 |
| Prob (F-statistic) | 0.542 |
| No. Observations | 26 |
| Df Residuals | 22 |
| Df Model | 3 |
| Log-Likelihood | -79.755 |
| AIC | 167.5 |
| BIC | 172.5 |
| Covariance Type | nonrobust |
| Date | Tue, 01 Dec 2026 |
| Time | 18:27:22 |

### Regression Coefficients

| Variable | Coefficient | Std. Error | t-statistic | P-value | 95% CI Lower | 95% CI Upper |
|:---|---:|---:|---:|---:|---:|---:|
| Constant | 1.3437 | 20.305 | 0.066 | 0.948 | -40.766 | 43.454 |
| Inflation_YoY | 0.0359 | 0.100 | 0.360 | 0.722 | -0.171 | 0.242 |
| Fed_Funds | 1.5037 | 1.800 | 0.835 | 0.413 | -2.230 | 5.238 |
| Risk_Premium | -4.3870 | 13.529 | -0.324 | 0.749 | -32.445 | 23.671 |

### Residual Diagnostics

| Diagnostic | Value |
|:---|---:|
| Omnibus | 2.443 |
| Prob (Omnibus) | 0.295 |
| Jarque-Bera (JB) | 1.364 |
| Prob (JB) | 0.506 |
| Skew | 0.236 |
| Kurtosis | 1.982 |
| Durbin-Watson | 2.639 |
| Condition Number | 888 |

**Notes:**
- Standard errors assume that the covariance matrix of the errors is correctly specified.

---

## 2. Multivariate Regression: NASDAQ 100 Returns

### Model Summary

| Metric | Value |
|:---|---:|
| Dependent Variable | NASDAQ_Return |
| R-squared | 0.198 |
| Adjusted R-squared | 0.089 |
| F-statistic | 1.813 |
| Prob (F-statistic) | 0.174 |
| No. Observations | 26 |
| Df Residuals | 22 |
| Df Model | 3 |
| Log-Likelihood | -84.799 |
| AIC | 177.6 |
| BIC | 182.6 |
| Covariance Type | nonrobust |
| Date | Tue, 01 Dec 2026 |
| Time | 18:27:22 |

### Regression Coefficients

| Variable | Coefficient | Std. Error | t-statistic | P-value | 95% CI Lower | 95% CI Upper |
|:---|---:|---:|---:|---:|---:|---:|
| Constant | 1.5497 | 24.653 | 0.063 | 0.950 | -49.576 | 52.676 |
| Inflation_YoY | 0.0353 | 0.121 | 0.292 | 0.773 | -0.215 | 0.286 |
| Fed_Funds | 2.3285 | 2.186 | 1.065 | 0.298 | -2.205 | 6.862 |
| Risk_Premium | -6.6981 | 16.426 | -0.408 | 0.687 | -40.763 | 27.367 |

### Residual Diagnostics

| Diagnostic | Value |
|:---|---:|
| Omnibus | 1.081 |
| Prob (Omnibus) | 0.582 |
| Jarque-Bera (JB) | 0.963 |
| Prob (JB) | 0.618 |
| Skew | 0.267 |
| Kurtosis | 2.222 |
| Durbin-Watson | 2.761 |
| Condition Number | 888 |

**Notes:**
- Standard errors assume that the covariance matrix of the errors is correctly specified.

---

## 3. Standardized Sensitivities: Ridge Regression

The following table compares the standardized impact of macroeconomic and financial variables on S&P 500 and NASDAQ 100 returns.

| Factor | S&P 500 Standardized Impact | NASDAQ 100 Standardized Impact |
|:---|---:|---:|
| Inflation_YoY | 0.431142 | 0.092039 |
| Fed_Funds | 2.010197 | 3.271488 |
| Risk_Premium | -0.546350 | -0.802351 |

---

## 4. Regression Model Comparison

| Statistical Metric | S&P 500 | NASDAQ 100 |
|:---|---:|---:|
| R-squared | 0.091 | 0.198 |
| Adjusted R-squared | -0.033 | 0.089 |
| F-statistic | 0.7361 | 1.813 |
| Prob (F-statistic) | 0.542 | 0.174 |
| Observations | 26 | 26 |
| AIC | 167.5 | 177.6 |
| BIC | 172.5 | 182.6 |
| Durbin-Watson | 2.639 | 2.761 |
| Condition Number | 888 | 888 |

**Interpretation note:** Neither OLS model is statistically significant at the conventional 5% significance level. The standardized ridge coefficients represent relative sensitivities and should not be interpreted as statistically significant effects or causal relationships.

---

## 5. Supporting Visualization

![Regression and standardized sensitivity visualization](https://github.com/user-attachments/assets/3b0135fb-a7c5-423b-bc63-2e17d0f99070)
Correlation matrix for the risk premium sensitivity model:<img width="766" height="590" alt="image" src="https://github.com/user-attachments/assets/798ef77e-d8d0-4ce8-818c-c6eef1194f93" />

<img width="766" height="590" alt="image" src="https://github.com/user-attachments/assets/9824bc94-2958-4242-b402-5ed78193c157" />

=================== MULTIVARIATE MODEL: S&P 500 RETURNS ===================
                            OLS Regression Results                            
==============================================================================
Dep. Variable:           SP500_Return   R-squared:                       0.091
Model:                            OLS   Adj. R-squared:                 -0.033
Method:                 Least Squares   F-statistic:                    0.7361
Date:                Tue, 01 Dec 2026   Prob (F-statistic):              0.542
Time:                        18:27:22   Log-Likelihood:                -79.755
No. Observations:                  26   AIC:                             167.5
Df Residuals:                      22   BIC:                             172.5
Df Model:                           3                                         
Covariance Type:            nonrobust                                         
=================================================================================
                    coef    std err          t      P>|t|      [0.025      0.975]
---------------------------------------------------------------------------------
const             1.3437     20.305      0.066      0.948     -40.766      43.454
Inflation_YoY     0.0359      0.100      0.360      0.722      -0.171       0.242
Fed_Funds         1.5037      1.800      0.835      0.413      -2.230       5.238
Risk_Premium     -4.3870     13.529     -0.324      0.749     -32.445      23.671
==============================================================================
Omnibus:                        2.443   Durbin-Watson:                   2.639
Prob(Omnibus):                  0.295   Jarque-Bera (JB):                1.364
Skew:                           0.236   Prob(JB):                        0.506
Kurtosis:                       1.982   Cond. No.                         888.
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.

=================== MULTIVARIATE MODEL: NASDAQ 100 RETURNS ===================
                            OLS Regression Results                            
==============================================================================
Dep. Variable:          NASDAQ_Return   R-squared:                       0.198
Model:                            OLS   Adj. R-squared:                  0.089
Method:                 Least Squares   F-statistic:                     1.813
Date:                Tue, 01 Dec 2026   Prob (F-statistic):              0.174
Time:                        18:27:22   Log-Likelihood:                -84.799
No. Observations:                  26   AIC:                             177.6
Df Residuals:                      22   BIC:                             182.6
Df Model:                           3                                         
Covariance Type:            nonrobust                                         
=================================================================================
                    coef    std err          t      P>|t|      [0.025      0.975]
---------------------------------------------------------------------------------
const             1.5497     24.653      0.063      0.950     -49.576      52.676
Inflation_YoY     0.0353      0.121      0.292      0.773      -0.215       0.286
Fed_Funds         2.3285      2.186      1.065      0.298      -2.205       6.862
Risk_Premium     -6.6981     16.426     -0.408      0.687     -40.763      27.367
==============================================================================
Omnibus:                        1.081   Durbin-Watson:                   2.761
Prob(Omnibus):                  0.582   Jarque-Bera (JB):                0.963
Skew:                           0.267   Prob(JB):                        0.618
Kurtosis:                       2.222   Cond. No.                         888.
==============================================================================


Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.

--- STANDARDIZED SENSITIVITIES (RIDGE REGRESSION) ---
S&P 500 Standardized Impact	NASDAQ 100 Standardized Impact
Factor		
Inflation_YoY	0.431142	0.092039
Fed_Funds	2.010197	3.271488
Risk_Premium	-0.546350	-0.802351
<img width="989" height="490" alt="image" src="https://github.com/user-attachments/assets/3b0135fb-a7c5-423b-bc63-2e17d0f99070" />

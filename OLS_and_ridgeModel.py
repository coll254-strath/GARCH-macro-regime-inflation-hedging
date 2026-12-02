
# We will now estimate OLS and Ridge models to isolate the precise systematic risk premiums and identify multi-variable sensitivities.
Define standard predictors
quant_features = ['Inflation_YoY', 'Fed_Funds', 'Risk_Premium']

#Run Multi-Variable Regression for S&P 500
print("\n=================== MULTIVARIATE MODEL: S&P 500 RETURNS ===================")
X_sp = sm.add_constant(df_quant[quant_features])
y_sp = df_quant['SP500_Return']
model_sp = sm.OLS(y_sp, X_sp).fit()
print(model_sp.summary())

# Run Multi-Variable Regression for NASDAQ 100
print("\n=================== MULTIVARIATE MODEL: NASDAQ 100 RETURNS ===================")
X_ndx = sm.add_constant(df_quant[quant_features])
y_ndx = df_quant['NASDAQ_Return']
model_ndx = sm.OLS(y_ndx, X_ndx).fit()
print(model_ndx.summary())

# Standardized Sensitivities via Ridge Regression (to address multi-collinearity between Fed Funds & Inflation)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df_quant[quant_features])

ridge_sp = Ridge(alpha=1.0).fit(X_scaled, y_sp)
ridge_ndx = Ridge(alpha=1.0).fit(X_scaled, y_ndx)

# Plot Sensitivities
sens_df = pd.DataFrame({
    'Factor': quant_features,
    'S&P 500 Standardized Impact': ridge_sp.coef_,
    'NASDAQ 100 Standardized Impact': ridge_ndx.coef_
}).set_index('Factor')

print("\n--- STANDARDIZED SENSITIVITIES (RIDGE REGRESSION) ---")
display(sens_df)

# Plot comparative sensitivities bar chart
sens_df.plot(kind='bar', figsize=(10, 5), color=['#1f77b4', '#ff7f0e'])
plt.title("Asset Return Sensitivity to Macro & Risk Factors")
plt.ylabel("Standardized Impact (Standard Deviations Change)")
plt.axhline(0, color='black', linewidth=0.8, linestyle='--')
plt.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.show()

//the results of this process can be found in .datavisualisation.md

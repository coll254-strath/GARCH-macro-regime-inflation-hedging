
#Visualizing Actual vs. Predicted Returns (OLS Model Fit)
#We will plot the actual vs. predicted values for both index regressions to visually inspect the OLS model's explanatory power and residual distributions.

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Calculate predicted values from OLS models
pred_sp = model_sp.predict(X_sp)
pred_ndx = model_ndx.predict(X_ndx)

fig, axes = plt.subplots(1, 2, figsize=(14, 6), sharey=True)

# S&P 500 Plot
sns.regplot(x=pred_sp, y=y_sp, ax=axes[0], color='#1f77b4', scatter_kws={'alpha':0.7}, line_kws={'color':'red', 'ls':'--'})
axes[0].set_title('S&P 500: Actual vs. Predicted Returns')
axes[0].set_xlabel('Predicted Returns (%)')
axes[0].set_ylabel('Actual Returns (%)')
axes[0].grid(True, linestyle=':', alpha=0.6)

# NASDAQ 100 Plot
sns.regplot(x=pred_ndx, y=y_ndx, ax=axes[1], color='#ff7f0e', scatter_kws={'alpha':0.7}, line_kws={'color':'red', 'ls':'--'})
axes[1].set_title('NASDAQ 100: Actual vs. Predicted Returns')
axes[1].set_xlabel('Predicted Returns (%)')
axes[1].grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
plt.savefig('outputs/actual_vs_predicted_macro.png', bbox_inches='tight')
plt.show()


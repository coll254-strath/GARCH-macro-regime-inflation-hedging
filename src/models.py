import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

def run_walk_forward_ml(df, features, target="Return"):
    total_len = len(df)
    predictions = []
    actuals = []
    initial_window = max(3, total_len // 3)
    
    rf_model = RandomForestRegressor(n_estimators=100, max_depth=3, random_state=42)
    
    for i in range(initial_window, total_len):
        train_df = df.iloc[:i]
        test_df = df.iloc[i:i+1]
        
        X_train, y_train = train_df[features], train_df[target]
        X_test, y_test = test_df[features], test_df[target]
        
        rf_model.fit(X_train, y_train)
        pred = rf_model.predict(X_test)[0]
        
        predictions.append(pred)
        actuals.append(y_test.values[0])
        
    return np.array(actuals), np.array(predictions)

def run_leakage_audit(df, features, target="Return", n_iterations=200):
    np.random.seed(42)
    bootstrap_r2s = []
    total_len = len(df)
    initial_window = max(3, total_len // 3)
    
    for run in range(n_iterations):
        shuffled_features = df[features].sample(frac=1.0).reset_index(drop=True)
        df_shuffled = pd.concat([df[["Date", target]], shuffled_features], axis=1)
        
        predictions_shuffled = []
        actuals_shuffled = []
        
        for i in range(initial_window, total_len):
            train_df = df_shuffled.iloc[:i]
            test_df = df_shuffled.iloc[i:i+1]
            
            X_train, y_train = train_df[features], train_df[target]
            X_test, y_test = test_df[features], test_df[target]
            
            rf_shuffled = RandomForestRegressor(n_estimators=10, max_depth=3, random_state=run)
            rf_shuffled.fit(X_train, y_train)
            pred = rf_shuffled.predict(X_test)[0]
            predictions_shuffled.append(pred)
            actuals_shuffled.append(y_test.values[0])
            
        bootstrap_r2s.append(r2_score(actuals_shuffled, predictions_shuffled))
    return np.array(bootstrap_r2s)

"""MarketLens: educational monthly AAPL forecasting project.
Data source: Matplotlib sample Stocks.csv (comment identifies Yahoo Finance as source).
This is not financial advice and is not intended for live trading.
"""
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

DATA = Path(__file__).parent / "data" / "market_monthly.csv"

def build_features(df):
    df = df.copy()
    for lag in [1, 2, 3, 6, 12]:
        df[f"aapl_lag{lag}"] = df["AAPL"].shift(lag)
        df[f"sp_lag{lag}"] = df["SP500"].shift(lag)
        df[f"nas_lag{lag}"] = df["NASDAQ"].shift(lag)
    for win in [3, 6, 12]:
        df[f"aapl_sma{win}"] = df["AAPL"].shift(1).rolling(win).mean()
        df[f"aapl_std{win}"] = df["AAPL"].shift(1).rolling(win).std()
    features = [c for c in df.columns if c.startswith(("aapl_lag", "sp_lag", "nas_lag", "aapl_sma", "aapl_std"))]
    return df.dropna(subset=features + ["AAPL"]), features

def main():
    df = pd.read_csv(DATA, parse_dates=["Date"])
    model_df, features = build_features(df)
    split = int(len(model_df) * 0.75)  # chronological split: no random shuffling
    train, test = model_df.iloc[:split], model_df.iloc[split:].copy()
    model = LinearRegression().fit(train[features], train["AAPL"])
    test["Predicted"] = model.predict(test[features])
    mae = mean_absolute_error(test["AAPL"], test["Predicted"])
    rmse = np.sqrt(mean_squared_error(test["AAPL"], test["Predicted"]))
    r2 = r2_score(test["AAPL"], test["Predicted"])
    naive_mae = mean_absolute_error(test["AAPL"], test["aapl_lag1"])
    direction_accuracy = ((test["AAPL"] > test["aapl_lag1"]) == (test["Predicted"] > test["aapl_lag1"])).mean()
    print(f"Train: {train.Date.min().date()} to {train.Date.max().date()} ({len(train)} rows)")
    print(f"Test:  {test.Date.min().date()} to {test.Date.max().date()} ({len(test)} rows)")
    print(f"MAE: ${mae:.2f} | RMSE: ${rmse:.2f} | R2: {r2:.3f}")
    print(f"Naive previous-month MAE: ${naive_mae:.2f}")
    print(f"Direction accuracy: {direction_accuracy:.1%}")

if __name__ == "__main__":
    main()

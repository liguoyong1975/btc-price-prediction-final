import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
from pathlib import Path

def main():
    # master_daily.csv may either have a 'date' column or use the first column as the date index
    try:
        df = pd.read_csv("data/interim/master_daily.csv", parse_dates=["date"]).set_index("date")
    except ValueError:
        # fallback: first column is the date index (no header for date)
        df = pd.read_csv("data/interim/master_daily.csv", index_col=0, parse_dates=True)
        df.index.name = "date"
    y = df["close"]
    model = ARIMA(y, order=(2,0,2))
    res = model.fit()
    steps = 30
    future_idx = pd.date_range(y.index[-1] + pd.Timedelta(days=1), periods=steps, freq="D")
    fc = res.get_forecast(steps=steps)
    out = pd.DataFrame({"forecast_close": fc.predicted_mean.values}, index=future_idx)
    Path("results/forecasts").mkdir(parents=True, exist_ok=True)
    out.to_csv("results/forecasts/short_term_forecast.csv")
    print("short term saved")

if __name__ == "__main__":
    main()

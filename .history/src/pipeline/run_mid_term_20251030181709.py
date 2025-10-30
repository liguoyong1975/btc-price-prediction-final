import pandas as pd
from pathlib import Path
from src.models.bsts_model import fit_bsts, forecast_bsts

def main():
    # support CSVs where date is either a named column or the first (index) column
    try:
        df = pd.read_csv("data/interim/master_daily.csv", parse_dates=["date"]).set_index("date")
    except ValueError:
        df = pd.read_csv("data/interim/master_daily.csv", index_col=0, parse_dates=True)
        df.index.name = "date"
    vol = df["vol_7d"].fillna(df["vol_7d"].median())
    q = vol.quantile([0.33, 0.66]).values
    def tag(v):
        if v <= q[0]:
            return 0
        elif v <= q[1]:
            return 1
        else:
            return 2
    df["regime_label"] = vol.apply(tag)
    regressors = [c for c in ["fear_and_greed", "fred_rates", "nvt_ratio"] if c in df.columns]
    res = fit_bsts(df, target_col="close", regressors=regressors)
    steps = 60
    future_idx = pd.date_range(df.index[-1] + pd.Timedelta(days=1), periods=steps, freq="D")
    exog_future = None
    if regressors:
        last_vals = df[regressors].iloc[-1].to_dict()
        exog_future = pd.DataFrame([last_vals]*steps, index=future_idx)
    fc = forecast_bsts(res, steps, exog_future=exog_future)
    fc.index = future_idx
    Path("results/forecasts").mkdir(parents=True, exist_ok=True)
    fc.to_csv("results/forecasts/mid_term_forecast.csv")
    print("mid term saved")

if __name__ == "__main__":
    main()

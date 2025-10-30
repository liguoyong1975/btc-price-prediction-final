import pandas as pd
from pathlib import Path

EVAL_DIR = Path("results/eval")
EVAL_DIR.mkdir(parents=True, exist_ok=True)

def eval_short():
    fc_p = Path("results/forecasts/short_term_forecast.csv")
    real_p = Path("data/interim/master_daily.csv")
    if not fc_p.exists() or not real_p.exists():
        return
    fc = pd.read_csv(fc_p, parse_dates=[0], index_col=0)
    try:
        real = pd.read_csv(real_p, parse_dates=["date"]).set_index("date")
    except ValueError:
        real = pd.read_csv(real_p, index_col=0, parse_dates=True)
        real.index.name = "date"
    df = fc.join(real[["close"]], how="inner").rename(columns={"close":"real_close","forecast_close":"pred_close"})
    df["abs_err"] = (df["pred_close"] - df["real_close"]).abs()
    df["pct_err"] = (df["pred_close"] - df["real_close"]) / df["real_close"] * 100
    mae = df["abs_err"].mean()
    mape = df["pct_err"].abs().mean()
    summary = pd.DataFrame([{"horizon":"short_30d","mae":mae,"mape_pct":mape,"n":len(df)}])
    df.to_csv(EVAL_DIR / "short_term_detail.csv")
    summary.to_csv(EVAL_DIR / "short_term_summary.csv", index=False)

def eval_mid():
    fc_p = Path("results/forecasts/mid_term_forecast.csv")
    real_p = Path("data/interim/master_daily.csv")
    if not fc_p.exists() or not real_p.exists():
        return
    fc = pd.read_csv(fc_p, parse_dates=[0], index_col=0)
    try:
        real = pd.read_csv(real_p, parse_dates=["date"]).set_index("date")
    except ValueError:
        real = pd.read_csv(real_p, index_col=0, parse_dates=True)
        real.index.name = "date"
    df = fc.join(real[["close"]], how="inner").rename(columns={"close":"real_close"})
    df["abs_err"] = (df["mean"] - df["real_close"]).abs()
    df["pct_err"] = (df["mean"] - df["real_close"]) / df["real_close"] * 100
    df["in_band"] = (df["real_close"] >= df["lower"]) & (df["real_close"] <= df["upper"])
    mae = df["abs_err"].mean()
    mape = df["pct_err"].abs().mean()
    coverage = df["in_band"].mean() if len(df)>0 else None
    summary = pd.DataFrame([{"horizon":"mid_60d","mae":mae,"mape_pct":mape,"coverage":coverage,"n":len(df)}])
    df.to_csv(EVAL_DIR / "mid_term_detail.csv")
    summary.to_csv(EVAL_DIR / "mid_term_summary.csv", index=False)

if __name__ == "__main__":
    eval_short()
    eval_mid()
    print("evaluate_all done")

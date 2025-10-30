import pandas as pd
from pathlib import Path

def backtest_short():
    p = Path("results/forecasts/short_term_forecast.csv")
    real_p = Path("data/interim/master_daily.csv")
    if not p.exists() or not real_p.exists():
        return
    fc = pd.read_csv(p, parse_dates=[0], index_col=0)
    try:
        real = pd.read_csv(real_p, parse_dates=["date"]).set_index("date")
    except ValueError:
        real = pd.read_csv(real_p, index_col=0, parse_dates=True)
        real.index.name = "date"
    df = fc.join(real[["close"]], how="left").rename(columns={"close":"real_close"})
    df["ret"] = df["forecast_close"].pct_change().fillna(0)
    df["signal"] = (df["ret"] > 0).astype(int)
    df["equity"] = (1 + df["ret"]*df["signal"]).cumprod()
    Path("results/backtests").mkdir(parents=True, exist_ok=True)
    df.to_csv("results/backtests/short_term.csv")

def backtest_mid():
    p = Path("results/forecasts/mid_term_forecast.csv")
    if not p.exists():
        return
    fc = pd.read_csv(p, parse_dates=[0], index_col=0)
    fc["ret"] = fc["mean"].pct_change().fillna(0)
    fc["signal"] = (fc["ret"] > 0).astype(int)
    fc["equity"] = (1 + fc["ret"]*fc["signal"]).cumprod()
    Path("results/backtests").mkdir(parents=True, exist_ok=True)
    fc.to_csv("results/backtests/mid_term.csv")

if __name__ == "__main__":
    backtest_short()
    backtest_mid()
    print("backtest_all done")

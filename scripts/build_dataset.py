import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
OUT_PATH = Path("data/interim/master_daily.csv")

def load_btc():
    p = RAW_DIR / "btc_ohlcv.csv"
    df = pd.read_csv(p)
    date_col = None
    for c in df.columns:
        if c.lower() in ["date", "time", "timestamp"]:
            date_col = c
            break
    if date_col is None:
        date_col = df.columns[0]
    df[date_col] = pd.to_datetime(df[date_col])
    df = df.set_index(date_col).sort_index()
    close_col = None
    for c in df.columns:
        if c.lower() in ["close", "close_price", "c"]:
            close_col = c
            break
    if close_col is None:
        close_col = df.columns[-1]
    df = df[[close_col]].rename(columns={close_col: "close"})
    return df

def load_optional(name, out_name):
    p = RAW_DIR / f"{name}.csv"
    if not p.exists():
        return None
    df = pd.read_csv(p)
    date_col = None
    for c in df.columns:
        if "date" in c.lower() or "time" in c.lower():
            date_col = c
            break
    if date_col is None:
        date_col = df.columns[0]
    df[date_col] = pd.to_datetime(df[date_col])
    df = df.set_index(date_col).sort_index()
    val_col = None
    for c in df.columns:
        if c != date_col:
            val_col = c
            break
    if val_col is None:
        return None
    return df[[val_col]].rename(columns={val_col: out_name})

def main():
    btc = load_btc()
    fear = load_optional("fear_and_greed", "fear_and_greed")
    fred = load_optional("fred_rates", "fred_rates")
    nvt = load_optional("nvt_ratio", "nvt_ratio")
    dfs = [btc]
    for x in [fear, fred, nvt]:
        if x is not None:
            dfs.append(x)
    master = pd.concat(dfs, axis=1).sort_index().ffill()
    master["ret_1d"] = master["close"].pct_change().fillna(0)
    master["vol_7d"] = master["ret_1d"].rolling(7).std().fillna(0)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    master.to_csv(OUT_PATH)
    print("saved", OUT_PATH)

if __name__ == "__main__":
    main()


btc-price-prediction-final/
├── README.md
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── run.sh
├── configs/
│   └── data_sources.yaml
├── scripts/
│   ├── build_dataset.py
│   ├── train_all.py
│   ├── backtest_all.py
│   └── evaluate_all.py
├── src/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── bsts_model.py
│   └── pipeline/
│       ├── __init__.py
│       ├── run_short_term.py
│       └── run_mid_term.py
├── data/
│   ├── raw/
│   │   ├── btc_ohlcv.csv
│   │   ├── fear_and_greed.csv
│   │   ├── fred_rates.csv
│   │   └── nvt_ratio.csv
│   └── interim/         ← 运行后会出现
└── results/
    ├── forecasts/       ← 运行后会出现
    ├── backtests/       ← 运行后会出现
    └── eval/            ← 运行后会出现



# 比特币价格预测与评测（CSV 终版）

本项目是在前面“能跑的 CSV 版”基础上，**换成你上传的4份真实数据表**，并且补了“评测”这一层。

使用的数据文件（请放到 `data/raw/` 目录下）：

- `btc_ohlcv.csv`      → 主价格表（必须有）
- `fear_and_greed.csv` → 情绪（可选）
- `fred_rates.csv`     → 宏观/利率（可选）
- `nvt_ratio.csv`      → 链上估值（可选）

运行顺序：

```bash
pip install -r requirements.txt

python scripts/build_dataset.py
python scripts/train_all.py
python scripts/backtest_all.py
python scripts/evaluate_all.py


运行结束后你能看到：

data/interim/master_daily.csv ← 日度统一数据表

results/forecasts/short_term_forecast.csv

results/forecasts/mid_term_forecast.csv

results/backtests/short_term.csv

results/backtests/mid_term.csv

results/eval/short_term_summary.csv

results/eval/mid_term_summary.csv

说明

全部是 CSV，不依赖 parquet。

中期模型是“分位数分状态 + 结构时间序列（statsmodels）”的可运行版，不依赖 hmmlearn。

evaluate_all.py 会把预测跟真实值对上，然后给出 MAE / MAPE / 覆盖率（中期）。

Dockerfile 和 run.sh 也给了，你要打成镜像可以直接用。
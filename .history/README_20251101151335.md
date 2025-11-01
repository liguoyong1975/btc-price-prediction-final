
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

# 系统设计思路与架构框架

## 1. 整体架构

系统采用模块化设计，分为以下核心部分：

### 1.1 数据层
- 位置：`data/` 目录
- 包含两个子目录：
  - `raw/`: 原始数据存储
    - `btc_ohlcv.csv`: 比特币价格数据(开盘价、最高价、最低价、收盘价、交易量)
    - `fear_and_greed.csv`: 市场恐慌指数数据
    - `fred_rates.csv`: 联邦利率数据
    - `nvt_ratio.csv`: 网络价值与交易比率数据
  - `interim/`: 处理后的中间数据
    - `master_daily.csv`: 整合后的每日数据集

### 1.2 配置层
- 位置：`configs/` 目录
- `data_sources.yaml`: 数据源配置文件，定义了各类数据的来源和参数

### 1.3 核心功能层
位置：`src/` 目录，包含两个主要模块：
1. 模型模块 (`models/`)
   - `bsts_model.py`: 贝叶斯结构时间序列模型实现
   
2. 流水线模块 (`pipeline/`)
   - `run_short_term.py`: 短期预测流水线
   - `run_mid_term.py`: 中期预测流水线

### 1.4 执行脚本层
位置：`scripts/` 目录
- `build_dataset.py`: 数据集构建脚本
- `train_all.py`: 模型训练脚本
- `evaluate_all.py`: 模型评估脚本
- `backtest_all.py`: 回测分析脚本

### 1.5 结果输出层
位置：`results/` 目录，包含三个子目录：
- `forecasts/`: 预测结果
  - 短期和中期预测结果分别存储
- `eval/`: 评估结果
  - 包含详细和摘要评估报告
- `backtests/`: 回测结果
  - 记录模型在历史数据上的表现

## 2. 工作流程

1. **数据准备阶段**
   - 从多个来源收集原始数据（价格、恐慌指数等）
   - 使用 `build_dataset.py` 处理和整合数据

2. **模型训练阶段**
   - 通过 `train_all.py` 训练短期和中期预测模型
   - 使用贝叶斯结构时间序列模型进行建模

3. **预测阶段**
   - 分别执行短期和中期预测
   - 生成预测结果并存储到 `results/forecasts/`

4. **评估阶段**
   - 使用 `evaluate_all.py` 评估模型性能
   - 生成详细的评估报告

5. **回测阶段**
   - 通过 `backtest_all.py` 进行历史数据回测
   - 验证模型在不同市场条件下的表现

## 3. 技术栈

- 主要依赖库：
  - pandas: 数据处理和分析
  - numpy: 数值计算
  - scipy: 科学计算
  - statsmodels: 统计建模
  - python-dateutil: 日期时间处理
  - PyYAML: 配置文件处理

## 4. 部署说明

- 使用 Docker 容器化部署
  - `Dockerfile`: 定义运行环境
  - `docker-compose.yml`: 服务编排配置
  - `requirements.txt`: Python 依赖清单
  - `run.sh`: 启动脚本

## 5. 补充说明

- 全部是 CSV 格式，不依赖 parquet
- 中期模型采用"分位数分状态 + 结构时间序列（statsmodels）"的方案，不依赖 hmmlearn
- evaluate_all.py 实现预测值与真实值的对比，输出 MAE / MAPE / 覆盖率（中期）等评估指标
- 提供了完整的 Docker 支持，可直接构建镜像部署
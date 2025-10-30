#!/bin/bash
set -e
python scripts/build_dataset.py
python scripts/train_all.py
python scripts/backtest_all.py
python scripts/evaluate_all.py
echo "done"
tail -f /dev/null

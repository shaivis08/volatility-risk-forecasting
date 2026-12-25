import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent   # project root
DATA_DIR = ROOT / "data"

train_start = '2007-09-17'
train_end = '2017-12-31'
calibration_start = '2018-01-01'
calibration_end = '2019-12-31'
test_start = '2020-01-01'
test_end = '2026-12-10'


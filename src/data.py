from .config import train_start, train_end, calibration_start, calibration_end, test_start, test_end, DATA_DIR
import pandas as pd

def load_returns():
    df = pd.read_csv(DATA_DIR / "returns.csv", index_col=0, parse_dates=True)
    df = df.rename({'Close' : 'log_return'})
    return df

def split_returns(df):

    train_split = df.loc[train_start: train_end]
    calibration_split = df.loc[calibration_start: calibration_end]
    test_split = df.loc[test_start: test_end]

    assert len(train_split) + len(test_split) + len(calibration_split) == len(df)

    return train_split, calibration_split, test_split

if __name__ == "__main__":
    df = load_returns()

train_split, calibration_split, test_split = split_returns(df)



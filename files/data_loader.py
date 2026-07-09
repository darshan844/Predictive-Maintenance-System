"""
data_loader.py
--------------
Loads the NASA C-MAPSS Turbofan Engine Degradation dataset and attaches the
target we want to predict: Remaining Useful Life (RUL).

Raw file format (space separated, no header). Each row is one engine at one
point in time (one "cycle"):

    col 1      : unit_number   (which engine)
    col 2      : time_cycles   (how many cycles this engine has run so far)
    col 3-5    : op_setting_1..3   (operational settings)
    col 6-26   : sensor_1..21      (sensor readings)

In the TRAIN files every engine is run until it breaks. So for any row we can
compute how many cycles are left before that engine's final cycle -> that is
the RUL label. In the TEST files engines stop *before* failure, and the true
remaining life at the last recorded cycle is given separately in RUL_*.txt.
"""

from pathlib import Path
import pandas as pd


# Column names in the exact order they appear in the raw files.
INDEX_COLS = ["unit_number", "time_cycles"]
SETTING_COLS = [f"op_setting_{i}" for i in range(1, 4)]
SENSOR_COLS = [f"sensor_{i}" for i in range(1, 22)]
ALL_COLS = INDEX_COLS + SETTING_COLS + SENSOR_COLS


def _read_raw(path: Path) -> pd.DataFrame:
    """Read one raw C-MAPSS text file into a clean DataFrame with column names."""
    # The files are whitespace separated and have two trailing blank columns,
    # so we read with a generic whitespace separator and then keep only the
    # 26 columns we actually care about.
    df = pd.read_csv(path, sep=r"\s+", header=None)
    df = df.iloc[:, : len(ALL_COLS)]      # drop the trailing empty columns
    df.columns = ALL_COLS
    return df


def add_train_rul(df: pd.DataFrame) -> pd.DataFrame:
    """
    For a TRAIN dataframe, add the RUL column.

    For each engine, RUL at a given cycle = (that engine's last cycle) - (current cycle).
    The last row of every engine therefore has RUL = 0 (the moment of failure).
    """
    max_cycle = df.groupby("unit_number")["time_cycles"].transform("max")
    df = df.copy()
    df["RUL"] = max_cycle - df["time_cycles"]
    return df


def add_test_rul(df: pd.DataFrame, rul_path: Path) -> pd.DataFrame:
    """
    For a TEST dataframe, attach the true RUL.

    RUL_*.txt has ONE number per engine: the true remaining life at that engine's
    LAST recorded cycle. We spread that back across every earlier cycle by adding
    (cycles the engine still had left after its last reading).
    """
    true_rul = pd.read_csv(rul_path, sep=r"\s+", header=None)
    true_rul.columns = ["RUL_at_last_cycle"]
    true_rul["unit_number"] = true_rul.index + 1  # engines are numbered 1..N

    max_cycle = (
        df.groupby("unit_number")["time_cycles"].max().reset_index()
        .rename(columns={"time_cycles": "last_cycle"})
    )
    merged = max_cycle.merge(true_rul, on="unit_number")
    # total life of the engine = its last observed cycle + life still remaining
    merged["total_life"] = merged["last_cycle"] + merged["RUL_at_last_cycle"]

    df = df.merge(merged[["unit_number", "total_life"]], on="unit_number")
    df["RUL"] = df["total_life"] - df["time_cycles"]
    df = df.drop(columns=["total_life"])
    return df


def load_fd001(data_dir: str = "data"):
    """
    Load the FD001 subset (single operating condition, single fault mode).
    Returns (train_df, test_df), each with an RUL column already attached.
    """
    data_dir = Path(data_dir)
    train = add_train_rul(_read_raw(data_dir / "train_FD001.txt"))
    test = add_test_rul(_read_raw(data_dir / "test_FD001.txt"),
                        data_dir / "RUL_FD001.txt")
    return train, test


if __name__ == "__main__":
    train, test = load_fd001()
    print("TRAIN shape:", train.shape)
    print("TEST  shape:", test.shape)
    print("\nEngines in train:", train['unit_number'].nunique())
    print("Engines in test :", test['unit_number'].nunique())
    print("\nFirst rows of train with RUL:")
    print(train[["unit_number", "time_cycles", "sensor_2", "sensor_11", "RUL"]].head())
    print("\nLast rows of engine 1 (RUL should hit 0):")
    print(train[train.unit_number == 1][["time_cycles", "RUL"]].tail(3))

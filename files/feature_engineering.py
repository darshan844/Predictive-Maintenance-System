"""
feature_engineering.py
----------------------
Turns raw per-cycle sensor readings into features a model can learn from.

Three ideas do most of the work in predictive maintenance:

1. DROP DEAD SENSORS. Some sensors never change, so they carry no information
   about wear. We remove them.

2. SMOOTH THE NOISE (rolling mean). A single sensor reading is noisy. The
   *trend* over the last few cycles is far more informative than one spike.

3. CAPTURE DEGRADATION SPEED (rolling std + rate of change). How fast a sensor
   is drifting tells you how fast the engine is wearing out.

Everything is computed PER ENGINE and in time order, so no information leaks
from one engine into another or from the future into the past.
"""

import pandas as pd

# Sensors that are essentially constant in FD001 -> no predictive value.
DEAD_COLS = [
    "op_setting_1", "op_setting_2", "op_setting_3",
    "sensor_1", "sensor_5", "sensor_10",
    "sensor_16", "sensor_18", "sensor_19",
]


# The 21 raw sensor names, exactly. Used so we never accidentally pick up
# engineered columns (which also start with "sensor_").
RAW_SENSORS = [f"sensor_{i}" for i in range(1, 22)]


def get_feature_sensors(df: pd.DataFrame) -> list[str]:
    """Return the RAW sensor columns worth keeping (drops the dead ones)."""
    return [c for c in RAW_SENSORS
            if c in df.columns and c not in DEAD_COLS]


def add_rolling_features(df: pd.DataFrame, window: int = 5) -> pd.DataFrame:
    """
    Add rolling-window features for each useful sensor, computed per engine.

    For each sensor we add:
      *_roll_mean : average over the last `window` cycles  (smooths noise)
      *_roll_std  : std over the last `window` cycles       (how unstable it is)
      *_delta     : change since the previous cycle         (degradation speed)

    Early rows (fewer than `window` cycles of history) are back/forward filled
    within each engine so we don't create NaN gaps.
    """
    df = df.sort_values(["unit_number", "time_cycles"]).copy()
    sensors = get_feature_sensors(df)

    grouped = df.groupby("unit_number", group_keys=False)
    new_cols = {}
    for s in sensors:
        roll = grouped[s].rolling(window, min_periods=1)
        new_cols[f"{s}_roll_mean"] = roll.mean().reset_index(level=0, drop=True)
        new_cols[f"{s}_roll_std"] = (
            roll.std().reset_index(level=0, drop=True).fillna(0.0)
        )
        new_cols[f"{s}_delta"] = grouped[s].diff().fillna(0.0)

    df = pd.concat([df, pd.DataFrame(new_cols, index=df.index)], axis=1)
    return df


def clip_rul(df: pd.DataFrame, cap: int = 125) -> pd.DataFrame:
    """
    Cap the RUL target (a.k.a. piecewise-linear RUL).

    Early in an engine's life, sensors look healthy and RUL is not really
    predictable — an engine with 300 cycles left looks the same as one with 200
    left. Capping the label at `cap` tells the model "anything beyond this is
    just 'healthy'," which is standard practice on C-MAPSS and improves accuracy.
    """
    df = df.copy()
    df["RUL"] = df["RUL"].clip(upper=cap)
    return df


def build_features(df: pd.DataFrame, window: int = 5, rul_cap: int = 125) -> pd.DataFrame:
    """Full pipeline: rolling features + clipped RUL target."""
    df = add_rolling_features(df, window=window)
    df = clip_rul(df, cap=rul_cap)
    return df


def feature_columns(df: pd.DataFrame) -> list[str]:
    """
    The columns a model should train on: the useful raw sensors plus all the
    engineered rolling features. Excludes IDs and the target.
    """
    sensors = get_feature_sensors(df)
    engineered = [c for c in df.columns
                  if c.endswith(("_roll_mean", "_roll_std", "_delta"))]
    return sensors + engineered


if __name__ == "__main__":
    import sys
    sys.path.append("src")
    from data_loader import load_fd001

    train, test = load_fd001()
    train_fe = build_features(train)
    test_fe = build_features(test)

    feats = feature_columns(train_fe)
    print(f"Raw columns: {train.shape[1]}  ->  after feature engineering: {train_fe.shape[1]}")
    print(f"Number of model features: {len(feats)}")
    print(f"Any NaNs in features? {train_fe[feats].isna().any().any()}")
    print(f"RUL after clipping -> min {train_fe.RUL.min()}, max {train_fe.RUL.max()}")
    print("\nSample engineered columns:")
    print([c for c in feats if c.startswith('sensor_11')])
    print("\nEngine 1, last 3 cycles, a few features:")
    cols = ["time_cycles", "sensor_11", "sensor_11_roll_mean", "sensor_11_delta", "RUL"]
    print(train_fe[train_fe.unit_number == 1][cols].tail(3).round(3))

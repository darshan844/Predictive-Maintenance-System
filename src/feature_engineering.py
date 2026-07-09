import pandas as pd

from preprocessing import load_dataset


def create_rolling_mean(df):

    sensor_columns = [col for col in df.columns if "sensor_" in col]

    for sensor in sensor_columns:

        df[f"{sensor}_rolling_mean"] = (
            df.groupby("engine_id")[sensor]
              .transform(lambda x: x.rolling(window=5, min_periods=1).mean())
        )

    return df

def create_rolling_std(df):

    sensor_columns = [col for col in df.columns if "sensor_" in col and "rolling" not in col]

    for sensor in sensor_columns:

        df[f"{sensor}_rolling_std"] = (
            df.groupby("engine_id")[sensor]
              .transform(lambda x: x.rolling(window=5, min_periods=1).std())
        )

    return df

def create_rate_of_change(df):

    sensor_columns = [
        col for col in df.columns
        if col.startswith("sensor_")
        and "rolling" not in col
        and "std" not in col
    ]

    for sensor in sensor_columns:

        df[f"{sensor}_rate"] = (
            df.groupby("engine_id")[sensor]
              .diff()
        )

    return df

def engineer_features(df):

    df = create_rolling_mean(df)

    df = create_rolling_std(df)

    df = create_rate_of_change(df)

    return df


if __name__ == "__main__":

    df = load_dataset("data/raw/train_FD001.txt")

    df = engineer_features(df)

    print(df.head())
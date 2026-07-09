import pandas as pd


def load_dataset(file_path):

    df = pd.read_csv(
        file_path,
        sep=r"\s+",
        header=None
    )

    columns = [
        "engine_id",
        "cycle",
        "setting_1",
        "setting_2",
        "setting_3"
    ]

    for i in range(1,22):
        columns.append(f"sensor_{i}")

    df.columns = columns

    # Calculate Maximum Cycle
    max_cycle = df.groupby("engine_id")["cycle"].max()

    # Merge Maximum Cycle
    df = df.merge(
        max_cycle.rename("max_cycle"),
        on="engine_id"
    )

    # Calculate RUL
    df["RUL"] = df["max_cycle"] - df["cycle"]

    return df


if __name__ == "__main__":

    df = load_dataset("data/raw/train_FD001.txt")

    print(df.head())
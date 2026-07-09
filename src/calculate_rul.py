import pandas as pd

# ==============================
# Load Dataset
# ==============================

file_path = "Data/raw/train_FD001.txt"

df = pd.read_csv(
    file_path,
    sep=r"\s+",
    header=None
)

# ==============================
# Add Column Names
# ==============================

columns = [
    "engine_id",
    "cycle",
    "setting_1",
    "setting_2",
    "setting_3"
]

for i in range(1, 22):
    columns.append(f"sensor_{i}")

df.columns = columns

# ==============================
# Calculate Maximum Cycle
# ==============================

max_cycle = df.groupby("engine_id")["cycle"].max()

print(max_cycle.head())

# ==========================================
# Merge max cycle back into original dataframe
# ==========================================

df = df.merge(
    max_cycle.rename("max_cycle"),
    on="engine_id"
)

# ==========================================
# Calculate Remaining Useful Life (RUL)
# ==========================================

df["RUL"] = df["max_cycle"] - df["cycle"]

# ==========================================
# Display Result
# ==========================================

print("\n")
print("=" * 60)
print("RUL CALCULATION")
print("=" * 60)

print(df[["engine_id", "cycle", "max_cycle", "RUL"]].head(20))
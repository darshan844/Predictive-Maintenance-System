import pandas as pd

# Load the dataset
file_path = "Data/raw/train_FD001.txt"

df = pd.read_csv(
    file_path,
    sep=r"\s+",
    header=None
)

# Create column names
columns = [
    "engine_id",
    "cycle",
    "setting_1",
    "setting_2",
    "setting_3"
]

# Add sensor names
for i in range(1, 22):
    columns.append(f"sensor_{i}")

# Assign column names
df.columns = columns

print("=" * 60)
print("COLUMN NAMES")
print("=" * 60)

print(df.head())
import pandas as pd

# ==========================================
# STEP 1 : Load Dataset
# ==========================================

file_path = "Data/raw/train_FD001.txt"

df = pd.read_csv(
    file_path,
    sep=r"\s+",
    header=None
)

# ==========================================
# STEP 2 : Display Dataset
# ==========================================

print("=" * 60)
print("FIRST 5 ROWS")
print("=" * 60)
print(df.head())

# ==========================================
# STEP 3 : Dataset Shape
# ==========================================

print("\n")
print("=" * 60)
print("DATASET SHAPE")
print("=" * 60)

rows, columns = df.shape

print(f"Number of Rows    : {rows}")
print(f"Number of Columns : {columns}")

# ==========================================
# STEP 4 : Information
# ==========================================

print("\n")
print("=" * 60)
print("DATASET INFORMATION")
print("=" * 60)

df.info()

# ==========================================
# STEP 5 : Statistics
# ==========================================

print("\n")
print("=" * 60)
print("STATISTICS")
print("=" * 60)

print(df.describe())
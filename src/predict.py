import joblib
import pandas as pd

from preprocessing import load_dataset
from feature_engineering import engineer_features


# ==========================
# Load Saved Model
# ==========================

model = joblib.load("models/xgboost_model.pkl")

print("Model Loaded Successfully!")


# ==========================
# Load Dataset
# ==========================

df = load_dataset("data/raw/train_FD001.txt")


# ==========================
# Feature Engineering
# ==========================

df = engineer_features(df)

df = df.dropna()


# ==========================
# Prepare Features
# ==========================

X = df.drop(columns=["RUL"])

y = df["RUL"]


# ==========================
# Make Prediction
# ==========================

prediction = model.predict(X)

print("\nFirst 10 Predictions\n")

for i in range(10):
    print(
        f"Engine {i+1}: "
        f"Actual RUL = {y.iloc[i]} | "
        f"Predicted RUL = {prediction[i]:.2f}"
    )
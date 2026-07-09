import pandas as pd
import joblib

# Import our own files
from preprocessing import load_dataset
from feature_engineering import engineer_features

# Machine Learning
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# XGBoost
from xgboost import XGBRegressor


# ==========================================
# Load Dataset
# ==========================================

df = load_dataset("data/raw/train_FD001.txt")


# ==========================================
# Feature Engineering
# ==========================================

df = engineer_features(df)


# ==========================================
# Remove Missing Values
# ==========================================

df = df.dropna()


# ==========================================
# Prepare Features and Target
# ==========================================

X = df.drop(columns=["RUL"])
y = df["RUL"]


# ==========================================
# Train Test Split
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)


print("=" * 60)
print("Features (X)")
print("=" * 60)
print(X.shape)

print("\n" + "=" * 60)
print("Target (y)")
print("=" * 60)
print(y.shape)

print("\n" + "=" * 60)
print("Training Dataset")
print("=" * 60)
print(X_train.shape)

print("\n" + "=" * 60)
print("Testing Dataset")
print("=" * 60)
print(X_test.shape)


# ==========================================
# Train Model
# ==========================================

print("\n" + "=" * 60)
print("Training XGBoost Model")
print("=" * 60)

model = XGBRegressor(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=6,
    random_state=42
)

model.fit(X_train, y_train)

print("\nModel Training Completed!")


# ==========================================
# Predictions
# ==========================================

predictions = model.predict(X_test)

print("\nFirst 10 Predictions:")
print(predictions[:10])


# ==========================================
# Evaluate Model
# ==========================================

mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = mse ** 0.5
r2 = r2_score(y_test, predictions)

print("\n" + "=" * 60)
print("Model Evaluation")
print("=" * 60)

print(f"MAE      : {mae:.2f}")
print(f"MSE      : {mse:.2f}")
print(f"RMSE     : {rmse:.2f}")
print(f"R2 Score : {r2:.4f}")


# ==========================================
# Save Model
# ==========================================

joblib.dump(model, "models/xgboost_model.pkl")

print("\nModel Saved Successfully!")
print("Location: models/xgboost_model.pkl")
from fastapi import FastAPI
from pydantic import BaseModel
import joblib


app = FastAPI()


# -------------------------------------------------------
# LOAD MODEL
# -------------------------------------------------------
model = joblib.load("models/xgboost_model.pkl")


# -------------------------------------------------------
# INPUT SCHEMA
# -------------------------------------------------------
class EngineData(BaseModel):
    sensor_1: float
    sensor_2: float
    sensor_3: float
    sensor_4: float
    sensor_5: float


# -------------------------------------------------------
# HOME ROUTE
# -------------------------------------------------------
@app.get("/")
def home():
    return {"message": "Predictive Maintenance API is Running!"}


# -------------------------------------------------------
# PREDICTION ROUTE
# -------------------------------------------------------
@app.post("/predict")
def predict(data: EngineData):
    features = [
        data.sensor_1,
        data.sensor_2,
        data.sensor_3,
        data.sensor_4,
        data.sensor_5,
    ]

    while len(features) < 90:
        features.append(0)

    prediction = model.predict([features])

    return {
        "Predicted_RUL": round(float(prediction[0]), 2)
    }

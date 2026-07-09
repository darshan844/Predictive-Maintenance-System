# 🚀 AI Predictive Maintenance Platform

<p align="center">

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit)
![XGBoost](https://img.shields.io/badge/XGBoost-Regression-orange?style=for-the-badge)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75?style=for-the-badge&logo=plotly)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</p>

---

## 📌 Overview

The **AI Predictive Maintenance Platform** is an end-to-end Machine Learning application that predicts the **Remaining Useful Life (RUL)** of industrial equipment using the **NASA C-MAPSS turbofan engine dataset**.

The application combines **Machine Learning**, **FastAPI**, and **Streamlit** to provide an interactive dashboard where users can enter live sensor values and receive real-time maintenance predictions.

This project demonstrates the complete ML lifecycle including:

- Data preprocessing
- Feature engineering
- Model training
- Model deployment
- REST API development
- Interactive dashboard visualization

---

# 🎯 Features

✅ Remaining Useful Life (RUL) Prediction

✅ Interactive Streamlit Dashboard

✅ FastAPI REST API

✅ XGBoost Machine Learning Model

✅ Real-Time Sensor Input

✅ Machine Health Classification

✅ Health Index Visualization

✅ Prediction Progress Bar

✅ Recommendation Engine

✅ Professional Dashboard UI

---

# 🖥 Dashboard Preview

## Main Dashboard

> *(Replace with your screenshot after uploading it.)*

```
docs/dashboard.png
```

---

## Prediction Result

> *(Replace with prediction screenshot.)*

```
docs/prediction.png
```

---

# 🏗 System Architecture

```
                        NASA C-MAPSS Dataset
                                 │
                                 ▼
                     Data Preprocessing Pipeline
                                 │
                                 ▼
                     Feature Engineering
                                 │
                                 ▼
                        XGBoost Regression
                                 │
                                 ▼
                         Saved Model (.pkl)
                                 │
                   ┌─────────────┴──────────────┐
                   │                            │
                   ▼                            ▼
             FastAPI Backend            Streamlit Dashboard
                   │                            │
                   └────────── REST API ────────┘
                                 │
                                 ▼
                    Remaining Useful Life Prediction
```

---

# 📂 Project Structure

```
Predictive-Maintenance-System
│
├── api/
│   ├── app.py
│   └── predict.py
│
├── dashboard/
│   ├── app.py
│   ├── sidebar.py
│   ├── styles.py
│   └── utils.py
│
├── src/
│   ├── download_data.py
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── train_model.py
│   └── predict.py
│
├── models/
│   └── xgboost_model.pkl
│
├── data/
│
├── notebooks/
│
├── docs/
│   ├── dashboard.png
│   ├── prediction.png
│   ├── architecture.png
│   └── demo.gif
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

# ⚙ Tech Stack

### Programming Language

- Python

### Machine Learning

- XGBoost
- Scikit-Learn
- Pandas
- NumPy

### Backend

- FastAPI
- Uvicorn

### Frontend

- Streamlit

### Visualization

- Plotly
- Matplotlib

### Development

- VS Code
- Git
- GitHub

---

# 🧠 Machine Learning Pipeline

### Step 1

Download NASA C-MAPSS Dataset

↓

### Step 2

Data Cleaning

↓

### Step 3

Feature Engineering

↓

### Step 4

Train XGBoost Model

↓

### Step 5

Save Trained Model

↓

### Step 6

Deploy using FastAPI

↓

### Step 7

Visualize Predictions in Streamlit

---

# 📊 Machine Health Levels

| Remaining Useful Life | Machine Status |
|------------------------|----------------|
| >120 Cycles | 🟢 Healthy |
| 60–120 Cycles | 🟡 Warning |
| <60 Cycles | 🔴 Critical |

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/darshan844/Predictive-Maintenance-System.git
```

---

## Move into Project

```bash
cd Predictive-Maintenance-System
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

---

## Activate Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

# ▶ Run FastAPI

```bash
python -m uvicorn api.app:app --reload
```

Backend runs at

```
http://127.0.0.1:8000
```

---

# ▶ Run Streamlit Dashboard

```bash
streamlit run dashboard/app.py
```

Dashboard runs at

```
http://localhost:8501
```

---

# 📡 REST API

## POST

```
POST /predict
```

### Sample Request

```json
{
    "sensor_1":0.03,
    "sensor_2":0.03,
    "sensor_3":0.02,
    "sensor_4":0.01,
    "sensor_5":0.00
}
```

### Response

```json
{
    "Predicted_RUL":126.02
}
```

---

# 📈 Future Enhancements

- AI-based Maintenance Recommendation
- Live IoT Sensor Integration
- Model Monitoring Dashboard
- Multi-model Comparison
- Historical Prediction Database
- User Authentication
- Cloud Deployment
- Docker Support
- CI/CD Pipeline
- Dark Mode Dashboard
- Explainable AI (SHAP)

---

# 📚 Dataset

NASA C-MAPSS Turbofan Engine Degradation Simulation Dataset

Used for Remaining Useful Life Prediction.

---

# 👨‍💻 Author

## Darshan Deshmukh

**M.S. Computer Science**

University of Colorado Denver

GitHub:

https://github.com/darshan844

LinkedIn:

https://www.linkedin.com/in/darshan-deshmukh

---

# ⭐ If you found this project useful

Please consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates further development.

---

## 📄 License

This project is licensed under the MIT License.

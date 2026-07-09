import os
import pickle

import numpy as np
import pandas as pd
import streamlit as st


# ======================================================
# PATHS
# ======================================================

MODEL_PATH = "models/model.pkl"
SCALER_PATH = "models/scaler.pkl"


# ======================================================
# LOAD MODEL
# ======================================================

@st.cache_resource
def load_model():

    if not os.path.exists(MODEL_PATH):
        return None

    with open(MODEL_PATH, "rb") as file:
        model = pickle.load(file)

    return model


# ======================================================
# LOAD SCALER
# ======================================================

@st.cache_resource
def load_scaler():

    if not os.path.exists(SCALER_PATH):
        return None

    with open(SCALER_PATH, "rb") as file:
        scaler = pickle.load(file)

    return scaler


# ======================================================
# LOAD DATASET
# ======================================================

@st.cache_data
def load_data(uploaded_file):

    if uploaded_file is None:
        return None

    df = pd.read_csv(uploaded_file)

    return df


# ======================================================
# DATA SUMMARY
# ======================================================

def data_summary(df):

    return {
        "Rows": len(df),
        "Columns": len(df.columns),
        "Missing Values": df.isna().sum().sum(),
        "Duplicate Rows": df.duplicated().sum()
    }


# ======================================================
# MISSING VALUE HANDLING
# ======================================================

def clean_data(df):

    numeric_columns = df.select_dtypes(
        include=np.number
    ).columns

    df[numeric_columns] = df[numeric_columns].fillna(
        df[numeric_columns].median()
    )

    df = df.drop_duplicates()

    return df


# ======================================================
# FEATURE SELECTION
# ======================================================

def get_feature_columns(df):

    ignore = [
        "Target",
        "Failure",
        "Machine failure",
        "ID"
    ]

    features = [
        col
        for col in df.columns
        if col not in ignore
    ]

    return features


# ======================================================
# SCALE DATA
# ======================================================

def scale_features(df):

    scaler = load_scaler()

    if scaler is None:
        return df

    return scaler.transform(df)


# ======================================================
# PREDICTION
# ======================================================

def predict(df):

    model = load_model()

    if model is None:
        return None

    scaled = scale_features(df)

    prediction = model.predict(scaled)

    probability = model.predict_proba(scaled)

    return prediction, probability


# ======================================================
# SINGLE PREDICTION
# ======================================================

def predict_single(input_df):

    prediction, probability = predict(input_df)

    return prediction[0], probability[0][1]


# ======================================================
# PERFORMANCE METRICS
# ======================================================

def calculate_metrics(y_true, y_pred):

    from sklearn.metrics import (
        accuracy_score,
        precision_score,
        recall_score,
        f1_score
    )

    return {

        "Accuracy":
            accuracy_score(y_true, y_pred),

        "Precision":
            precision_score(y_true, y_pred),

        "Recall":
            recall_score(y_true, y_pred),

        "F1 Score":
            f1_score(y_true, y_pred)
    }


# ======================================================
# RANDOM SAMPLE
# ======================================================

def get_random_sample(df):

    return df.sample(1)


# ======================================================
# CLASS DISTRIBUTION
# ======================================================

def class_distribution(df, target_column):

    return df[target_column].value_counts()


# ======================================================
# FEATURE IMPORTANCE
# ======================================================

def feature_importance(model, columns):

    if hasattr(model, "feature_importances_"):

        importance = model.feature_importances_

        return pd.DataFrame({

            "Feature": columns,

            "Importance": importance

        }).sort_values(

            "Importance",

            ascending=False

        )

    return None


# ======================================================
# MODEL INFORMATION
# ======================================================

def model_information(model):

    return {

        "Model Name":
            type(model).__name__,

        "Parameters":
            model.get_params()
    }


# ======================================================
# MACHINE HEALTH
# ======================================================

def health_status(probability):

    if probability < 0.30:
        return "Healthy"

    elif probability < 0.70:
        return "Warning"

    else:
        return "Critical"


# ======================================================
# COLOR STATUS
# ======================================================

def status_color(status):

    colors = {

        "Healthy": "#2ECC71",

        "Warning": "#F1C40F",

        "Critical": "#E74C3C"

    }

    return colors.get(status, "#FFFFFF")
# Predictive Maintenance — Turbofan Engine RUL

Predict the Remaining Useful Life (RUL) of jet engines from sensor data,
using NASA's C-MAPSS dataset. End-to-end ML project.

## Setup
```bash
pip install -r requirements.txt
python src/download_data.py        # fetch the dataset into ./data
```

## Week 1 — Data + Feature Engineering  (DONE)
```bash
python src/data_loader.py          # load data, attach RUL target
python src/feature_engineering.py  # build model-ready features
```

- `src/data_loader.py` — reads raw files, attaches the RUL label to each row.
- `src/feature_engineering.py` — drops dead sensors, builds rolling-window
  features (mean/std/delta per engine), and caps the RUL target at 125.

## Roadmap
- Week 2: baseline models (Random Forest / XGBoost) + honest evaluation
- Week 3: LSTM on raw sequences, compared against the baseline
- Week 4: turn RUL predictions into health alerts + anomaly detection
- Week 5: FastAPI service + Streamlit dashboard + Docker deployment

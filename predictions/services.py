
import os
import joblib
import pandas as pd

from django.conf import settings


MODEL_DIR = os.path.join(
    settings.BASE_DIR,
    "saved_models"
)


def load_diabetes_model():
    path = os.path.join(
        MODEL_DIR,
        "diabetes_model.pkl"
    )

    if not os.path.exists(path):
        raise FileNotFoundError(
            "Diabetes model file not found."
        )

    return joblib.load(path)


def load_heart_model():
    path = os.path.join(
        MODEL_DIR,
        "heart_model.pkl"
    )

    if not os.path.exists(path):
        raise FileNotFoundError(
            "Heart model file not found."
        )

    return joblib.load(path)


def predict_diabetes(patient_data):
    saved = load_diabetes_model()

    model = saved["model"]
    features = saved["feature_names"]

    input_data = pd.DataFrame(
        [patient_data],
        columns=features
    )

    prediction = int(model.predict(input_data)[0])

    probabilities = model.predict_proba(input_data)[0]

    return {
        "prediction": prediction,
        "probability": round(
            float(probabilities[1]) * 100, 2
        )
    }


def predict_heart(patient_data):
    saved = load_heart_model()

    model = saved["model"]
    features = saved["feature_names"]

    input_data = pd.DataFrame(
        [patient_data],
        columns=features
    )

    prediction = int(model.predict(input_data)[0])

    probabilities = model.predict_proba(input_data)[0]

    return {
        "prediction": prediction,
        "probability": round(
            float(probabilities[1]) * 100, 2
        )
    }

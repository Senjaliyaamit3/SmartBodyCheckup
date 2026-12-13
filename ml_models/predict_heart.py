
import os
import joblib
import pandas as pd

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "saved_models",
    "heart_model.pkl"
)

# Load trained model
saved_data = joblib.load(MODEL_PATH)

model = saved_data["model"]
feature_names = saved_data["feature_names"]

# Synthetic test input
patient = {
    "age": 45,
    "sex": 1,
    "cp": 2,
    "trestbps": 120,
    "chol": 220,
    "fbs": 0,
    "restecg": 0,
    "thalach": 160,
    "exang": 0,
    "oldpeak": 0.5,
    "slope": 1,
    "ca": 0,
    "thal": 3
}

input_df = pd.DataFrame(
    [patient],
    columns=feature_names
)

# Prediction
prediction = model.predict(input_df)[0]
probabilities = model.predict_proba(input_df)[0]

print("\nHeart Disease Model Test")
print("------------------------")

if prediction == 1:
    print("Model Result: Dataset positive class")
else:
    print("Model Result: Dataset negative class")

print(
    "Estimated positive-class probability:",
    round(probabilities[1] * 100, 2),
    "%"
)

print("\nThis is an experimental ML output,")
print("not a medical diagnosis.")

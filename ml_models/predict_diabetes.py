
import os
import joblib
import pandas as pd

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "saved_models",
    "diabetes_model.pkl"
)

# Load trained model
saved_data = joblib.load(MODEL_PATH)

model = saved_data["model"]
feature_names = saved_data["feature_names"]

# Sample patient data (synthetic test input)
patient = {
    "Pregnancies": 1,
    "Glucose": 120,
    "BloodPressure": 80,
    "SkinThickness": 25,
    "Insulin": 100,
    "BMI": 25.5,
    "DiabetesPedigreeFunction": 0.5,
    "Age": 30
}

input_df = pd.DataFrame(
    [patient],
    columns=feature_names
)

# Prediction
prediction = model.predict(input_df)[0]
probabilities = model.predict_proba(input_df)[0]

print("\nDiabetes Model Test")
print("-------------------")

if prediction == 1:
    print("Model Result: Higher predicted risk")
else:
    print("Model Result: Lower predicted risk")

print(
    "Estimated model probability:",
    round(probabilities[1] * 100, 2),
    "%"
)

print("\nNote: This is an experimental screening output,")
print("not a medical diagnosis.")
